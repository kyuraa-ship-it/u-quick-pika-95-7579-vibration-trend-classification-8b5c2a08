"""Vibration Trend Classification and Onset Estimation (make.fun entry).

Reads each .in JSON case from MAKEFUN_INPUT_DIR, writes {"label","onset_time"}
to the matching .out in MAKEFUN_OUTPUT_DIR. Pure stdlib, deterministic.

Method: log-space analysis. Separate low inactive (floor) readings, apply the
insufficient-data rules A/B, mark isolated glitches, adjust for recurring
operating levels, then fit robust (Huber) candidate models -- constant, step
(with ramp), sustained rise (linear/quadratic), spike with recovery -- and pick
a confirmed change only when the fit improvement and the effect size both clear
calibrated margins. Rule C (tail departure) is checked when no confirmed change
is found. Onset is refined on the raw readings.
"""
import bisect
import json
import math
import os


# ---------------------------------------------------------------- utilities

def median(xs):
    s = sorted(xs)
    n = len(s)
    if n == 0:
        return 0.0
    m = n // 2
    return s[m] if n % 2 else 0.5 * (s[m - 1] + s[m])


def quantile(xs, q):
    s = sorted(xs)
    n = len(s)
    if n == 1:
        return s[0]
    pos = q * (n - 1)
    lo = int(pos)
    if lo + 1 >= n:
        return s[-1]
    return s[lo] * (1.0 - (pos - lo)) + s[lo + 1] * (pos - lo)


def wmedian(ys, ws):
    pairs = sorted(zip(ys, ws))
    tot = sum(ws)
    if tot <= 0:
        return median(ys)
    acc = 0.0
    for y, w in pairs:
        acc += w
        if acc >= 0.5 * tot:
            return y
    return pairs[-1][0]


def wquantile(ys, ws, q):
    pairs = sorted(zip(ys, ws))
    tot = sum(ws)
    if tot <= 0:
        return quantile(ys, q)
    acc = 0.0
    for y, w in pairs:
        acc += w
        if acc >= q * tot:
            return y
    return pairs[-1][0]


def spearman(xs, ys):
    n = len(xs)
    if n < 4:
        return 0.0

    def ranks(v):
        order = sorted(range(n), key=lambda i: v[i])
        r = [0.0] * n
        i = 0
        while i < n:
            j = i
            while j + 1 < n and v[order[j + 1]] == v[order[i]]:
                j += 1
            avg = 0.5 * (i + j) + 1.0
            for k in range(i, j + 1):
                r[order[k]] = avg
            i = j + 1
        return r

    rx, ry = ranks(xs), ranks(ys)
    mx = sum(rx) / n
    my = sum(ry) / n
    num = sum((a - mx) * (b - my) for a, b in zip(rx, ry))
    den = math.sqrt(sum((a - mx) ** 2 for a in rx) * sum((b - my) ** 2 for b in ry))
    return num / den if den > 0 else 0.0


# ------------------------------------------------------- inactive floor split

def _split_accept(t, y, below, above, gap):
    """Decide whether the below set is an inactive floor (True) or operating data."""
    n = len(t)
    if len(below) <= 2:
        return True
    bset = set(below)
    bt = [t[i] for i in below]
    by = [y[i] for i in below]
    at = [t[i] for i in above]
    sby = sorted(by)
    internal_gap = max((sby[i + 1] - sby[i] for i in range(len(sby) - 1)), default=0.0)
    sp = spearman(bt, by)
    interleaved = (min(bt) < max(at) and max(bt) > min(at)
                   and any(min(at) < x < max(at) for x in bt)
                   and any(min(bt) < x < max(bt) for x in at))
    if sp >= 0.8 and internal_gap < 0.55 and not interleaved:
        return False  # smooth rise continuum, not a floor
    if (max(by) - min(by) < 0.4 and len(below) >= 6
            and max(bt) - min(bt) >= 10.0
            and max(at) - min(at) >= 14.0 and len(above) >= 7
            and gap < 1.9 and not interleaved):
        return False  # tight pre-step operating plateau, not a floor
    # inactive floor readings form time blocks (periods) or sit far below;
    # a low operating level alternates with the high level in short runs
    runs = []
    run = 0
    for i in range(n):
        if i in bset:
            run += 1
        elif run:
            runs.append(run)
            run = 0
    if run:
        runs.append(run)
    med_run = median(runs) if runs else 0
    return len(runs) <= 8 or gap >= 2.2 or med_run >= 2.5


def active_mask(t, y):
    """True for active (operating) readings; low inactive floor readings False."""
    n = len(t)
    if n < 4:
        return [True] * n
    order = sorted(range(n), key=lambda i: y[i])
    sy = [y[i] for i in order]
    # candidate splits by descending gap; a floor split needs a real operating
    # set above it, and a rejected split (e.g. an operating level gap) falls
    # through to the next candidate (e.g. a bridged floor gap below it)
    cands = []
    for s in range(n - 1):
        g = sy[s + 1] - sy[s]
        if g >= 0.7 and n - (s + 1) >= 5:
            cands.append((g, s))
    cands.sort(reverse=True)
    for gap, s in cands[:3]:
        below = order[:s + 1]
        above = order[s + 1:]
        if _split_accept(t, y, below, above, gap):
            bset = set(below)
            return [i not in bset for i in range(n)]
    return [True] * n


# ------------------------------------------------------------------ glitches

def mark_glitches(t, y):
    n = len(t)
    g = [False] * n
    for i in range(n):
        left = y[max(0, i - 3):i]
        right = y[i + 1:min(n, i + 4)]
        if not left or not right:
            continue
        ml, mr = median(left), median(right)
        if abs(ml - mr) > 0.3:
            continue  # level edge or trend: never a glitch
        nb = left + right
        m = median(nb)
        dev = abs(y[i] - m)
        mad = median([abs(x - m) for x in nb])
        if dev > 0.55 and dev > 6.0 * (mad + 0.04):
            g[i] = True
    return g


# ------------------------------------------------------------ analysis points

