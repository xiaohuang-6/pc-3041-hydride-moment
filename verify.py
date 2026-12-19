"""Rational certificates for infinite Matsubara sums. Python 3.9+, no packages."""
from fractions import Fraction as F
from math import fsum

if not __debug__:
    raise RuntimeError("Assertions must be enabled")

# meV and kelvin. Verify the outward rounding using the exact SI constants.
kb = F(1380649, 10**6) / F("16.02176634")
h20 = F("6.62607015") * 20 / F("1.602176634")
lo, hi = F("0.54144"), F("0.54145")
assert lo < 2 * F("3.14159") * kb < 2 * F("3.14160") * kb < hi
assert F("82.71") < h20 < F("82.72")
N, K = 20, 128


def propose(s, upper):
    """Power iteration proposes a test vector. The rational checks certify it."""
    t = list(map(float, s))
    n = N+1 if upper else N
    p = [[t[abs(i-j)] + t[i+j+1] for j in range(n)] for i in range(n)]
    if upper:
        for row in p:
            row[-1] = t[0] + 2 * sum(t[1:]) + 2 * t[-1] * (K+1) - sum(row[:-1])
    d = [2*i + 1 + t[0] + 2*sum(t[1:i+1]) for i in range(n)]
    u = [1.] * n
    for _ in range(160):
        w = [fsum(a*b for a, b in zip(row, u))/z for row, z in zip(p, d)]
        u = [a/w[0] for a in w]
    return [round(x * 10**14) for x in u]


def certify(T, bands, upper=True):
    """Each entry is (coupling, second moment in meV^2 per unit coupling)."""
    E = (lo if upper else hi) * T
    s = [sum(c*m/(m+(E*k)**2) for c, m in bands) for k in range(K+1)]
    u = propose(s, upper)
    d = [2*i+1+s[0]+2*sum(s[1:i+1]) for i in range(N+1)]
    if upper:
        # Tail equals u_N for all i >= N.
        assert all(u[i] >= u[i+1] > 0 for i in range(N))
        B = sum(c*m for c, m in bands) / E**2
        total = s[0] + 2*sum(s[1:]) + 2*B/K
        ratios = []
        for i in range(N+1):
            a = total*u[N] + sum((s[abs(i-j)]+s[i+j+1])*(u[j]-u[N]) for j in range(N))
            ratios.append(a/(d[i]*u[i]))
        assert max(ratios) < 1, (T, float(max(ratios)))
        return float(1-max(ratios))
    # Trial vector has finite support for lower certificates.
    assert all(u[i] >= u[i+1] > 0 for i in range(N-1))
    a = sum((s[abs(i-j)]+s[i+j+1])*u[i]*u[j] for i in range(N) for j in range(N))
    b = sum(d[i]*u[i]**2 for i in range(N))
    assert a > b, (T, float(a/b))
    return float(a/b-1)


def bands(L, H, W, upper=True):
    return [(F(H), F(W)**2), (F(L)-F(H), F("82.72" if upper else "82.71")**2)]


def window(L,H,W,t0,t1):
    x = certify(F(t0), bands(L,H,W,False), False)
    y = certify(F(t1), bands(L,H,W))
    print("limits",L,H,W,"window",t0,t1,"margins %.3g %.3g" % (x,y))


for row in [
    ("4","2.15","130",421,423), ("4.20","2.15","130",429,430),
    ("4","1.58","154",435,436), ("4","2.08","163",490,492),
    ("3.35","1.60","154",409,411), ("4","1.60","154",436,438),
    ("5.37","2.15","130",472,473), ("4","2.15","152.6",472,473),
    ("4","1.60","174.7",472,473), ("3.35","1.60","188.8",470,473),
]:
    window(*row)
for L,M in [("3.35","62200"),("4","59800"),("4.20","59250")]:
    gap=certify(F(473),[(F(L), F(M)/F(L))])
    print("total",L,"second moment", M,"excluded at 473 K, margin %.3g" % gap)
for L,H,W,r0,r1 in [
    ("4","2.15","130","1.209","1.210"),
    ("4","1.58","154","1.142","1.143"),
    ("4","1.60","154","1.135","1.137"),
    ("3.35","1.60","154","1.252","1.253"),
]:
    gap=certify(F(473),bands(F(r0)*F(L), F(r0)*F(H), W))
    gain=certify(F(473),bands(F(r1)*F(L), F(r1)*F(H), W,False),False)
    print("concentration",L,H,W,r0,r1,"margins %.3g %.3g" % (gap,gain))
