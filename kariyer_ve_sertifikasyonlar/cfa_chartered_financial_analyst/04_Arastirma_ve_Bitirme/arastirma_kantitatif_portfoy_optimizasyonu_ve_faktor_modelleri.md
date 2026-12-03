# 📈 Kantitatif Portföy Optimizasyonu, Faktör Modelleri ve Risk Ayrıştırması
### *İstatistiksel Arbitraj, Kovaryans Daraltma ve Bayesyen Tahsis Monografı (2026+)*

> **Odak Alanı:** Black-Litterman Modeli, Fama-French Çoklu Faktör, Ledoit-Wolf Kovaryans Daraltma, Risk Eşitliği, RMT
> *“Finansal piyasalarda gürültüyü sinyalden ayıran şey daha karmaşık bir tahmin modeli değil; tahmin hatasına karşı matematiksel olarak zırhlandırılmış bir portföy geometrisidir.”*

---

## 📌 1. Giriş ve Kuramsal Temeller

Harry Markowitz’in 1952 yılında ortaya koyduğu Ortalama-Varyans Optimizasyonu (Mean-Variance Optimization - MVO), modern portföy teorisinin aksiyomatik temelini oluşturmuştur. Ancak kurumsal uygulamada klasik MVO, "hata maksimizasyon makinesi" (error-maximization machine) olarak bilinir: örneklem beklenen getiri vektörü $\hat{\boldsymbol{\mu}}$ ve örneklem kovaryans matrisi $\hat{\Sigma}$ içindeki küçük ölçüm gürültüleri, ters kovaryans matrisi $\hat{\Sigma}^{-1}$ çarpımıyla büyüyerek aşırı kaldıraçlı ve yoğunlaşmış (concentrated) portföy ağırlıklarına neden olur.

Bu yapısal kırılganlığı aşmak üzere 2026+ kantitatif varlık yönetimi üç temel sütun üzerinde yükselir: (1) Sistematik risk primlerini açıklayan **Çoklu Faktör Modelleri** (Fama-French 5-Faktör, Carhart Momentum ve İstatistiksel PCA faktörleri), (2) Piyasa denge getirilerini öznel/algoritmik alpha görüşleriyle Bayesyen bir çerçevede harmanlayan **Black-Litterman Modeli** ve (3) Yüksek boyutlu rejimlerde ($N \sim T$) özdeğer dağılımını Rastgele Matris Kuramı (RMT) ve **Ledoit-Wolf Kovaryans Daraltma** yöntemleriyle temizleyen sağlam (robust) risk tahmini.

---

## 📐 2. Matematiksel ve Biçimsel Modeller

### 2.1. Fama-French Çoklu Faktör Ayrıştırması ve Kovaryans Yapısı
$N$ varlıklı bir evrende varlık getirileri $\mathbf{r}_t \in \mathbb{R}^N$, $K$ adet sistematik faktör $\mathbf{f}_t \in \mathbb{R}^K$ ($K \ll N$) ile doğrusal olarak ilişkilendirilir:

$$\mathbf{r}_t = \boldsymbol{\alpha} + B \mathbf{f}_t + \boldsymbol{\epsilon}_t, \quad \mathbb{E}[\boldsymbol{\epsilon}_t \mid \mathbf{f}_t] = \mathbf{0}, \quad \text{Cov}(\boldsymbol{\epsilon}_t) = D$$

Burada $B \in \mathbb{R}^{N \times K}$ faktör yüklemeleri (exposures) matrisi, $D = \text{diag}(\sigma_{\epsilon,1}^2, \dots, \sigma_{\epsilon,N}^2)$ ise özgül (idiosyncratic) risk matrisidir. Bu faktör ayrıştırması sayesinde tahmin edilecek parametre sayısı $\mathcal{O}(N^2)$ düzeyinden $\mathcal{O}(NK)$ düzeyine iner:

$$\Sigma = B \Sigma_f B^T + D$$