def analysis_points(t, y):
    n = len(t)
    if n <= 480:
        return list(t), list(y), [1.0] * n
    span = t[-1] - t[0]
    bw = span / 480.0 if span > 0 else 1.0
    bins = {}
    for ti, yi in zip(t, y):
        k = int((ti - t[0]) / bw) if bw > 0 else 0
        bins.setdefault(k, []).append((ti, yi))
    bt, by, bwts = [], [], []
    for k in sorted(bins):
        pts = bins[k]
        bt.append(sum(p[0] for p in pts) / len(pts))
        by.append(quantile([p[1] for p in pts], 0.75))
        bwts.append(float(len(pts)))
    return bt, by, bwts


def level_adjust(t, y):
    """Shift a recurring low operating level up to the upper level. Returns (adj_y, d)."""
    m = len(t)
    if m < 12:
        return list(y), 0.0
    resid = []
    for i in range(m):
        # mostly-causal upper envelope: a symmetric window lets a tail
        # departure (or a step) lift the base for points just before it,
        # faking a low level out of the ordinary operating points
        lo = max(0, i - 12)
        hi = min(m, i + 3)
        base = quantile(y[lo:hi], 0.8)
        resid.append(y[i] - base)
    neg = [r for r in resid if r < -0.25]
    if len(neg) < max(3, 0.10 * m):
        return list(y), 0.0
    d = -median(neg)
    for _ in range(2):
        deep = [r for r in resid if r < -0.6 * d]
        if len(deep) >= 3:
            d = -median(deep)
    if d < 0.3:
        return list(y), 0.0
    low = [resid[i] < -0.5 * d for i in range(m)]
    # an operating level recurs in several blocks across the series; a single
    # late block of "low" points is a spike recovery, not a level to shift
    blocks = 0
    prev = False
    low_t = []
    for i in range(m):
        if low[i]:
            low_t.append(t[i])
            if not prev:
                blocks += 1
        prev = low[i]
    span = t[-1] - t[0]
    low_span = (low_t[-1] - low_t[0]) if len(low_t) >= 2 else 0.0
    if blocks < 3 and low_span < 0.4 * span:
        return list(y), 0.0
    adj = [y[i] + (d if low[i] else 0.0) for i in range(m)]
    return adj, d


# ------------------------------------------------------------------- cycles

def _cycle_meds(t, resid, period, nbins):
    bins = [[] for _ in range(nbins)]
    for ti, ri in zip(t, resid):
        ph = (ti / period) % 1.0
        bins[min(nbins - 1, int(ph * nbins))].append(ri)
    if any(len(b) < 3 for b in bins):
        return None
    meds = [median(b) for b in bins]
    c = median(meds)
    meds = [m - c for m in meds]
    if (max(meds) - min(meds)) / 2.0 < 0.035:
        return None
    return meds


def _cycle_value(meds, period, ti):
    nb = len(meds)
    x = ((ti / period) % 1.0) * nb
    i = int(x)
    frac = x - i
    return meds[i] * (1.0 - frac) + meds[(i + 1) % nb] * frac


def remove_cycles(at, ay, tf, yf):
    """Estimate weekly/daily cycles on analysis points; subtract from both series."""
    m = len(at)
    if m < 40 or at[-1] - at[0] < 21.0:
        return ay, yf
    resid = []
    for i in range(m):
        lo = max(0, i - 12)
        hi = min(m, i + 13)
        resid.append(ay[i] - median(ay[lo:hi]))
    ay2 = list(ay)
    yf2 = list(yf)
    for period, nbins in ((7.0, 7), (1.0, 8)):
        meds = _cycle_meds(at, resid, period, nbins)
        if meds is None:
            continue
        ay2 = [ay2[i] - _cycle_value(meds, period, at[i]) for i in range(m)]
        yf2 = [yf2[i] - _cycle_value(meds, period, tf[i]) for i in range(len(tf))]
        resid = []
        for i in range(m):
            lo = max(0, i - 12)
            hi = min(m, i + 13)
            resid.append(ay2[i] - median(ay2[lo:hi]))
    return ay2, yf2


# ------------------------------------------------------------- robust fitting

class Prefix:
    """Prefix sums of w*t^k and w*t^k*y over time-sorted points."""

    def __init__(self, t, y, w):
        self.t = t
        self.y = y
        self.w = w
        n = len(t)
        self.P = [[0.0] * (n + 1) for _ in range(5)]
        self.Q = [[0.0] * (n + 1) for _ in range(3)]
        self.E = [[0.0] * (n + 1) for _ in range(3)]  # w*e^-t/15, w*e^-2t/15, w*y*e^-t/15
        self.WY2 = [0.0] * (n + 1)
        for i in range(n):
            ti, yi, wi = t[i], y[i], w[i]
            tp = 1.0
            for k in range(5):
                self.P[k][i + 1] = self.P[k][i] + wi * tp
                if k < 3:
                    self.Q[k][i + 1] = self.Q[k][i] + wi * tp * yi
                tp *= ti
            e1 = math.exp(-ti / 15.0)
            self.E[0][i + 1] = self.E[0][i] + wi * e1
            self.E[1][i + 1] = self.E[1][i] + wi * e1 * e1
            self.E[2][i + 1] = self.E[2][i] + wi * yi * e1
            self.WY2[i + 1] = self.WY2[i] + wi * yi * yi

    def seg(self, a, b):
        """(P[0..4], Q[0..2]) over indices [a,b)."""
        P = [self.P[k][b] - self.P[k][a] for k in range(5)]
        Q = [self.Q[k][b] - self.Q[k][a] for k in range(3)]
        return P, Q

    def eseg(self, a, b):
        return [self.E[k][b] - self.E[k][a] for k in range(3)]

    def idx(self, tau):
        return bisect.bisect_left(self.t, tau)


def solve_lin(A, b):
    n = len(b)
    M = [row[:] + [b[i]] for i, row in enumerate(A)]
    for c in range(n):
        piv = max(range(c, n), key=lambda r: abs(M[r][c]))
        if abs(M[piv][c]) < 1e-12:
            return None
        M[c], M[piv] = M[piv], M[c]
        d = M[c][c]
        for r in range(n):
            if r != c and M[r][c] != 0.0:
                f = M[r][c] / d
                for k in range(c, n + 1):
                    M[r][k] -= f * M[c][k]
    return [M[i][n] / M[i][i] for i in range(n)]


