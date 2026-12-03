# Hướng dẫn tự học: Quantitative Finance Course

Đây là hướng dẫn đọc kèm (study guide) cho khóa học mở **[Quantitative Finance Course](https://github.com/MarchesiQuant/Quantitative-Finance-Course)** của Pablo Marchesi (cùng Xoaquín Amiama ở Module 4). Khóa học gồm 5 bộ slide PDF, tổng cộng khoảng 240 trang, đi từ toán nền tảng đến các mô hình định giá phái sinh (derivatives pricing) đang dùng trong ngân hàng.

> **Bản quyền.** Repo gốc không có giấy phép (license), nên các file PDF **không** được sao chép vào đây. Tải và đọc slide trực tiếp từ repo gốc. Mọi nội dung trong thư mục này (lời giải thích, lộ trình, câu hỏi, ghi chú lỗi, mã Python) là phần viết mới.

Tệp trong thư mục:

| Tệp | Nội dung |
|---|---|
| `README.md` | Lộ trình học, tóm tắt từng module, công thức cốt lõi, câu hỏi tự kiểm tra, ghi chú về các chỗ sai hoặc dễ hiểu lầm trong slide |
| `examples.py` | Mã Python (chỉ dùng thư viện chuẩn) kiểm chứng bằng số các kết quả chính: một quyền chọn định giá bằng 4 phương pháp, Greeks, Breeden-Litzenberger, Cholesky, quadratic variation |

---

## 1. Đọc theo thứ tự nào

Thứ tự trong README của repo gốc không phải thứ tự học tốt nhất. Thứ tự đề xuất:

| Bước | Module (tên file PDF) | Số trang | Học để làm được gì | Thời gian ước tính |
|---|---|---|---|---|
| 1 | **Mathematics for Derivatives Pricing** | 69 | Viết giá phái sinh dưới dạng kỳ vọng chiết khấu; phân biệt payoff tuyến tính và lồi | 4–6 giờ |
| 2 | **Stochastic Calculus** | 35 | Dựng Brownian motion từ random walk; áp dụng Itô's Lemma để giải GBM | 3–4 giờ |
| 3 | **Risk Neutral Pricing** | 44 | Định giá bằng replication trong mô hình nhị phân; suy ra Black-Scholes PDE | 3–4 giờ |
| 4 | **Black-Scholes From Scratch** | 38 | Tự tính lại công thức Black-Scholes từ tích phân; giải thích change of measure | 2–3 giờ |
| 5 | **Introduction to Derivatives Pricing** | 56 | Nắm bản đồ sản phẩm và mô hình trong Equity (EQ) và Interest Rates (IR) | 4–6 giờ |

Module 3 và 4 trùng nhau khoảng một nửa nội dung nhưng tiếp cận từ hai phía: Module 3 đi theo **replication** (dựng danh mục sao chép), Module 4 đi theo **no-arbitrage giữa các nhà đầu tư có niềm tin khác nhau**. Đọc cả hai giúp thấy vì sao hai con đường cho cùng một giá.

**Kiến thức nền cần có:** giải tích một biến (đạo hàm, tích phân, khai triển Taylor), xác suất cơ bản (biến ngẫu nhiên, kỳ vọng, phân phối chuẩn). Module 1 ôn lại các phần này, nhưng rất nhanh.

---

## 2. Một ý xuyên suốt cả khóa

Toàn bộ khóa học xoay quanh một công thức:

$$V_0 = e^{-rT}\,\mathbb{E}^{\mathbb{Q}}\big[f(X_T)\big]$$

Giá hôm nay của một phái sinh (derivative) bằng kỳ vọng của payoff $f(X_T)$ dưới **risk-neutral measure** $\mathbb{Q}$, chiết khấu về hiện tại. Mỗi module trả lời một câu hỏi xung quanh công thức này:

| Câu hỏi | Module trả lời |
|---|---|
| Vì sao lại là kỳ vọng? Khi nào chỉ cần $\mathbb{E}[X_T]$, khi nào cần cả phân phối? | 1 |
| $X_T$ phân phối thế nào khi giá biến động liên tục và ngẫu nhiên? | 2 |
| Vì sao dùng $\mathbb{Q}$ chứ không phải xác suất thực $\mathbb{P}$? Giá có duy nhất không? | 3, 4 |
| Tính kỳ vọng ấy ra sao: công thức đóng, cây, Monte Carlo hay PDE? | 1, 3, 4, 5 |
| Ngoài đời thực mô hình nào được dùng, và mô hình đơn giản hỏng ở đâu? | 5 |

---

## 3. Tóm tắt từng module

### Module 1 — Mathematics for Derivatives Pricing

Module tổng quan, đọc đầu tiên. Gồm 5 mảng toán:

**Probability (xác suất).**
- Biến ngẫu nhiên được mô tả qua PDF $f_X$ và CDF $F_X$. Kỳ vọng của một hàm: $\mathbb{E}[f(X)] = \int f(x) f_X(x)\,dx$.
- Mô hình chuẩn cho giá cổ phiếu là **Geometric Brownian Motion (GBM)**: $S_T = S_0 e^{(r-\frac12\sigma^2)T + \sigma\sqrt{T}Z}$. Lợi suất log $\ln(S_T/S_0)$ phân phối chuẩn, còn giá $S_T$ phân phối lognormal.
- **Payoff tuyến tính** (forward, trái phiếu, swap, FRN): nhờ tính tuyến tính của kỳ vọng, $\mathbb{E}[f(X)] = f(\mathbb{E}[X])$, nên chỉ cần biết giá forward, không cần cả phân phối. Ví dụ: forward có giá trị $S_0 - F_0 e^{-rT} = 0$ khi $F_0 = S_0 e^{rT}$.
- **Payoff lồi** (call, put, digital, Asian, caplet, worst-of…): cần cả phân phối. **Jensen's inequality** $\mathbb{E}[f(X)] \ge f(\mathbb{E}[X])$ giải thích vì sao quyền chọn hết tiền (OTM) vẫn có giá dương.
- **Convexity adjustment**: phần chênh giữa giá thật và giá "giả vờ tuyến tính". Trường hợp tích hai biến: $\mathbb{E}[XY] = \mathbb{E}[X]\mathbb{E}[Y] + \rho\sigma_X\sigma_Y$.

**Calculus (giải tích).**
- Khai triển Taylor của giá theo các yếu tố rủi ro sinh ra **Greeks**: $\Delta = \partial V/\partial S$, $\Gamma = \partial^2 V/\partial S^2$, $\nu = \partial V/\partial\sigma$, $\Theta = \partial V/\partial t$.
- **Breeden-Litzenberger**: $\partial^2 C/\partial K^2 = e^{-rT} f_{S_T}(K)$. Đạo hàm bậc hai của giá call theo strike chính là mật độ rủi ro trung tính (đã chiết khấu). Điều kiện không chênh lệch giá (no-arbitrage) trên giá call tương đương điều kiện "mật độ phải không âm".
- ODE của tài khoản ngân hàng $dB = rB\,dt$ và PDE Black-Scholes.

**Stochastic Calculus.** SDE của GBM $dS_t = rS_t\,dt + \sigma S_t\,dW_t$; ba cách mô hình hóa một biến (hằng số, hàm tất định của thời gian, ngẫu nhiên); **Feynman-Kac** nối PDE với kỳ vọng.

**Numerical Methods.** Monte Carlo (sai số tỉ lệ $1/\sqrt{N}$: muốn giảm sai số một nửa phải tăng số đường mô phỏng lên 4 lần) và finite differences để tính Greeks.

**Linear Algebra.** **Cholesky decomposition** $\Sigma = LL^\top$ để sinh các biến chuẩn tương quan $X = LZ$, dùng khi định giá trên nhiều tài sản.

### Module 2 — Stochastic Calculus

Ngắn, chặt chẽ, nên đọc chậm.
1. **Random walk** $S_n = \sum X_i$, $X_i = \pm\Delta x$: kỳ vọng 0, phương sai $n(\Delta x)^2$, tiến tới phân phối chuẩn theo Central Limit Theorem.
2. **Brownian motion** là giới hạn liên tục của random walk. Lập luận then chốt: chỉ có lựa chọn $\Delta x = \sqrt{\Delta t}$ giữ cho phương sai hữu hạn và khác 0. Từ đó: $W_t \sim N(0,t)$, các bước tăng độc lập, đường đi liên tục nhưng **không khả vi ở đâu cả** (nowhere differentiable).
3. **$(dW_t)^2 = dt$**: khác với giải tích thường, bình phương bước tăng không bằng 0. Đây là gốc của số hạng thêm vào trong Itô's Lemma.
4. Họ SDE thường gặp: GBM, Ornstein-Uhlenbeck (hồi quy về trung bình), CIR (hồi quy, luôn dương), ABM, jump diffusion.
5. **Itô's Lemma** $dY = f_t\,dt + f_x\,dX + \frac12 f_{xx}(dX)^2$, được giải thích như khai triển Taylor giữ thêm số hạng bậc hai. Hai ứng dụng: (a) từ $X_t = f(t, W_t)$ tìm SDE; (b) từ SDE tìm nghiệm bằng cách chọn phép biến đổi phù hợp. Với GBM, chọn $f = \ln x$ cho ngay $\ln X_t = \ln X_0 + (\mu - \frac12\sigma^2)t + \sigma W_t$.

### Module 3 — Risk-Neutral Pricing

1. **Mô hình nhị phân một kỳ** (one-period binomial). Điều kiện no-arbitrage: $d < 1 + r < u$. Slide chỉ rõ cách kiếm lời vô rủi ro khi điều kiện bị vi phạm.
2. **Pricing by replication.** Ví dụ số: $S_0 = 4$, $u = 2$, $d = 0.5$, $r = 0.25$, $K = 5$. Mua $\Delta = 0.5$ cổ phiếu, vay 0.8, ta sao chép đúng payoff call, nên giá call là $V_0 = 1.2$.
3. **Risk-neutral probabilities** $\tilde p = \frac{(1+r)-d}{u-d}$, $\tilde q = \frac{u-(1+r)}{u-d}$. Ý quan trọng nhất của module: **giá quyền chọn phụ thuộc biên độ lên xuống (tức volatility), không phụ thuộc xác suất thực $p$**.
4. **Chuyển sang thời gian liên tục**: dựng danh mục $X_t = \Delta_t S_t + \beta_t B_t$, áp dụng Itô cho $V_t$, đồng nhất hai vế, được $\Delta_t = \partial V/\partial S$ và **Black-Scholes PDE**
   $$\frac{\partial V}{\partial t} + \frac12\sigma^2 S^2\frac{\partial^2 V}{\partial S^2} + rS\frac{\partial V}{\partial S} = rV.$$
5. Feynman-Kac biến PDE thành $V_0 = e^{-rT}\tilde{\mathbb{E}}[V_T]$, rồi tích phân ra công thức Black-Scholes.

### Module 4 — Black-Scholes From Scratch

Bộ slide trình bày gọn nhất phép suy ra công thức Black-Scholes.
1. **Vì sao giá phải duy nhất**: hai nhà đầu tư A, B định giá khác nhau theo niềm tin riêng ($\mathbb{P}_A$, $\mathbb{P}_B$), nên nhà đầu tư C mua rẻ của A, bán đắt cho B và lời chắc chắn. Muốn không có arbitrage, mọi người phải dùng chung một thước đo định giá $\mathbb{Q}$.
2. **Physical measure $\mathbb{P}$** (dùng để dự báo, khó ước lượng $\mu$) so với **pricing measure $\mathbb{Q}$** (dùng để định giá, suy ra từ giá thị trường).
3. **Martingale**: giá đã chiết khấu $e^{-rt}S_t$ là martingale dưới $\mathbb{Q}$, nên drift dưới $\mathbb{Q}$ bằng $r$: $\mathbb{E}^\mathbb{Q}[S_T] = S_0 e^{rT}$.
4. **Suy ra công thức**: tách tích phân thành $I_2 = \Phi(d_2)$ (xác suất rủi ro trung tính để quyền chọn đáo hạn có lời) và $I_1 = e^{rT}\Phi(d_1)$ (bằng cách hoàn thành bình phương, completing the square):
   $$C_0 = S_0\Phi(d_1) - Ke^{-rT}\Phi(d_2),\quad d_{1,2} = \frac{\ln(S_0/K) + (r \pm \frac12\sigma^2)T}{\sigma\sqrt T}.$$

### Module 5 — Introduction to Derivatives Pricing

Bản đồ toàn cảnh, không đi sâu vào chứng minh. Có hai mảng:

**Equity (EQ)** — tài sản cơ sở là một con số (giá spot).
- Sản phẩm: vanilla, exotic (barrier, digital, lookback, quanto), path-dependent, basket, structured (autocallable).
- Phương pháp: Black-Scholes có cổ tức $q$, put-call parity $C - P = S_0e^{-qT} - Ke^{-rT}$, cây nhị phân (cho quyền chọn kiểu Mỹ), Monte Carlo, PDE (Crank-Nicolson, ADI…). Có ví dụ về việc cổ tức rời rạc làm giá nhảy và kích hoạt barrier.
- **Volatility smile/skew và surface**: implied vol là $\sigma$ làm giá Black-Scholes khớp giá thị trường. Trong EQ, put OTM thường có implied vol cao hơn (skew âm). Surface phải thỏa ba điều kiện no-arbitrage: $\partial_K C \le 0$, $\partial_{KK} C \ge 0$ (chống butterfly arbitrage), $\partial_T C \ge 0$ (chống calendar arbitrage).
- **Mô hình nâng cao**: Local Vol (Dupire, khớp đúng toàn bộ surface hôm nay nhưng động thái smile tương lai kém thực tế), Heston (stochastic vol, tham số $\kappa, \theta, \xi, \rho, v_0$, điều kiện Feller $2\kappa\theta \ge \xi^2$), jump diffusion, LSV.

**Interest Rates (IR)** — tài sản cơ sở là cả một đường cong (curve), nên khó hơn EQ về bản chất.
- Các loại lãi suất: spot $R(t,T)$, forward $F(t;T,S)$, short rate $r(t)$, instantaneous forward $f(t,T)$, zero-coupon bond $P(t,T)$, swap rate, CMS. Biến động đường cong chủ yếu là dịch chuyển mức (level) và độ dốc (slope).
- Sản phẩm vanilla (FRA, swap, cap/floor, swaption) và exotic (CMS, CMS spread, range accrual, Bermudan swaption).
- **Black76 và Bachelier**: định giá caplet và swaption theo kiểu Black-Scholes, lognormal hoặc normal (Bachelier cho phép lãi suất âm).
- **Hull-White 1F**: $dr = \kappa(\theta(t) - r)\,dt + \sigma\,dW$. Chuỗi suy luận: mô phỏng $r(t)$, ra discount factor ngẫu nhiên $D(t,T)$, ra $P(t,T) = \mathbb{E}^\mathbb{Q}[D(t,T)]$, ra mọi đường cong, rồi định giá mọi sản phẩm IR. Hạn chế: chỉ một nguồn nhiễu nên mọi điểm trên đường cong tương quan hoàn hảo; không có smile.

---

## 4. Bảng công thức cốt lõi (cheat sheet)

| Khái niệm | Công thức |
|---|---|
| Nguyên lý định giá | $V_0 = e^{-rT}\mathbb{E}^\mathbb{Q}[V_T]$ |
| GBM dưới $\mathbb{Q}$ | $dS_t = rS_t\,dt + \sigma S_t\,d\tilde W_t$ |
| Nghiệm GBM | $S_T = S_0\exp\big((r-\frac12\sigma^2)T + \sigma\sqrt T Z\big)$ |
| Itô's Lemma | $dY = f_t\,dt + f_x\,dX + \frac12 f_{xx}(dX)^2$, với $(dW)^2 = dt$, $dt\,dW = 0$ |
| Xác suất rủi ro trung tính (nhị phân) | $\tilde p = \frac{(1+r)-d}{u-d}$ |
| Delta hedge (nhị phân) | $\Delta = \frac{V_1(H) - V_1(T)}{S_1(H) - S_1(T)}$ |
| Black-Scholes PDE | $V_t + \frac12\sigma^2S^2V_{SS} + rSV_S - rV = 0$ |
| Black-Scholes call | $C = S_0e^{-qT}\Phi(d_1) - Ke^{-rT}\Phi(d_2)$ |
| Put-call parity | $C - P = S_0e^{-qT} - Ke^{-rT}$ |
| Breeden-Litzenberger | $\partial^2 C/\partial K^2 = e^{-rT}f_{S_T}(K)$ |
| Dupire | $\sigma_{loc}^2 = \dfrac{\partial_T C + (r-q)K\partial_K C + qC}{\frac12K^2\partial_{KK}C}$ |
| Sai số Monte Carlo | $\propto 1/\sqrt N$ |
| Hull-White 1F | $dr = \kappa(\theta(t) - r)\,dt + \sigma\,dW$ |

---

## 5. Kiểm chứng bằng số: `examples.py`

Chạy `python3 examples.py` (không cần cài thêm thư viện). Kết quả với $S_0 = K = 100$, $T = 1$, $r = 5\%$, $\sigma = 20\%$:

| Kiểm tra | Kết quả |
|---|---|
| Ví dụ nhị phân của Module 3 | $\Delta = 0.5$, $\tilde p = 0.5$, $V_0 = 1.2$, đúng như slide |
| Call bằng công thức đóng | 10.4506 |
| Call bằng cây CRR, 500 bước | 10.4466 |
| Call bằng Monte Carlo, 200.000 đường | 10.47 ± 0.06 (khoảng tin cậy 95%) |
| Call bằng PDE, sai phân hiện | 10.4413 |
| Sai số chuẩn Monte Carlo khi N tăng 4 lần | 0.290 → 0.146 → 0.074, giảm đúng một nửa mỗi lần |
| Put-call parity | khớp đến 6 chữ số thập phân |
| Put kiểu Mỹ so với put kiểu Âu | 6.09 so với 5.57; phần chênh là giá trị của quyền thực hiện sớm |
| Greeks bằng sai phân hữu hạn | khớp công thức đóng đến 6 chữ số |
| Breeden-Litzenberger tại K = 80, 100, 120 | mật độ suy từ giá call trùng mật độ lognormal |
| Cholesky với ρ = 0.7 | tương quan mẫu 0.700 |
| $\sum (dW)^2$ trên [0, 1] | 0.999, xấp xỉ $T = 1$ |

Gợi ý bài tập: sửa tham số trong `examples.py` rồi dự đoán kết quả trước khi chạy. Ví dụ: tăng $\sigma$ thì giá call đổi thế nào? Giảm số bước cây xuống 10 thì sai số bao nhiêu? Đặt $r = 0$ thì put kiểu Mỹ còn đắt hơn put kiểu Âu không?

---

## 6. Ghi chú: chỗ sai và chỗ dễ hiểu lầm trong slide

Đọc slide cẩn thận thì sẽ gặp vài chỗ cần lưu ý. Phần lớn là lỗi trình bày nhỏ, nhưng vẫn nên biết để khỏi mất thời gian bối rối.

| Module, slide | Slide viết | Thực tế |
|---|---|---|
| 1, slide 12 | $\mathrm{Var}(Z^2) = \mathbb{E}[Z^4] = 2$ | $\mathbb{E}[Z^4] = 3$; đúng là $\mathrm{Var}(Z^2) = \mathbb{E}[Z^4] - (\mathbb{E}[Z^2])^2 = 3 - 1 = 2$. Kết quả 2 đúng, đẳng thức ở giữa sai. |
| 1, slide 33 | Convexity adjustment "cần được tính bằng mô phỏng" | Không bắt buộc. Với call dưới GBM, adjustment có dạng đóng (chính là phần chênh giữa giá Black-Scholes và $e^{-rT}\max(F - K, 0)$). Mô phỏng chỉ cần khi không có công thức. |
| 3, slide 41 | $d_2 = \frac{\ln(K/S_0) - (r - \frac12\sigma^2)T}{\sigma\sqrt T}$ và "payoff dương khi $z > d_2$" | Biểu thức này là $-d_2$ theo ký hiệu chuẩn, khác với $d_2$ ở slide 43 của chính module đó. Module 4 (slide 33) viết đúng: payoff dương khi $z > -d_2$. |
| 3, slide 33–37 | Dùng động thái dưới $\mathbb{Q}$ ($d\tilde W$) trong lập luận replication | Replication không cần biết $\mathbb{Q}$: làm với $dW$ dưới $\mathbb{P}$ (drift $\mu$), số hạng $\mu$ triệt tiêu và vẫn ra cùng PDE. Đây chính là lý do giá không phụ thuộc $\mu$. Dùng $\mathbb{Q}$ ngay từ đầu dễ khiến lập luận trông như vòng tròn. |
| 4, slide 27 | Martingale: $\mathbb{E}[X_t] = X_0$ | Slide đã ghi là "định nghĩa trực quan". Định nghĩa đúng là có điều kiện: $\mathbb{E}[X_t \mid \mathcal F_s] = X_s$ với mọi $s \le t$. Kỳ vọng không đổi theo thời gian chưa đủ để là martingale. |
| 5, slide 45 | Caplet chiết khấu bằng $e^{-rT}$ | Caplet trả tiền ở cuối kỳ lãi (thời điểm $T + \Delta t$), nên hệ số chiết khấu đúng là $P(0, T + \Delta t)$. |
| 5, slide 47 | LMM có "computational cost: Low" | Ngoài thực tế LMM thường phải định giá bằng Monte Carlo và tốn kém, nhất là với sản phẩm Bermudan. Nên coi ô này là đáng ngờ. |
| 5, slide 55 | Hull-White 1F "chỉ sinh được kịch bản dịch chuyển song song" | Đúng là các điểm tương quan hoàn hảo (cùng một nguồn nhiễu), nhưng do có mean reversion $\kappa$, kỳ hạn ngắn biến động mạnh hơn kỳ hạn dài, nên các dịch chuyển không song song hoàn toàn. Mô hình không sinh được thay đổi độ dốc *độc lập* với mức. |

---

## 7. Câu hỏi tự kiểm tra

Trả lời được mà không mở slide thì coi như đã nắm module.

**Module 1**
1. Vì sao giá forward không phụ thuộc volatility, còn giá call thì có? Dùng Jensen's inequality để giải thích.
2. Nếu ai đó định giá call bằng $e^{-rT}\max(\mathbb{E}[S_T] - K, 0)$, ta kiếm lời vô rủi ro từ họ bằng cách nào?
3. Từ giá call trên một dải strike, làm sao suy ra xác suất rủi ro trung tính để $S_T > K$?

**Module 2**
4. Vì sao phải chọn $\Delta x = \sqrt{\Delta t}$ mà không phải $\Delta x = \Delta t$?
5. Nếu $(dW)^2 = 0$ như giải tích thường, nghiệm của GBM sẽ sai ở số hạng nào?
6. Dùng Itô's Lemma tìm SDE của $Y_t = W_t^2$. Từ đó suy ra $\mathbb{E}[W_t^2]$.

**Module 3 và 4**
7. Trong mô hình nhị phân, đổi $p$ từ 0.5 thành 0.9 thì giá call thay đổi bao nhiêu? Vì sao?
8. Vì sao $\tilde p$ nằm trong khoảng (0, 1) khi và chỉ khi $d < 1 + r < u$?
9. Giải thích bằng lời ý nghĩa của $\Phi(d_2)$ và $S_0\Phi(d_1)$.
10. Hai nhà đầu tư kỳ vọng lợi suất cổ phiếu khác nhau. Họ có định giá quyền chọn khác nhau không? Họ có dự báo giá cổ phiếu khác nhau không?

**Module 5**
11. Vì sao implied vol của put OTM trên chỉ số cổ phiếu thường cao hơn của call OTM? Nêu ít nhất hai lý do.
12. Local Vol khớp đúng toàn bộ surface hôm nay. Vậy vì sao người ta vẫn cần Heston hoặc LSV?
13. Vì sao một mô hình IR một nhân tố không thể định giá đúng một CMS spread option?
14. Khi nào nên dùng Bachelier thay cho Black76?

---

## 8. Đọc tiếp

Tài liệu tham khảo mà chính các bộ slide dẫn:
- S. E. Shreve, *Stochastic Calculus for Finance I: The Binomial Asset Pricing Model*, Springer, 2004 (đọc song song Module 3).
- S. E. Shreve, *Stochastic Calculus for Finance II: Continuous-Time Models*, Springer, 2004 (đọc song song Module 2, 4).
- J. C. Hull, *Options, Futures, and Other Derivatives*, 10th ed., Pearson, 2022 (đọc song song Module 5).

---

*Hướng dẫn này dựa trên bản các file PDF trong repo gốc tại thời điểm đọc (tháng 12/2026). Nếu tác giả cập nhật slide, số trang và các lỗi nêu ở mục 6 có thể đã thay đổi.*