### 2.2. Ledoit-Wolf Kovaryans Daraltma (Shrinkage) ve Marchenko-Pastur Yasası
Gözlem sayısı $T$ varlık sayısı $N$'e yakın olduğunda ($q = N/T > 0$), örneklem kovaryans matrisi $\hat{\Sigma}$'nın özdeğerleri Marchenko-Pastur dağılımı uyarınca yayılır; en küçük özdeğerler yapay olarak sıfıra yaklaşır. Ledoit-Wolf doğrusal daraltma kestiricisi, $\hat{\Sigma}$ ile yapısal bir hedef matris $F$ (ör. sabit korelasyon veya ölçekli birim matris $\bar{\sigma}^2 I$) arasında Frobenius normu altında beklenen karesel hatayı minimize eder:

$$\Sigma_{\text{LW}} = (1 - \delta^*) \hat{\Sigma} + \delta^* F, \quad \delta^* = \arg\min_{\delta \in [0, 1]} \mathbb{E}\left[ \left\| (1-\delta)\hat{\Sigma} + \delta F - \Sigma_{\text{true}} \right\|_F^2 \right]$$

### 2.3. Black-Litterman Bayesyen Getiri Güncellemesi
Piyasa kapitalizasyonu ağırlıklarından $\mathbf{w}_{\text{mkt}}$ ters optimizasyonla türetilen zımni denge getirisi $\boldsymbol{\Pi} = \lambda \Sigma \mathbf{w}_{\text{mkt}}$ ön bilgisi (prior), $P \boldsymbol{\mu} = \mathbf{Q} + \boldsymbol{\eta}$ ($\boldsymbol{\eta} \sim \mathcal{N}(0, \Omega)$) biçimindeki $m$ adet kantitatif görüşle Bayes Teoremi altında birleştirilir:

$$\boldsymbol{\mu}_{\text{BL}} = \left[ (\tau \Sigma)^{-1} + P^T \Omega^{-1} P \right]^{-1} \left[ (\tau \Sigma)^{-1} \boldsymbol{\Pi} + P^T \Omega^{-1} \mathbf{Q} \right]$$

$$\Sigma_{\text{BL}} = \Sigma + \left[ (\tau \Sigma)^{-1} + P^T \Omega^{-1} P \right]^{-1}$$

Burada $\tau \in (0, 1)$ denge tahminindeki belirsizlik ölçeği, $\Omega$ ise görüşlerin güven (ters varyans) kovaryans matrisidir. Elde edilen $\boldsymbol{\mu}_{\text{BL}}$ ve $\Sigma_{\text{BL}}$ doğrudan işlem maliyeti (L1 ciro cezası $\kappa \|\mathbf{w} - \mathbf{w}_0\|_1$) içeren konveks optimizasyona beslenir.

---

## 🏗️ 3. Sistem Mimarisi

Kurumsal bir kantitatif portföy inşa hattı; veri temizleme, RMT/Shrinkage risk modeli, alpha sinyal birleştirme ve işlem maliyetine duyarlı konveks çözücü katmanlarından oluşur:

```mermaid
flowchart LR
    Data["Piyasa & Temel Veriler<br/>(Fiyat, Bilanço, Emirlere Ait Mikroyapı)"]
    Factors["Faktör Risk Motoru<br/>(Fama-French + RMT / Ledoit-Wolf Σ_LW)"]
    Alpha["Alpha Sinyal Üreteci<br/>(İstatistiksel Arbitraj & ML Görüşleri P, Q, Ω)"]
    BL["Black-Litterman Bayesyen Motor<br/>(Denge Π ile Görüşlerin Füzyonu)"]
    Solver["Konveks QP/SOCP Çözücü<br/>(Kaldıraç, Sektör Nötrlüğü, L1 İşlem Maliyeti)"]
    Exec["Akıllı Emir Yönlendirme (VWAP/TWAP)<br/>(Piyasa Etkisi Minimizasyonu)"]

    Data --> Factors & Alpha
    Factors -->|Temizlenmiş Σ_LW| BL
    Alpha -->|Görüş Matrisleri| BL
    BL -->|Posterior μ_BL, Σ_BL| Solver
    Factors -->|Risk Kısıtları| Solver
    Solver -->|Optimal Ağırlıklar w*| Exec
```