def basis_moments(pf, kind, tau, tau2=None, wr=0.0):
    """Normal-equation pieces (A, b) for a model basis at onset tau."""
    n = len(pf.t)
    i0 = pf.idx(tau)
    Pall, Qall = pf.seg(0, n)
    if kind == 'const':
        return [[Pall[0]]], [Qall[0]]
    if kind == 'drift':
        return [[Pall[0], Pall[1]], [Pall[1], Pall[2]]], [Qall[0], Qall[1]]
    if kind == 'step':
        P, Q = pf.seg(i0, n)
        if wr <= 0:
            s1, s2, sy = P[0], P[0], Q[0]
        else:
            i1 = pf.idx(tau + wr)
            Pm, Qm = pf.seg(i0, i1)
            Pa, Qa = pf.seg(i1, n)
            # ramp part: phi=(t-tau)/wr
            s1 = Pa[0] + (Pm[1] - tau * Pm[0]) / wr
            s2 = Pa[0] + (Pm[2] - 2 * tau * Pm[1] + tau * tau * Pm[0]) / (wr * wr)
            sy = Qa[0] + (Qm[1] - tau * Qm[0]) / wr
        return [[Pall[0], s1], [s1, s2]], [Qall[0], sy]
    if kind in ('rise1', 'rise2'):
        P, Q = pf.seg(i0, n)
        # moments of u=t-tau over post segment
        U = [0.0] * 5
        U[0] = P[0]
        U[1] = P[1] - tau * P[0]
        U[2] = P[2] - 2 * tau * P[1] + tau * tau * P[0]
        U[3] = P[3] - 3 * tau * P[2] + 3 * tau * tau * P[1] - tau ** 3 * P[0]
        U[4] = P[4] - 4 * tau * P[3] + 6 * tau * tau * P[2] - 4 * tau ** 3 * P[1] + tau ** 4 * P[0]
        V0 = Q[0]
        V1 = Q[1] - tau * Q[0]
        V2 = Q[2] - 2 * tau * Q[1] + tau * tau * Q[0]
        if kind == 'rise1':
            return [[Pall[0], U[1]], [U[1], U[2]]], [Qall[0], V1]
        return [[Pall[0], U[1], U[2]], [U[1], U[2], U[3]], [U[2], U[3], U[4]]], [Qall[0], V1, V2]
    if kind == 'spike':
        i2 = pf.idx(tau2)
        P1, Q1 = pf.seg(i0, i2)
        P2, Q2 = pf.seg(i2, n)
        return [[Pall[0], P1[0], P2[0]], [P1[0], P1[0], 0.0], [P2[0], 0.0, P2[0]]], [Qall[0], Q1[0], Q2[0]]
    if kind == 'rise3':
        # basis g = 1 - exp(-(t-tau)/15) on the post segment (decelerating rise)
        P, Q = pf.seg(i0, n)
        E1, E2, Ey = pf.eseg(i0, n)
        et = math.exp(tau / 15.0)
        sg = P[0] - et * E1
        sgg = P[0] - 2.0 * et * E1 + et * et * E2
        sgy = Q[0] - et * Ey
        return [[Pall[0], sg], [sg, sgg]], [Qall[0], sgy]
    if kind == 'rise4':
        # two-stage linear rise: slope1 until tau+25, slope2 after
        ik = pf.idx(tau + 25.0)
        Pa, Qa = pf.seg(i0, ik)   # u in [0,25)
        Pb, Qb = pf.seg(ik, n)    # u >= 25
        # moments of u over each part
        Ua1 = Pa[1] - tau * Pa[0]
        Ua2 = Pa[2] - 2 * tau * Pa[1] + tau * tau * Pa[0]
        Ub1 = Pb[1] - tau * Pb[0]
        Ub2 = Pb[2] - 2 * tau * Pb[1] + tau * tau * Pb[0]
        Va1 = Qa[1] - tau * Qa[0]
        Vb1 = Qb[1] - tau * Qb[0]
        K = 25.0
        s_min = Ua1 + K * Pb[0]
        s_max = Ub1 - K * Pb[0]
        s_min2 = Ua2 + K * K * Pb[0]
        s_max2 = Ub2 - 2 * K * Ub1 + K * K * Pb[0]
        s_minmax = K * (Ub1 - K * Pb[0])
        sy_min = Va1 + K * Qb[0]
        sy_max = Vb1 - K * Qb[0]
        return ([[Pall[0], s_min, s_max], [s_min, s_min2, s_minmax], [s_max, s_minmax, s_max2]],
                [Qall[0], sy_min, sy_max])
    raise ValueError(kind)


def predict(kind, beta, tau, tau2, wr, ti):
    if kind == 'const':
        return beta[0]
    if kind == 'drift':
        return beta[0] + beta[1] * ti
    if kind == 'step':
        if ti < tau:
            r = 0.0
        elif wr <= 0 or ti >= tau + wr:
            r = 1.0
        else:
            r = (ti - tau) / wr
        return beta[0] + beta[1] * r
    if kind == 'rise1':
        return beta[0] + beta[1] * max(0.0, ti - tau)
    if kind == 'rise2':
        u = max(0.0, ti - tau)
        return beta[0] + beta[1] * u + beta[2] * u * u
    if kind == 'rise3':
        u = max(0.0, ti - tau)
        return beta[0] + beta[1] * (1.0 - math.exp(-u / 15.0))
    if kind == 'rise4':
        u = max(0.0, ti - tau)
        return beta[0] + beta[1] * min(u, 25.0) + beta[2] * max(0.0, u - 25.0)
    if kind == 'spike':
        if ti < tau:
            return beta[0]
        if ti < tau2:
            return beta[0] + beta[1]
        return beta[0] + beta[2]
    raise ValueError(kind)


