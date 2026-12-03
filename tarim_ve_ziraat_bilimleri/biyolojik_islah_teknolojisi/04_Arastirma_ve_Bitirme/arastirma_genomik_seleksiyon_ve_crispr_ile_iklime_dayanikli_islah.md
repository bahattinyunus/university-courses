# 🧬 Genomik Seleksiyon ve CRISPR-Cas Tabanlı İklime Dayanıklı Bitki Islahı
### *İleri Biyolojik Islah Araştırma Raporu & Hesaplamalı Genetik Mühendisliği Monografı (2026+)*

> **Odak Alanı:** Genomik Seleksiyon (GBLUP), Bayesyen Bütün Genom Tahmini, CRISPR-Cas9/Cas12a Hedef Dışı Termodinamik Skorlama, Hızlandırılmış Islah

> *“Yirmi birinci yüzyıl bitki ıslahı, tesadüfi fenotipik gözlemin yerini; kantitatif genomik tahmin matrisleri ve nükleotid çözünürlüklü hassas gen düzenlemenin kusursuz birleşimine bıraktığı dönemdir.”*

---

## 📌 1. Giriş ve Kuramsal Temeller

Küresel iklim değişikliğinin tetiklediği aşırı sıcaklık dalgaları, tuzluluk stresi ve düzensiz kuraklık rejimleri, klasik fenotipik seleksiyonun 8–12 yıllık çeşit geliştirme döngüsünü sürdürülemez hale getirmiştir. **Genomik Seleksiyon (Genomic Selection - GS)**, tüm genom boyunca dağılmış binlerce tek nükleotid polimorfizmini (SNP) kullanarak, bireylerin henüz sahada fenotiplenmeden **Genomik Tahmini Islah Değerlerinin (GEBV)** hesaplanmasını sağlar ve generasyon aralığını köklü biçimde kısaltır.

Buna paralel olarak **CRISPR-Cas9, Base Editing ve Prime Editing** teknolojileri, genomda doğal allelik varyasyonun bulunmadığı veya zararlı genlerle sıkı bağlantı dengesizliği (linkage drag) içinde olan stres direnci lokuslarını doğrudan hedefleyebilmektedir. Bu iki paradigmanın hızlandırılmış ıslah (speed breeding) ile birleştirilmesi, çoklu streslere dayanıklı çeşitlerin rekor sürede geliştirilmesini mümkün kılar.

---

## 📐 2. Matematiksel ve Biçimsel Modeller

### 2.1. GBLUP Karma Doğrusal Modeli ve Genomik İlişki Matrisi
VanRaden (2008) formülasyonu ile ifade edilen **Genomik En İyi Doğrusal Yansız Tahmin (GBLUP)** modeli, fenotip vektörü $\mathbf{y} \in \mathbb{R}^n$'i sabit etkiler ($\boldsymbol{\beta}$) ve rastgele eklemeli genetik etkiler ($\mathbf{u}$) cinsinden ayrıştırır:

$$\mathbf{y} = \mathbf{X}\boldsymbol{\beta} + \mathbf{Z}\mathbf{u} + \boldsymbol{\varepsilon}, \qquad \mathbf{u} \sim \mathcal{N}\left(\mathbf{0}, \mathbf{G}\sigma_u^2\right), \qquad \boldsymbol{\varepsilon} \sim \mathcal{N}\left(\mathbf{0}, \mathbf{I}\sigma_e^2\right)$$

Merkezlenmiş markör matrisi $\mathbf{M} \in \mathbb{R}^{n \times m}$ ($M_{ij} = x_{ij} - 2p_j$) ve $p_j$ minör allel frekansı olmak üzere **Genomik İlişki Matrisi ($\mathbf{G}$)** ve Henderson karma model denklemleri (MME, $\lambda = \sigma_e^2 / \sigma_u^2$) şöyle kurulur:

$$\mathbf{G} = \frac{\mathbf{M}\mathbf{M}^T}{2 \sum_{j=1}^m p_j (1 - p_j)}, \qquad \begin{bmatrix} \mathbf{X}^T \mathbf{X} & \mathbf{X}^T \mathbf{Z} \\ \mathbf{Z}^T \mathbf{X} & \mathbf{Z}^T \mathbf{Z} + \lambda \mathbf{G}^{-1} \end{bmatrix} \begin{bmatrix} \hat{\boldsymbol{\beta}} \\ \hat{\mathbf{u}} \end{bmatrix} = \begin{bmatrix} \mathbf{X}^T \mathbf{y} \\ \mathbf{Z}^T \mathbf{y} \end{bmatrix}$$

