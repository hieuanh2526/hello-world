"""Ví dụ số kèm hướng dẫn tự học "Quantitative Finance Course" (MarchesiQuant).

Chỉ dùng thư viện chuẩn của Python (math, random) để chạy được ở mọi nơi:

    python3 examples.py

Mỗi hàm ứng với một ý trong hướng dẫn (README.md). Kết quả in ra để người học
đối chiếu: cùng một giá quyền chọn tính bằng bốn cách (công thức đóng,
cây nhị phân, Monte Carlo, PDE qua sai phân hữu hạn) phải gần như trùng nhau.
"""

import math
import random

# ---------------------------------------------------------------------------
# Tiện ích: hàm phân phối chuẩn tắc
# ---------------------------------------------------------------------------

def norm_pdf(x):
    return math.exp(-0.5 * x * x) / math.sqrt(2 * math.pi)


def norm_cdf(x):
    # F_Z(z) = 1/2 * (1 + erf(z / sqrt 2))  -- slide 7, Module 1
    return 0.5 * (1.0 + math.erf(x / math.sqrt(2.0)))


# ---------------------------------------------------------------------------
# 1. Black-Scholes closed form (Module 3, 5; có cổ tức q theo Module 4)
# ---------------------------------------------------------------------------

def bs_call(S0, K, T, r, sigma, q=0.0):
    d1 = (math.log(S0 / K) + (r - q + 0.5 * sigma**2) * T) / (sigma * math.sqrt(T))
    d2 = d1 - sigma * math.sqrt(T)
    return S0 * math.exp(-q * T) * norm_cdf(d1) - K * math.exp(-r * T) * norm_cdf(d2)


def bs_put(S0, K, T, r, sigma, q=0.0):
    d1 = (math.log(S0 / K) + (r - q + 0.5 * sigma**2) * T) / (sigma * math.sqrt(T))
    d2 = d1 - sigma * math.sqrt(T)
    return K * math.exp(-r * T) * norm_cdf(-d2) - S0 * math.exp(-q * T) * norm_cdf(-d1)


# ---------------------------------------------------------------------------
# 2. One-period binomial: ví dụ số của Module 3 (S0=4, u=2, d=0.5, r=0.25, K=5)
# ---------------------------------------------------------------------------

def one_period_example():
    S0, u, d, r, K = 4.0, 2.0, 0.5, 0.25, 5.0
    VH, VT = max(S0 * u - K, 0), max(S0 * d - K, 0)
    delta = (VH - VT) / (S0 * u - S0 * d)
    p_tilde = ((1 + r) - d) / (u - d)
    V0 = (p_tilde * VH + (1 - p_tilde) * VT) / (1 + r)
    return delta, p_tilde, V0


# ---------------------------------------------------------------------------
# 3. CRR binomial tree, European & American (Module 4, slide 9)
# ---------------------------------------------------------------------------

def crr_price(S0, K, T, r, sigma, n=500, call=True, american=False, q=0.0):
    dt = T / n
    u = math.exp(sigma * math.sqrt(dt))
    d = 1 / u
    p = (math.exp((r - q) * dt) - d) / (u - d)
    disc = math.exp(-r * dt)
    payoff = (lambda s: max(s - K, 0.0)) if call else (lambda s: max(K - s, 0.0))
    values = [payoff(S0 * u**j * d**(n - j)) for j in range(n + 1)]
    for i in range(n - 1, -1, -1):
        for j in range(i + 1):
            cont = disc * (p * values[j + 1] + (1 - p) * values[j])
            if american:
                cont = max(cont, payoff(S0 * u**j * d**(i - j)))
            values[j] = cont
    return values[0]


# ---------------------------------------------------------------------------
# 4. Monte Carlo (Module 1, slide 61-63): sai số ~ 1/sqrt(N)
# ---------------------------------------------------------------------------