def _residuals(t, y, kind, beta, tau, tau2, wr):
    """Residuals y - prediction, computed with per-kind inline loops."""
    b0 = beta[0]
    if kind == 'const':
        return [yi - b0 for yi in y]
    if kind == 'drift':
        b1 = beta[1]
        return [yi - b0 - b1 * ti for ti, yi in zip(t, y)]
    if kind == 'step':
        b1 = beta[1]
        if wr <= 0:
            return [yi - b0 - (b1 if ti >= tau else 0.0) for ti, yi in zip(t, y)]
        out = []
        for ti, yi in zip(t, y):
            if ti < tau:
                out.append(yi - b0)
            elif ti >= tau + wr:
                out.append(yi - b0 - b1)
            else:
                out.append(yi - b0 - b1 * (ti - tau) / wr)
        return out
    if kind == 'rise1':
        b1 = beta[1]
        return [yi - b0 - b1 * (ti - tau if ti > tau else 0.0) for ti, yi in zip(t, y)]
    if kind == 'rise2':
        b1, b2 = beta[1], beta[2]
        out = []
        for ti, yi in zip(t, y):
            u = ti - tau if ti > tau else 0.0
            out.append(yi - b0 - b1 * u - b2 * u * u)
        return out
    if kind == 'rise3':
        b1 = beta[1]
        out = []
        for ti, yi in zip(t, y):
            u = ti - tau if ti > tau else 0.0
            out.append(yi - b0 - b1 * (1.0 - math.exp(-u / 15.0)))
        return out
    if kind == 'rise4':
        b1, b2 = beta[1], beta[2]
        out = []
        for ti, yi in zip(t, y):
            u = ti - tau if ti > tau else 0.0
            out.append(yi - b0 - b1 * (u if u < 25.0 else 25.0) - b2 * (u - 25.0 if u > 25.0 else 0.0))
        return out
    # spike
    b1, b2 = beta[1], beta[2]
    out = []
    for ti, yi in zip(t, y):
        if ti < tau:
            out.append(yi - b0)
        elif ti < tau2:
            out.append(yi - b0 - b1)
        else:
            out.append(yi - b0 - b2)
    return out


def tukey_cost(t, y, w, kind, beta, tau, tau2, wr, sigma):
    """Tukey biweight cost (sigma^2 units): redescending, so a brief transient
    cannot pull an onset estimate the way a monotone loss allows."""
    c = 4.0 * sigma
    c2 = c * c
    cap = c2 / 6.0
    tot = 0.0
    for r, wi in zip(_residuals(t, y, kind, beta, tau, tau2, wr), w):
        if -c < r < c:
            u = r / c
            tot += wi * cap * (1.0 - (1.0 - u * u) ** 3)
        else:
            tot += wi * cap
    return tot / (sigma * sigma)


def huber_cost(t, y, w, kind, beta, tau, tau2, wr, sigma):
    k = 1.5 * sigma
    tot = 0.0
    for r, wi in zip(_residuals(t, y, kind, beta, tau, tau2, wr), w):
        a = r if r >= 0 else -r
        tot += wi * (0.5 * r * r if a <= k else k * a - 0.5 * k * k)
    return tot / (sigma * sigma)


def phi(kind, tau, tau2, wr, ti):
    if kind == 'const':
        return (1.0,)
    if kind == 'drift':
        return (1.0, ti)
    if kind == 'step':
        if ti < tau:
            r = 0.0
        elif wr <= 0 or ti >= tau + wr:
            r = 1.0
        else:
            r = (ti - tau) / wr
        return (1.0, r)
    if kind == 'rise1':
        return (1.0, ti - tau if ti > tau else 0.0)
    if kind == 'rise2':
        u = ti - tau if ti > tau else 0.0
        return (1.0, u, u * u)
    if kind == 'rise3':
        u = ti - tau if ti > tau else 0.0
        return (1.0, 1.0 - math.exp(-u / 15.0))
    if kind == 'rise4':
        u = ti - tau if ti > tau else 0.0
        return (1.0, min(u, 25.0), max(0.0, u - 25.0))
    # spike
    if ti < tau:
        return (1.0, 0.0, 0.0)
    if ti < tau2:
        return (1.0, 1.0, 0.0)
    return (1.0, 0.0, 1.0)


def fit_irls(t, y, w, kind, tau, tau2, wr, sigma, iters=4):
    """Robust IRLS fit at fixed tau via direct sums. Returns (beta, cost) or (None, inf).

    Two Huber iterations first (stable start), then Tukey biweight iterations
    so brief transients and glitch clusters cannot drag the fit; the returned
    cost is the Huber cost of the final beta, comparable across models."""
    m = len(t)
    if m == 0:
        return None, float('inf')
    phis = [phi(kind, tau, tau2, wr, t[i]) for i in range(m)]
    p = len(phis[0])
    k = 1.5 * sigma
    ct = 4.0 * sigma
    cw = list(w)
    beta = None
    for it in range(iters):
        A = [[0.0] * p for _ in range(p)]
        b = [0.0] * p
        for i in range(m):
            ph = phis[i]
            ci = cw[i]
            yi = y[i]
            for a in range(p):
                pa = ph[a]
                if pa == 0.0:
                    continue
                b[a] += ci * pa * yi
                row = A[a]
                for c in range(p):
                    row[c] += ci * pa * ph[c]
        nb = solve_lin(A, b)
        if nb is None:
            if beta is None:
                return None, float('inf')
            break
        beta = nb
        for i in range(m):
            ph = phis[i]
            pred = 0.0
            for j in range(p):
                pred += beta[j] * ph[j]
            r = abs(y[i] - pred)
            if it < 2:
                cw[i] = w[i] * (1.0 if r <= k else k / r)
            elif r < ct:
                u = r / ct
                cw[i] = w[i] * (1.0 - u * u) * (1.0 - u * u)
            else:
                cw[i] = 0.0
    return beta, huber_cost(t, y, w, kind, beta, tau, tau2, wr, sigma)