---

## 📊 4. Karşılaştırmalı Analiz Matrisi

| Tahsis Paradigması | Amaç Fonksiyonu / Kural | Tahmin Hatası Duyarlılığı | Rejim Değişimi Dayanıklılığı | Çeşitlendirme Yapısı |
| :--- | :--- | :---: | :---: | :--- |
| **Klasik Markowitz (MVO)** | $\max_{\mathbf{w}} \mathbf{w}^T\hat{\boldsymbol{\mu}} - \frac{\lambda}{2}\mathbf{w}^T\hat{\Sigma}\mathbf{w}$ | Çok Yüksek ($\hat{\Sigma}^{-1}$ kararsız) | Düşük | Aşırı yoğunlaşmış (Corner solutions) |
| **Minimum Varyans (GMVP)** | $\min_{\mathbf{w}} \mathbf{w}^T \Sigma_{\text{LW}} \mathbf{w}$ | Orta ($\boldsymbol{\mu}$ tahmininden bağımsız) | Orta-Yüksek | Düşük beta varlıklara yoğunlaşma |
| **Black-Litterman (BL)** | Bayesyen $\boldsymbol{\mu}_{\text{BL}}$ üzerinde MVO | Düşük-Orta ($\tau, \Omega$ ile sönümlenir) | Yüksek | Piyasa dengesine çıpalanmış |
| **Eşit Risk Katkısı (Risk Parity)** | $w_i (\Sigma \mathbf{w})_i = \frac{1}{N}\mathbf{w}^T \Sigma \mathbf{w}$ | Düşük | Yüksek | Risk bütçesi tam dengeli |
| **Hiyerarşik Risk Eşitliği (HRP)** | Ağaç kümeleme + Ters varyans | En Düşük ($\Sigma$ tersi alınmaz) | Çok Yüksek | Hiyerarşik korelasyon kümeleri |

---

## 💻 5. Referans Python Uygulaması

Aşağıdaki Python modülü, dış kütüphane bağımlılığı olmaksızın temel doğrusal cebir işlemleriyle **Ledoit-Wolf sabit hedefli kovaryans daraltması** ve **Black-Litterman posterior getiri/kovaryans güncellemesini** hesaplar:

```python
"""
Black-Litterman Bayesyen Güncelleme ve Kovaryans Daraltma Çekirdeği
"""
from typing import List, Tuple

Matrix = List[List[float]]
Vector = List[float]


def matmul(A: Matrix, B: Matrix) -> Matrix:
    rows, cols, inner = len(A), len(B[0]), len(B)
    return [[sum(A[i][k] * B[k][j] for k in range(inner)) for j in range(cols)] for i in range(rows)]


def transpose(A: Matrix) -> Matrix:
    return [list(row) for row in zip(*A)]


def invert_matrix(M: Matrix) -> Matrix:
    n = len(M)
    aug = [M[i][:] + [1.0 if i == j else 0.0 for j in range(n)] for i in range(n)]
    for col in range(n):
        pivot = max(range(col, n), key=lambda r: abs(aug[r][col]))
        aug[col], aug[pivot] = aug[pivot], aug[col]
        diag = aug[col][col]
        if abs(diag) < 1e-12:
            raise ValueError("Tekil matris terslenemiyor.")
        aug[col] = [x / diag for x in aug[col]]
        for r in range(n):
            if r != col:
                factor = aug[r][col]
                aug[r] = [aug[r][c] - factor * aug[col][c] for c in range(2 * n)]
    return [row[n:] for row in aug]


def shrink_covariance(sample_cov: Matrix, shrinkage: float) -> Matrix:
    n = len(sample_cov)
    avg_var = sum(sample_cov[i][i] for i in range(n)) / n
    shrunk = [[0.0] * n for _ in range(n)]
    for i in range(n):
        for j in range(n):
            target = avg_var if i == j else 0.0
            shrunk[i][j] = (1.0 - shrinkage) * sample_cov[i][j] + shrinkage * target
    return shrunk


def black_litterman_posterior(
    sigma: Matrix,
    w_mkt: Vector,
    P: Matrix,
    Q: Vector,
    omega: Matrix,
    risk_aversion: float = 2.5,
    tau: float = 0.05,
) -> Tuple[Vector, Matrix]:
    """Denge getirisi Pi ile analist görüşlerini Bayesyen olarak birleştirir."""
    n = len(sigma)
    w_col = [[w] for w in w_mkt]
    pi_col = [[risk_aversion * val[0]] for val in matmul(sigma, w_col)]

    tau_sigma = [[tau * sigma[i][j] for j in range(n)] for i in range(n)]
    tau_sigma_inv = invert_matrix(tau_sigma)
    omega_inv = invert_matrix(omega)
    p_t = transpose(P)

    precision_views = matmul(matmul(p_t, omega_inv), P)
    posterior_prec = [[tau_sigma_inv[i][j] + precision_views[i][j] for j in range(n)] for i in range(n)]
    posterior_cov_term = invert_matrix(posterior_prec)

    rhs_prior = matmul(tau_sigma_inv, pi_col)
    q_col = [[q] for q in Q]
    rhs_views = matmul(matmul(p_t, omega_inv), q_col)
    rhs_total = [[rhs_prior[i][0] + rhs_views[i][0]] for i in range(n)]

    mu_bl_col = matmul(posterior_cov_term, rhs_total)
    sigma_bl = [[sigma[i][j] + posterior_cov_term[i][j] for j in range(n)] for i in range(n)]
    return [round(row[0], 6) for row in mu_bl_col], sigma_bl
```