### 2.2. İklime Dayanıklılık İçin Çoklu Çevre Tepki Normu (GxE)
Genotip $\times$ Çevre etkileşimi altında kuraklık/sıcaklık indeksi $E_k$'ya bağlı plastiklik eğimi, Reaksiyon Normu modeliyle $u_{ik} = u_{i0} + u_{i1} E_k$ biçiminde modellenir ve Kronecker çarpımı $\mathbf{G} \otimes \mathbf{\Sigma}_E$ ile çoklu ortam tahmini yapılır.

### 2.3. CRISPR-Cas9 Hedef Dışı (Off-Target) Termodinamik Kesim Olasılığı
Bir sgRNA rehber dizisi ile aday genomik bölge arasındaki uyumsuzluk kümesi $\mathcal{M}$ için CFD ve RNA-DNA hibrit serbest enerji değişimi $\Delta\Delta G_{\text{mismatch}}$ temelli kesim skoru:

$$S_{\text{off}}(\text{sgRNA}, \text{DNA}) = S_{\text{PAM}} \cdot \prod_{k \in \mathcal{M}} w_k(\text{b}_{\text{RNA}}, \text{b}_{\text{DNA}}) \cdot \exp\left( -\frac{\Delta\Delta G_{\text{mismatch}}}{R T} \right)$$

---

## 🏗️ 3. Sistem Mimarisi

```mermaid
graph TD
    Seq["Yuksek Verimli Genotipleme WGS SNP ve Iklim Verisi"]
    Pheno["Yuksek Verimli Fenotipleme Hiperspektral Termal"]
    MatG["VanRaden G-Matrisi ve GxE Kovaryans Insasi"]
    GBLUP["GBLUP BayesB GEBV Tahmin Motoru"]
    GWAS["GWAS ve Epistatik QTL Kesif Modulu"]
    CRISPR["sgRNA Tasarimi ve Termodinamik Off-Target Filtreleme"]
    Speed["Hizlandirilmis Islah Speed Breeding ve Coklu Duzenleme"]

    Seq --> MatG
    Pheno --> GBLUP
    MatG --> GBLUP
    GBLUP --> GWAS
    GWAS --> CRISPR
    CRISPR --> Speed
    Speed --> Pheno
```

---

## 📊 4. Karşılaştırmalı Analiz Matrisi

| Islah / Düzenleme Yöntemi | Genetik Mimari Varsayımı | Kuantitatif Özellik Başarısı | Generasyon Süresi | Regülasyon ve Biyogüvenlik Riski |
| :--- | :--- | :---: | :---: | :---: |
| **Klasik Fenotipik Seleksiyon** | Kara kutu (poligenik) | Orta | Çok Uzun (8–12 yıl) | Yok |
| **GBLUP (Sonsuz Küçük Etki)** | Normal dağılımlı eşit SNP varyansı | Çok Yüksek (verim, kuraklık) | Kısa (2–4 yıl) | Yok (doğal rekombinasyon) |
| **BayesR / BayesB** | Seyrek + büyük etkili QTL karışımı | Yüksek (oligogenik + poligenik) | Kısa (2–4 yıl) | Yok |
| **CRISPR-Cas9 (NHEJ Knockout)** | Bilinen tek/az sayıda negatif düzenleyici | Yüksek (hastalık, kalite) | Çok Kısa (1–2 yıl) | SDN-1 muafiyeti (ülkeye bağlı) |
| **Prime Editing / Multiplexing** | Hassas allel değişimi ve promotör ayarı | Gelişmekte (çoklu lokus) | Çok Kısa | Orta (off-target denetimi şart) |

---

## 💻 5. Referans Python Uygulaması