def scan_model(t, y, w, kind, taus, sigma, wr=0.0):
    """OLS scan scored by Huber cost, then IRLS over the best few tau regions.

    Returns (cost, tau, beta, region_taus) where region_taus holds the best
    well-separated candidate onsets (for spike search reuse)."""
    pf = Prefix(t, y, w)
    scored = []
    for tau in taus:
        A, b = basis_moments(pf, kind, tau, None, wr)
        beta = solve_lin(A, b)
        if beta is None:
            continue
        scored.append((tukey_cost(t, y, w, kind, beta, tau, None, wr, sigma), tau, beta))
    if not scored:
        return None

    def is_up(beta, tau):
        if kind in ('step', 'rise1', 'rise3'):
            return beta[1] > 0
        if kind == 'rise2':
            U = t[-1] - tau
            return beta[1] * U + beta[2] * U * U > 0
        if kind == 'rise4':
            U = t[-1] - tau
            return beta[1] * min(U, 25.0) + beta[2] * max(0.0, U - 25.0) > 0
        return True

    scored.sort(key=lambda s: s[0])
    up_scored = [s for s in scored if is_up(s[2], s[1])]
    pool = up_scored if up_scored else scored
    regions = []
    for _, tau, _b in pool:
        if all(abs(tau - r) > 5.0 for r in regions):
            regions.append(tau)
        if len(regions) >= 3:
            break
    cand = []
    seen = set()
    for tau in regions:
        i = taus.index(tau)
        for j in range(max(0, i - 2), min(len(taus), i + 3)):
            if taus[j] not in seen:
                seen.add(taus[j])
                cand.append(taus[j])
    best = None
    ups = []
    for tau in cand:
        beta, cost = fit_irls(t, y, w, kind, tau, None, wr, sigma, iters=4)
        if beta is None:
            continue
        # rank onsets by Tukey cost (transient-proof); keep Huber cost for
        # the margin decisions in solve()
        tcost = tukey_cost(t, y, w, kind, beta, tau, None, wr, sigma)
        if best is None or tcost < best[3]:
            best = (cost, tau, beta, tcost)
        if is_up(beta, tau):
            ups.append((cost, tau, beta, tcost))
    if ups:
        min_up = min(u[3] for u in ups)
        if kind in ('rise1', 'rise2', 'rise3', 'rise4'):
            # rise cost is flat for tau before the true onset; take the latest
            # near-optimal tau instead of the earliest drift of the argmin
            best = max((u for u in ups if u[3] <= min_up + 1.2), key=lambda u: u[1])
        elif kind == 'step':
            # near-tied onsets: the plateau must actually begin at the onset
            near = [u for u in ups if u[3] <= min_up + 2.0]
            best = max(near, key=lambda u: (_immediate_frac(t, y, w, u[2], u[1], wr), u[1]))
        else:
            best = min(ups, key=lambda u: u[3])
    if best is None:
        return None
    return (best[0], best[1], best[2], regions)


# ------------------------------------------------------------------- solving

def support_ok(ta, tau):
    i = bisect.bisect_left(ta, tau)
    if i < 6 or len(ta) - i < 7:
        return False
    if ta[i - 1] - ta[0] < 10.0:
        return False
    if ta[-1] - ta[i] < 14.0:
        return False
    return True


def seg_median(t, y, w, a, b):
    ys = [y[i] for i in range(len(t)) if a <= t[i] < b]
    ws = [w[i] for i in range(len(t)) if a <= t[i] < b]
    if not ys:
        return None, 0.0
    return wmedian(ys, ws), sum(ws)


def _refine_score(t, y, w, combos, cands, kind, tau2, sigma):
    scored = []
    for tc in cands:
        t2 = tau2
        if kind == 'spike' and t2 is not None:
            t2 = max(t2, tc + 0.5)
        best = None
        for kd, w2 in combos:
            beta, cost = fit_irls(t, y, w, kd, tc, t2, w2, sigma, iters=3)
            if beta is not None:
                tc_cost = tukey_cost(t, y, w, kd, beta, tc, t2, w2, sigma)
                if best is None or tc_cost < best[0]:
                    best = (tc_cost, tc, beta, kd, w2)
        if best is not None:
            scored.append(best)
    return scored


def _immediate_frac(t, y, w, beta, tc, w2):
    """Weighted fraction of points just after a step transition already at
    the new level: the onset is where the plateau actually begins."""
    level = beta[0] + 0.5 * beta[1]
    tot = 0.0
    above = 0.0
    for i in range(len(t)):
        if tc + w2 <= t[i] < tc + w2 + 10.0:
            tot += w[i]
            if y[i] > level:
                above += w[i]
    return above / tot if tot > 0 else 0.5


def _pick_onset(scored, kind, fallback, t=None, y=None, w=None):
    if not scored:
        return fallback
    min_cost = min(s[0] for s in scored)
    if kind in ('rise1', 'rise2', 'rise3', 'rise4'):
        return max(s[1] for s in scored if s[0] <= min_cost + 1.2)
    if kind == 'step' and t is not None:
        near = [s for s in scored if s[0] <= min_cost + 2.0]
        return max(near, key=lambda s: (_immediate_frac(t, y, w, s[2], s[1], s[4]), s[1]))[1]
    return min(scored)[1]


def refine_onset(tf, yf, kind, tau0, tau2, wr, sigma, at=None, ay=None, aw=None):
    """Two-stage onset refinement: full-series cost picks the onset region
    (a truncated window can crown a distant pre-onset wobble), then a raw
    local search gives reading-level precision."""
    if kind in ('rise1', 'rise2', 'rise3', 'rise4'):
        combos = [(kd, 0.0) for kd in ('rise1', 'rise2', 'rise3', 'rise4')]
        back, fwd = 45.0, 15.0
    elif kind == 'step':
        combos = [('step', w) for w in (0.0, 1.5, 4.0)]
        back, fwd = 30.0, 12.0
    else:
        combos = [(kind, wr)]
        back, fwd = 30.0, 12.0
    tau1 = tau0
    if at is not None:
        cands = [x for x in at if tau0 - back <= x <= tau0 + fwd]
        if len(cands) > 60:
            st = len(cands) / 60.0
            cands = [cands[int(i * st)] for i in range(60)]
        if cands:
            tau1 = _pick_onset(_refine_score(at, ay, aw, combos, cands, kind, tau2, sigma), kind, tau0, at, ay, aw)
    lo, hi = tau1 - 8.0, tau1 + 8.0
    win = [(ti, yi) for ti, yi in zip(tf, yf) if tau1 - 45.0 <= ti <= tau1 + 45.0]
    if len(win) < 8:
        return tau1
    wt = [p[0] for p in win]
    wy = [p[1] for p in win]
    ww = [1.0] * len(win)
    if len(wt) > 380:
        step = len(wt) / 380.0
        idxs = [int(i * step) for i in range(380)]
        wt = [wt[i] for i in idxs]
        wy = [wy[i] for i in idxs]
        ww = [1.0] * len(wt)
    cands = []
    for i, ti in enumerate(wt):
        if lo <= ti <= hi:
            cands.append(ti)
            if i + 1 < len(wt) and wt[i + 1] <= hi:
                cands.append(0.5 * (ti + wt[i + 1]))
    if not cands:
        return tau1
    if len(cands) > 48:
        st = len(cands) / 48.0
        cands = [cands[int(i * st)] for i in range(48)]
    return _pick_onset(_refine_score(wt, wy, ww, combos, cands, kind, tau2, sigma), kind, tau1, wt, wy, ww)