def mc_call(S0, K, T, r, sigma, N, seed=1):
    rng = random.Random(seed)
    drift = (r - 0.5 * sigma**2) * T
    vol = sigma * math.sqrt(T)
    payoffs = [max(S0 * math.exp(drift + vol * rng.gauss(0, 1)) - K, 0.0) for _ in range(N)]
    mean = sum(payoffs) / N
    var = sum((x - mean) ** 2 for x in payoffs) / (N - 1)
    disc = math.exp(-r * T)
    return disc * mean, disc * math.sqrt(var / N)  # giá ước lượng, sai số chuẩn


# ---------------------------------------------------------------------------
# 5. Black-Scholes PDE bằng explicit finite differences (Module 1 & 4)
# ---------------------------------------------------------------------------

def pde_call(S0, K, T, r, sigma, M=200, Smax_mult=4.0):
    Smax = Smax_mult * K
    dS = Smax / M
    # Điều kiện ổn định của sơ đồ hiện: dt <= dS^2 / (sigma^2 Smax^2)
    nsteps = int(math.ceil(T * (sigma * Smax / dS) ** 2 * 1.05)) + 1
    dt = T / nsteps
    S = [i * dS for i in range(M + 1)]
    V = [max(s - K, 0.0) for s in S]  # điều kiện cuối V(S,T)
    for step in range(1, nsteps + 1):
        tau = step * dt
        new = V[:]
        for i in range(1, M):
            dV = (V[i + 1] - V[i - 1]) / (2 * dS)
            d2V = (V[i + 1] - 2 * V[i] + V[i - 1]) / dS**2
            new[i] = V[i] + dt * (0.5 * sigma**2 * S[i] ** 2 * d2V + r * S[i] * dV - r * V[i])
        new[0] = 0.0
        new[M] = Smax - K * math.exp(-r * tau)
        V = new
    # nội suy tuyến tính tại S0
    i = int(S0 // dS)
    w = (S0 - S[i]) / dS
    return (1 - w) * V[i] + w * V[i + 1]


# ---------------------------------------------------------------------------
# 6. Greeks bằng finite differences (Module 1, slide 64-65)
# ---------------------------------------------------------------------------

def fd_greeks(S0, K, T, r, sigma, h_S=0.01, h_sig=1e-4):
    f = lambda s, v: bs_call(s, K, T, r, v)
    delta = (f(S0 + h_S, sigma) - f(S0 - h_S, sigma)) / (2 * h_S)
    gamma = (f(S0 + h_S, sigma) - 2 * f(S0, sigma) + f(S0 - h_S, sigma)) / h_S**2
    vega = (f(S0, sigma + h_sig) - f(S0, sigma - h_sig)) / (2 * h_sig)
    d1 = (math.log(S0 / K) + (r + 0.5 * sigma**2) * T) / (sigma * math.sqrt(T))
    exact = (norm_cdf(d1), norm_pdf(d1) / (S0 * sigma * math.sqrt(T)), S0 * norm_pdf(d1) * math.sqrt(T))
    return (delta, gamma, vega), exact


# ---------------------------------------------------------------------------
# 7. Breeden-Litzenberger: mật độ rủi ro trung tính từ giá call (Module 1, slide 47)
# ---------------------------------------------------------------------------

def breeden_litzenberger(S0, T, r, sigma, K, h=0.01):
    c = lambda k: bs_call(S0, k, T, r, sigma)
    density_from_prices = math.exp(r * T) * (c(K + h) - 2 * c(K) + c(K - h)) / h**2
    # mật độ lognormal đúng của S_T dưới Q
    m = math.log(S0) + (r - 0.5 * sigma**2) * T
    s = sigma * math.sqrt(T)
    true_density = norm_pdf((math.log(K) - m) / s) / (K * s)
    return density_from_prices, true_density


# ---------------------------------------------------------------------------
# 8. Cholesky 2x2 và biến ngẫu nhiên tương quan (Module 1, slide 66-68)
# ---------------------------------------------------------------------------

def correlated_normals(rho, N=200_000, seed=2):
    # Sigma = [[1, rho], [rho, 1]] = L L^T với L = [[1, 0], [rho, sqrt(1-rho^2)]]
    rng = random.Random(seed)
    xs, ys = [], []
    for _ in range(N):
        z1, z2 = rng.gauss(0, 1), rng.gauss(0, 1)
        xs.append(z1)
        ys.append(rho * z1 + math.sqrt(1 - rho**2) * z2)
    mx, my = sum(xs) / N, sum(ys) / N
    cov = sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / N
    sx = math.sqrt(sum((x - mx) ** 2 for x in xs) / N)
    sy = math.sqrt(sum((y - my) ** 2 for y in ys) / N)
    return cov / (sx * sy)


# ---------------------------------------------------------------------------
# 9. Quadratic variation của Brownian motion (Module 2, slide 15)
# ---------------------------------------------------------------------------

def quadratic_variation(T=1.0, n=100_000, seed=3):
    rng = random.Random(seed)
    dt = T / n
    return sum((math.sqrt(dt) * rng.gauss(0, 1)) ** 2 for _ in range(n))


if __name__ == "__main__":
    S0, K, T, r, sigma = 100.0, 100.0, 1.0, 0.05, 0.2

    print("== 1. One-period binomial (ví dụ Module 3) ==")
    delta, p_t, V0 = one_period_example()
    print(f"Delta = {delta:.3f}, p~ = {p_t:.3f}, V0 = {V0:.3f}   (slide: Delta 0.5, V0 1.2)")

    print("\n== 2. Một call, bốn phương pháp (S0=K=100, T=1, r=5%, sigma=20%) ==")
    print(f"Black-Scholes closed form : {bs_call(S0, K, T, r, sigma):.4f}")
    print(f"CRR binomial, n=500       : {crr_price(S0, K, T, r, sigma):.4f}")
    price, se = mc_call(S0, K, T, r, sigma, N=200_000)
    print(f"Monte Carlo, N=200k       : {price:.4f} +/- {1.96 * se:.4f} (95%)")
    print(f"PDE explicit FD           : {pde_call(S0, K, T, r, sigma):.4f}")

    print("\n== 3. Sai số Monte Carlo ~ 1/sqrt(N) ==")
    for N in (2_500, 10_000, 40_000):
        _, se = mc_call(S0, K, T, r, sigma, N)
        print(f"N = {N:>6}: standard error = {se:.4f}")

    print("\n== 4. Put-call parity: C - P = S0 - K e^{-rT} ==")
    lhs = bs_call(S0, K, T, r, sigma) - bs_put(S0, K, T, r, sigma)
    print(f"C - P = {lhs:.6f}, S0 - K e^(-rT) = {S0 - K * math.exp(-r * T):.6f}")

    print("\n== 5. American put vs European put (giá trị của quyền thực hiện sớm) ==")
    print(f"European put (BS)  : {bs_put(S0, K, T, r, sigma):.4f}")
    print(f"American put (CRR) : {crr_price(S0, K, T, r, sigma, call=False, american=True):.4f}")

    print("\n== 6. Greeks: finite differences vs công thức đóng ==")
    fd, ex = fd_greeks(S0, K, T, r, sigma)
    for name, a, b in zip(("Delta", "Gamma", "Vega"), fd, ex):
        print(f"{name:5s}: FD = {a:.6f}, exact = {b:.6f}")

    print("\n== 7. Breeden-Litzenberger: e^{rT} d2C/dK2 = f_{S_T}(K) ==")
    for k in (80.0, 100.0, 120.0):
        bl, true = breeden_litzenberger(S0, T, r, sigma, k)
        print(f"K = {k:5.0f}: từ giá call = {bl:.6f}, mật độ lognormal = {true:.6f}")

    print("\n== 8. Cholesky: tương quan mẫu với rho = 0.7 ==")
    print(f"rho mẫu = {correlated_normals(0.7):.4f}")

    print("\n== 9. Quadratic variation: sum (dW)^2 trên [0,1] ==")
    print(f"sum (dW)^2 = {quadratic_variation():.4f}   (lý thuyết: T = 1)")
