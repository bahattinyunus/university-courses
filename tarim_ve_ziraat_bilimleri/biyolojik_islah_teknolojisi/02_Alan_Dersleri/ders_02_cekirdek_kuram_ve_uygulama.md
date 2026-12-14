[← Kademe](./README.md) · [📚 Bölüm](../README.md) · [🌌 UAOS Ana Sayfa](../../../readme.md)

# 🔬 Moleküler Markörler, QTL/GWAS ve Genomik Seleksiyon Uygulamaları

### *Biyolojik Islah Teknolojisi · Kademe 02 Ders ve Uygulama Modülü*

> *“Genom, ıslahçıya bir harita verir; ama hangi yolun verime çıktığını tarla denemeleri gösterir.”* — **Modern Islah İlkesi**

---

## 1. Haftalık Çekirdek Müfredat Planı (14 Hafta)

| Hafta | Alan | İşlenecek Çekirdek Konular | Uygulama Çıktısı |
| :---: | :--- | :--- | :--- |
| **1–2** | Klasik Islah Yöntemleri | Pedigri, bulk, geri melezleme, tek tohum dölü (SSD) | Geri melezleme planı |
| **3–4** | Melez Çeşit Islahı | Heterozis, kendileme hatları, genel/özel kombinasyon yeteneği | Dialel analiz tablosu |
| **5–6** | Deneme Desenleri | RCBD, alfa-lattice, çok lokasyonlu denemeler, ANOVA | R ile varyans analizi |
| **7–8** | Moleküler Markörler | SSR, SNP çipleri, KASP, genotipleme-dizileme (GBS) | Markör polimorfizm raporu |
| **9–10** | QTL Haritalama & GWAS | Bağlantı haritası, LOD skoru, popülasyon yapısı, karma model | GWAS Manhattan grafiği |
| **11–12** | Genomik Seleksiyon | GBLUP, rrBLUP, Bayes-B, tahmin doğruluğu | Python ile GBLUP modeli |
| **13–14** | G×E ve Stabilite | AMMI, GGE biplot, Eberhart-Russell stabilite analizi | Çok lokasyon stabilite raporu |

---

## 2. Kuramsal Yapı: Karma Model ve GBLUP

### 2.1 Doğrusal Karma Model
Genomik ıslah değeri tahmini şu karma modelle yapılır:

$$\mathbf{y} = \mathbf{X}\boldsymbol{\beta} + \mathbf{Z}\mathbf{g} + \boldsymbol{\varepsilon}, \qquad \mathbf{g} \sim N(\mathbf{0}, \mathbf{G}\sigma^2_g)$$

Burada $\mathbf{G}$, SNP markörlerinden hesaplanan genomik akrabalık matrisidir (VanRaden, 2008). Fenotipi ölçülmemiş fide aşamasındaki bitkilerin ıslah değeri yalnızca genotipten tahmin edilebilir.

```mermaid
flowchart LR
    TRN["Eğitim Popülasyonu\n(Genotip + Fenotip)"] --> MOD["GBLUP / Bayes Modeli"]
    CAND["Aday Popülasyon\n(Yalnızca Genotip)"] --> MOD
    MOD --> GEBV["Genomik Islah Değeri\n(GEBV)"]
    GEBV --> SEL["Erken Seleksiyon &\nMelezleme"]
```

---

## 3. Laboratuvar: Python ile Ridge Regresyon Tabanlı Genomik Tahmin (rrBLUP)

Aşağıdaki betik sentetik SNP verisinde markör etkilerini ridge regresyonla tahmin eder ve test popülasyonundaki tahmin doğruluğunu ölçer:

```python
import numpy as np

rng = np.random.default_rng(2026)
n_birey, n_snp = 300, 1000
X = rng.integers(0, 3, size=(n_birey, n_snp)).astype(float)   # 0/1/2 genotip kodlaması
X -= X.mean(axis=0)
gercek_etki = np.zeros(n_snp)
gercek_etki[rng.choice(n_snp, 40, replace=False)] = rng.normal(0, 0.5, 40)  # 40 QTL
g = X @ gercek_etki
y = g + rng.normal(0, g.std() * 1.0, n_birey)                  # h² ≈ 0.5

egitim, test = slice(0, 240), slice(240, None)
lam = n_snp * 1.0                                              # σ²e/σ²β oranı
A = X[egitim].T @ X[egitim] + lam * np.eye(n_snp)
beta = np.linalg.solve(A, X[egitim].T @ (y[egitim] - y[egitim].mean()))
gebv = X[test] @ beta
dogruluk = np.corrcoef(gebv, g[test])[0, 1]
print(f"Genomik tahmin doğruluğu r(GEBV, gerçek G) = {dogruluk:.3f}")
```

---

## 4. Kanonik Ders Kitapları

- **Michael Lynch & Bruce Walsh**, *Genetics and Analysis of Quantitative Traits* (Sinauer).
- **Rex Bernardo**, *Essentials of Plant Breeding* (Stemma Press).
- **Theo Meuwissen, Ben Hayes & Mike Goddard**, *Prediction of Total Genetic Value Using Genome-Wide Dense Marker Maps* (Genetics, 2001).