def rule_c(ta, tn, yn, sigma):
    """Tail-departure insufficient-data rule C. tn/yn: non-glitch active, level-adjusted.

    Returns the first elevated tail timestamp when rule C's shape matches,
    else None."""
    if len(tn) < 9:
        return None
    c0 = median(yn[:-6]) if len(yn) > 12 else median(yn)
    thr = c0 + max(0.18, 3.25 * sigma)
    thr_lo = c0 + max(0.10, 1.75 * sigma)
    for k in (2, 3, 4, 5):
        if len(tn) < k + 3:
            continue
        tail_k = yn[-k:]
        # clear departure: the tail as a group is elevated (median test
        # tolerates one noisy reading), and the reading before it is not
        if median(tail_k) <= thr or min(tail_k) <= thr_lo:
            continue
        if yn[-k - 1] > thr:
            continue
        first_elev_t = tn[-k]
        pre = None
        for x in ta:
            if x < first_elev_t:
                pre = x
            else:
                break
        if pre is None:
            continue
        if ta[-1] - 0.5 * (pre + first_elev_t) >= 7.0:
            continue
        elev_level = median(yn[-k:])
        earlier = yn[:-k]
        near = sum(1 for v in earlier if v >= elev_level - 0.12)
        if near >= max(3, 0.08 * len(earlier)):
            continue  # return to an earlier high regime
        gap_before = first_elev_t - pre
        tail = yn[-k:]
        if (gap_before >= 3.0 and tail[0] >= max(tail) - 1e-9
                and tail[-1] < tail[0] - 0.25 * (tail[0] - c0)):
            continue  # restart transient shape
        return first_elev_t
    return None