```python
"""Genomik Seleksiyon (VanRaden G-Matrisi + Ridge/GBLUP) ve CRISPR Seed-Bölge Risk Skorlayıcı"""
from typing import List, Tuple

def build_vanraden_g_matrix(genotypes: List[List[int]]) -> List[List[float]]:
    """VanRaden (2008) Method 1 ile n x n Genomik İlişki Matrisini (G) kurar."""
    n_ind, n_snp = len(genotypes), len(genotypes[0])
    freqs = [sum(genotypes[i][j] for i in range(n_ind)) / (2.0 * n_ind) for j in range(n_snp)]
    denom = 2.0 * sum(p * (1.0 - p) for p in freqs)
    centered = [[genotypes[i][j] - 2.0 * freqs[j] for j in range(n_snp)] for i in range(n_ind)]
    g_mat = [[0.0] * n_ind for _ in range(n_ind)]
    for i in range(n_ind):
        for k in range(i, n_ind):
            val = sum(centered[i][j] * centered[k][j] for j in range(n_snp)) / max(denom, 1e-12)
            g_mat[i][k] = g_mat[k][i] = val
    return g_mat

def solve_linear_system(a_mat: List[List[float]], b_vec: List[float]) -> List[float]:
    n = len(b_vec)
    aug = [a_mat[i][:] + [b_vec[i]] for i in range(n)]
    for col in range(n):
        piv = max(range(col, n), key=lambda r: abs(aug[r][col]))
        aug[col], aug[piv] = aug[piv], aug[col]
        for row in range(col + 1, n):
            factor = aug[row][col] / aug[col][col]
            for c in range(col, n + 1):
                aug[row][c] -= factor * aug[col][c]
    x = [0.0] * n
    for i in range(n - 1, -1, -1):
        x[i] = (aug[i][n] - sum(aug[i][j] * x[j] for j in range(i + 1, n))) / aug[i][i]
    return x

def estimate_gebv_ridge(g_mat: List[List[float]], phenotypes: List[float], lam: float = 0.5) -> Tuple[float, List[float]]:
    n = len(phenotypes)
    mu = sum(phenotypes) / n
    sys_mat = [[g_mat[i][j] + (lam if i == j else 0.0) for j in range(n)] for i in range(n)]
    alpha = solve_linear_system(sys_mat, [y - mu for y in phenotypes])
    return mu, [sum(g_mat[i][j] * alpha[j] for j in range(n)) for i in range(n)]

def score_crispr_off_target(sgrna: str, candidate_dna: str, pam: str = "NGG") -> float:
    """20-nt spacer için PAM ve seed-bölge ağırlıklı hedef dışı kesim risk skoru (0-1)."""
    risk = 1.0 if pam.endswith("GG") else 0.15
    for pos in range(min(len(sgrna), len(candidate_dna))):
        if sgrna[pos] != candidate_dna[pos]:
            risk *= 0.18 if pos >= 12 else 0.58
    return round(risk, 5)

if __name__ == "__main__":
    g = build_vanraden_g_matrix([[0, 1, 2, 1], [2, 1, 0, 2], [1, 2, 1, 0], [0, 0, 2, 2]])
    mean_val, gebvs = estimate_gebv_ridge(g, [4.1, 6.3, 5.2, 4.8], lam=0.4)
    off_risk = score_crispr_off_target("GAGTCCGAGCAGAAGAAGAA", "GAGTCCGAGCAGAAGTAGAA")
    print(f"Ortalama: {mean_val:.2f} | GEBV: {[round(v, 3) for v in gebvs]} | Off-Target Risk: {off_risk}")
```

---

## 📚 6. Kanonik Bibliyografya ve Temel Eserler

1. **Meuwissen, T. H. E., Hayes, B. J., & Goddard, M. E. (2001):** *“Prediction of Total Genetic Value Using Genome-Wide Dense Marker Maps”*, Genetics, 157(4), 1819–1829.
2. **VanRaden, P. M. (2008):** *“Efficient Methods to Compute Genomic Predictions”*, Journal of Dairy Science, 91(11), 4414–4423.
3. **Jinek, M., Chylinski, K., Fonfara, I., Hauer, M., Doudna, J. A., & Charpentier, E. (2012):** *“A Programmable Dual-RNA–Guided DNA Endonuclease in Adaptive Bacterial Immunity”*, Science, 337(6096), 816–821.
4. **Doench, J. G., Fusi, N., Sullender, M., et al. (2016):** *“Optimized sgRNA Design to Maximize Activity and Minimize Off-Target Effects of CRISPR-Cas9”*, Nature Biotechnology, 34(2), 184–191.
5. **Crossa, J., Pérez-Rodríguez, P., Cuevas, J., et al. (2017):** *“Genomic Selection in Plant Breeding: Methods, Models, and Perspectives”*, Trends in Plant Science, 22(11), 961–975.
6. **Watson, A., Ghosh, S., Williams, M. J., et al. (2018):** *“Speed Breeding is a Powerful Tool to Accelerate Crop Research and Breeding”*, Nature Plants, 4(1), 23–29.
7. **Anzalone, A. V., Randolph, P. B., Davis, J. R., et al. (2019):** *“Search-and-Replace Genome Editing Without Double-Strand Breaks or Donor DNA (Prime Editing)”*, Nature, 576, 149–157.

---

## 🔬 7. Açık Araştırma Problemleri (2026+)

- **Epistatik ve Pangenom Tabanlı Derin Genomik Tahmin:** Tek bir referans genom yerine türün yapısal varyasyonlarını (PAV/CNV) içeren pangenom çizgeleri üzerinde GBLUP doğruluğunun artırılması.
- **Çoklu Allel (Multiplex) Promotör Mühendisliği ile İnce Ayar:** Kuraklık toleransı genlerini tamamen kapatmak yerine cis-düzenleyici bölgelerde CRISPR tabanlı kademeli transkripsiyon gradyanları oluşturmak.
- **İklim Projeksiyonlarıyla Birleşik GxE Çevreomik (Enviromics) Tahmin:** 2040–2050 CMIP6 iklim senaryolarını doğrudan kovaryans matrisine gömerek gelecek iklimler için önceden adapte edilmiş genotiplerin seçimi.