---

## 📚 6. Kanonik Bibliyografya ve Temel Eserler

1. **Markowitz, H. (1952):** *“Portfolio Selection”*, The Journal of Finance, 7(1), 77–91.
2. **Black, F., & Litterman, R. (1992):** *“Global Portfolio Optimization”*, Financial Analysts Journal, 48(5), 28–43.
3. **Ledoit, O., & Wolf, M. (2004):** *“Honey, I Shrunk the Sample Covariance Matrix”*, The Journal of Portfolio Management, 30(4), 110–119.
4. **Laloux, L., Cizeau, P., Bouchaud, J.-P., & Potters, M. (1999):** *“Noise Dressing of Financial Correlation Matrices”*, Physical Review Letters, 83(7), 1467 (Rastgele Matris Kuramı).
5. **Fama, E. F., & French, K. R. (2015):** *“A Five-Factor Asset Pricing Model”*, Journal of Financial Economics, 116(1), 1–22.
6. **López de Prado, M. (2016):** *“Building Diversified Portfolios that Outperform Out-of-Sample”*, The Journal of Portfolio Management, 42(4), 59–69 (HRP).

---

## 🔬 7. Açık Araştırma Problemleri (2026+)

- **Doğrusal Olmayan Çekirdek ve Transformer Tabanlı Dinamik Faktör Modelleri:** Sabit doğrusal yüklemeler $B$ yerine piyasa oynaklık rejimlerine (volatility regimes) göre anlık adapte olan stokastik koşullu faktör ağlarının (Conditional Autoencoder / Attention Factor Models) geriye dönük aşırı uyum (backtest overfitting) yapmadan eğitilmesi.
- **Uçtan Uca Farklılaştırılabilir Portföy Optimizasyonu (Decision-Focused Learning):** Tahmin hatasını (MSE) değil, doğrudan konveks optimizasyon katmanının çıktısı olan portföyün işlem maliyeti sonrası Sharpe veya CVaR değerini türevlenebilir KKT koşulları üzerinden optimize eden mimariler.
- **Kuyruk Bağımlılığı ve Copula Tabanlı Çoklu Dönem Dinamik Kontrol:** Normal dağılım varsayımının çöktüğü kriz anlarında asimetrik kuyruk korelasyonlarını (tail dependence) yakalayan dinamik Vine-Copula risk kısıtlarının büyük evrenlerde gerçek zamanlı çözülmesi.