def solve(t, v):
    n = len(t)
    y = [math.log(max(vi, 1e-12)) for vi in v]
    am = active_mask(t, y)
    ta = [t[i] for i in range(n) if am[i]]
    ya = [y[i] for i in range(n) if am[i]]
    if len(ta) < 15:
        return 'insufficient_data', None
    if ta[-1] - ta[0] < 14.0:
        return 'insufficient_data', None
    # adjust recurring operating levels first so glitch marking sees one baseline
    ya_adj, dlev = level_adjust(ta, ya)
    gl = mark_glitches(ta, ya_adj)
    tf = [ta[i] for i in range(len(ta)) if not gl[i]]
    yf = [ya_adj[i] for i in range(len(ta)) if not gl[i]]
    if len(tf) < 10:
        return 'insufficient_data', None
    at, ay, aw = analysis_points(tf, yf)
    ay, yf = remove_cycles(at, ay, tf, yf)
    # noise scale from successive differences (trend-robust), point level;
    # prefer short-gap diffs so sparse sampling does not inflate the scale
    diffs_all = [yf[i + 1] - yf[i] for i in range(len(yf) - 1)]
    diffs_short = [yf[i + 1] - yf[i] for i in range(len(yf) - 1) if tf[i + 1] - tf[i] <= 3.0]
    diffs = diffs_short if len(diffs_short) >= 8 else diffs_all
    md = median(diffs)
    sigma = max(0.02, 1.15 * 1.4826 * median([abs(d - md) for d in diffs]) / math.sqrt(2.0))
    beta0, cost0 = fit_irls(at, ay, aw, 'const', at[0], None, 0.0, sigma)
    cost_null = cost0

    # rule C precheck: a clear departure confined to the very end cannot be a
    # confirmed change; only an earlier confirmed change (found on the series
    # truncated before the tail departure) overrides it
    c_first = rule_c(ta, tf, yf, sigma)
    c_mode = c_first is not None
    if c_mode:
        ta = [x for x in ta if x < c_first]
        keep = [i for i in range(len(tf)) if tf[i] < c_first]
        tf = [tf[i] for i in keep]
        yf = [yf[i] for i in keep]
        keepa = [i for i in range(len(at)) if at[i] < c_first]
        at = [at[i] for i in keepa]
        ay = [ay[i] for i in keepa]
        aw = [aw[i] for i in keepa]
        if len(ta) < 15 or len(at) < 10 or ta[-1] - ta[0] < 14.0:
            return 'insufficient_data', None
        beta0, cost_null = fit_irls(at, ay, aw, 'const', at[0], None, 0.0, sigma)

    # candidate onsets with confirmed-change support
    taus_all = [x for x in at if support_ok(ta, x)]
    if len(taus_all) > 150:
        st = len(taus_all) / 150.0
        taus = [taus_all[int(i * st)] for i in range(150)]
    else:
        taus = taus_all

    label, onset = 'no_change', None
    if taus:
        step_best = None
        step_regions = []
        for wr in (0.0, 1.5, 4.0):
            r = scan_model(at, ay, aw, 'step', taus, sigma, wr=wr)
            if r and (step_best is None or r[0] < step_best[0]):
                step_best = (r[0], r[1], r[2], wr)
                step_regions = r[3]
        rise_best = None
        for kind in ('rise1', 'rise2', 'rise3', 'rise4'):
            r = scan_model(at, ay, aw, kind, taus, sigma)
            if r and (rise_best is None or r[0] < rise_best[0]):
                rise_best = (r[0], r[1], r[2], kind)
        spike_best = None
        if step_best is not None:
            cand1 = []
            seen = set()
            for reg in step_regions:
                i1 = taus.index(reg) if reg in taus else 0
                for j in range(max(0, i1 - 2), min(len(taus), i1 + 3)):
                    if taus[j] not in seen:
                        seen.add(taus[j])
                        cand1.append(taus[j])
            # elevation-onset candidates: a spike's up-edge can hide from the
            # step scan (post segment averages spike+recovery), so also scan
            # for short post windows elevated against the preceding window
            elev = []
            for tau in taus:
                m_pre, w_pre = seg_median(at, ay, aw, tau - 25.0, tau)
                m_post, w_post = seg_median(at, ay, aw, tau, tau + 12.0)
                if m_pre is None or m_post is None or w_pre < 3 or w_post < 3:
                    continue
                elev.append((m_post - m_pre, tau))
            elev.sort(key=lambda s: -s[0])
            peaks = []
            for e, tau in elev:
                if e < max(0.13, 3.0 * sigma):
                    break
                if all(abs(tau - p) > 5.0 for p in peaks):
                    peaks.append(tau)
                if len(peaks) >= 4:
                    break
            for tau in peaks:
                i1 = taus.index(tau)
                for j in range(max(0, i1 - 1), min(len(taus), i1 + 2)):
                    if taus[j] not in seen:
                        seen.add(taus[j])
                        cand1.append(taus[j])
            cand2 = [x for x in at if min(cand1) + 1.0 < x <= at[-1] - 1.0]
            if len(cand2) > 36:
                st = len(cand2) / 36.0
                cand2 = [cand2[int(i * st)] for i in range(36)]
            # coarse OLS grid scored by Tukey cost, then IRLS-refine the best pairs
            pf_sp = Prefix(at, ay, aw)
            grid = []
            for tc in cand1:
                for t2 in cand2:
                    if t2 <= tc + 0.5:
                        continue
                    A, b = basis_moments(pf_sp, 'spike', tc, t2, 0.0)
                    beta = solve_lin(A, b)
                    if beta is None:
                        continue
                    grid.append((tukey_cost(at, ay, aw, 'spike', beta, tc, t2, 0.0, sigma), tc, t2))
            grid.sort()
            refine_pairs = []
            for _c, tc, t2 in grid:
                if all(abs(tc - p[0]) > 3.0 or abs(t2 - p[1]) > 3.0 for p in refine_pairs):
                    refine_pairs.append((tc, t2))
                if len(refine_pairs) >= 5:
                    break
            for tc, t2 in refine_pairs:
                beta, cost = fit_irls(at, ay, aw, 'spike', tc, t2, 0.0, sigma, iters=4)
                if beta is not None and (spike_best is None or cost < spike_best[0]):
                    spike_best = (cost, tc, beta, t2)

        def seg_w(a, b):
            return sum(aw[i] for i in range(len(at)) if a <= at[i] < b)

        def frac_above(a, b, level):
            tot = 0.0
            above = 0.0
            for i in range(len(at)):
                if a <= at[i] < b:
                    tot += aw[i]
                    if ay[i] > level:
                        above += aw[i]
            return above / tot if tot > 0 else 0.0

        def effect_ok(delta, tau):
            wpre = seg_w(at[0] - 1, tau)
            wpost = seg_w(tau, at[-1] + 1)
            if wpre <= 0 or wpost <= 0:
                return False
            se = 1.4 * sigma * math.sqrt(1.0 / wpre + 1.0 / wpost)
            return delta >= max(0.13, 3.5 * se)

        margin = 15.0  # Huber-cost improvement (sigma^2 units) required vs constant null
        chosen = None
        # spike first: needs recovery and a real elevated stretch
        if spike_best is not None:
            cost, tc, beta, t2 = spike_best
            delta, delta2 = beta[1], beta[2]
            elev_pts = sum(1 for i in range(len(at)) if tc <= at[i] < t2 and ay[i] > beta[0] + 0.5 * delta)
            frac_elev = frac_above(tc, t2, beta[0] + 0.5 * delta)
            # recovery judged on the late part of the post segment, so the
            # decay shoulder and level-mix wobble do not inflate the residual
            rec_a = t2 + 0.35 * (at[-1] - t2)
            rec_med, _rw = seg_median(at, ay, aw, rec_a, at[-1] + 1)
            delta2_eff = (rec_med - beta[0]) if rec_med is not None else delta2
            frac_rec = 1.0 - frac_above(rec_a, at[-1] + 1, beta[0] + 0.5 * delta)
            seg_ys = [ay[i] for i in range(len(at)) if tc <= at[i] < t2]
            seg_ws = [aw[i] for i in range(len(at)) if tc <= at[i] < t2]
            q25_ok = bool(seg_ys) and wquantile(seg_ys, seg_ws, 0.25) >= beta[0] + 0.2 * delta
            pre_ts = [x for x in ta if x < tc]
            gap_before = tc - pre_ts[-1] if pre_ts else 0.0
            transient = False
            if gap_before >= 3.0 and t2 - tc >= 3.0 and seg_ys:
                third = (t2 - tc) / 3.0
                m_first, _ = seg_median(at, ay, aw, tc, tc + third)
                m_last, _ = seg_median(at, ay, aw, t2 - third, t2)
                if (m_first is not None and m_last is not None
                        and m_first - m_last >= 0.5 * delta
                        and seg_ys[0] >= max(seg_ys) - 0.1 * delta):
                    transient = True  # restart transient: decays from its first reading
            if (cost_null - cost >= margin and effect_ok(delta, tc) and delta >= 0.22
                    and delta2_eff <= 0.5 * delta and 2.0 <= t2 - tc <= 60.0 and elev_pts >= 3
                    and at[-1] - t2 >= 4.0
                    and frac_elev >= 0.55 and frac_rec >= 0.55 and q25_ok and not transient
                    and (step_best is None or cost <= step_best[0] + 6.0)):
                chosen = ('spike_recovery', 'spike', tc, t2, 0.0, beta, cost)
        if chosen is None:
            step_ok = False
            rise_ok = False
            if step_best is not None:
                cost, tc, beta, wr = step_best
                if (cost_null - cost >= margin and beta[1] > 0 and effect_ok(beta[1], tc)
                        and frac_above(tc + wr, at[-1] + 1, beta[0] + 0.5 * beta[1]) >= 0.55):
                    step_ok = True
            if rise_best is not None:
                cost, tc, beta, kind = rise_best
                U = at[-1] - tc
                if kind == 'rise1':
                    tot = beta[1] * U
                elif kind == 'rise3':
                    tot = beta[1] * (1.0 - math.exp(-U / 15.0))
                elif kind == 'rise4':
                    tot = beta[1] * min(U, 25.0) + beta[2] * max(0.0, U - 25.0)
                else:
                    tot = beta[1] * U + beta[2] * U * U
                # baseline must not decline into the end (a decelerating rise
                # flattens but does not turn down)
                end_val = predict(kind, beta, tc, None, 0.0, at[-1])
                mid_val = predict(kind, beta, tc, None, 0.0, tc + 0.66 * U)
                end_ok = tot > 0 and end_val >= mid_val - 0.05 * tot
                end_a = at[-1] - max(3.0, U / 3.0)
                if (cost_null - cost >= margin and end_ok and effect_ok(tot, tc)
                        and frac_above(end_a, at[-1] + 1, beta[0] + 0.5 * tot) >= 0.55):
                    rise_ok = True
            if step_ok or rise_ok:
                # end-growth measured from the rise onset: a step fit sits
                # mid-rise and would hide the continuing growth
                tau_ref = rise_best[1] if rise_ok else step_best[1]
                post_a = tau_ref
                span_post = at[-1] - post_a
                m1, w1 = seg_median(at, ay, aw, post_a, post_a + span_post / 3.0)
                m3, w3 = seg_median(at, ay, aw, at[-1] - span_post / 3.0, at[-1] + 1)
                d_end = (m3 - m1) if (m1 is not None and m3 is not None) else 0.0
                se_d = 1.4 * sigma * math.sqrt(1.0 / max(w1, 1e-9) + 1.0 / max(w3, 1e-9))
                delta_ref = step_best[2][1] if step_ok else 0.0
                rise_like = d_end >= max(0.08, 2.5 * se_d, 0.15 * delta_ref)
                if rise_ok and (rise_like or not step_ok) and (not step_ok or rise_best[0] <= step_best[0] + 6.0):
                    chosen = ('sustained_rise', rise_best[3], rise_best[1], None, 0.0, rise_best[2], rise_best[0])
                elif step_ok:
                    chosen = ('step_stable', 'step', step_best[1], None, step_best[3], step_best[2], step_best[0])
                elif rise_ok:
                    chosen = ('sustained_rise', rise_best[3], rise_best[1], None, 0.0, rise_best[2], rise_best[0])
        if chosen is not None:
            lab, kind, tc, t2, wr, beta, cost = chosen
            # two-step correction via the 3-segment fit: if its first segment
            # decays (a transient before the real step), the persistent
            # departure is the second step; if the first segment is a stable
            # elevated stage earlier than the step onset, onset is that stage
            if lab == 'step_stable' and spike_best is not None:
                scost, stc, sbeta, st2 = spike_best
                if scost <= cost - 12.0 and st2 - stc >= 3.0:
                    seg1_med, _ = seg_median(at, ay, aw, stc, st2)
                    third = (st2 - stc) / 3.0
                    m_first, _ = seg_median(at, ay, aw, stc, stc + third)
                    m_last, _ = seg_median(at, ay, aw, st2 - third, st2)
                    if seg1_med is not None and m_first is not None and m_last is not None:
                        decay = m_first - m_last >= max(0.15, 0.3 * (seg1_med - sbeta[0]))
                        seg1_pts = sum(1 for i in range(len(at)) if stc <= at[i] < st2)
                        seg1_frac = frac_above(stc, st2, sbeta[0] + 0.5 * sbeta[1])
                        new_tc = None
                        if decay and st2 > tc - 5.0 and effect_ok(sbeta[2], st2) and support_ok(ta, st2):
                            new_tc = st2
                        elif ((not decay) and stc < tc - 5.0 and effect_ok(sbeta[1], stc)
                                and support_ok(ta, stc) and seg1_pts >= 5 and seg1_frac >= 0.6
                                and sbeta[1] >= 0.5 * sbeta[2]):
                            # a genuine first stage: substantial, sustained elevation
                            new_tc = stc
                        if new_tc is not None:
                            nb, ncost = fit_irls(at, ay, aw, 'step', new_tc, None, wr, sigma, iters=3)
                            if nb is not None and nb[1] > 0 and cost_null - ncost >= margin:
                                tc, beta, cost = new_tc, nb, ncost
                                chosen = (lab, kind, tc, t2, wr, beta, cost)
            # restart-transient guard: elevation right after a long active gap that decays away
            if lab in ('spike_recovery', 'step_stable'):
                pre_ts = [x for x in ta if x < tc]
                gap_before = tc - pre_ts[-1] if pre_ts else 0.0
                if gap_before >= 3.0:
                    win = [(tf[i], yf[i]) for i in range(len(tf)) if tc <= tf[i] <= tc + 5.0]
                    if len(win) >= 3:
                        first_y = win[0][1]
                        later = [p[1] for p in win[1:]]
                        pre_med = median([yf[i] for i in range(len(tf)) if tf[i] < tc][-12:]) if any(tf[i] < tc for i in range(len(tf))) else beta[0]
                        if first_y >= max(p[1] for p in win) - 1e-9 and median(later) < first_y - 0.4 * max(0.05, first_y - pre_med):
                            # decays like a restart transient; keep only if a persistent shift remains
                            post_med, _ = seg_median(at, ay, aw, tc + 5.0, at[-1] + 1)
                            if post_med is None or post_med - beta[0] < max(0.13, 3.5 * sigma):
                                chosen = None
            if chosen is not None:
                onset = refine_onset(tf, yf, kind, tc, t2, wr, sigma, at, ay, aw)
                onset = min(max(onset, t[0]), t[-1])
                label = lab
    if label == 'no_change':
        if c_mode:
            return 'insufficient_data', None
        return 'no_change', None
    return label, onset


def main():
    indir = os.environ.get('MAKEFUN_INPUT_DIR', '/input')
    outdir = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
    try:
        names = sorted(os.listdir(indir))
    except OSError:
        return
    os.makedirs(outdir, exist_ok=True)
    for name in names:
        if not name.endswith('.in'):
            continue
        with open(os.path.join(indir, name), 'r', encoding='utf-8') as f:
            data = json.load(f)
        t = [float(x) for x in data['timestamps']]
        v = [float(x) for x in data['values']]
        label, onset = solve(t, v)
        out = {'label': label, 'onset_time': (round(onset, 4) if onset is not None else None)}
        with open(os.path.join(outdir, name[:-3] + '.out'), 'w', encoding='utf-8') as f:
            f.write(json.dumps(out) + '\n')


if __name__ == '__main__':
    main()
