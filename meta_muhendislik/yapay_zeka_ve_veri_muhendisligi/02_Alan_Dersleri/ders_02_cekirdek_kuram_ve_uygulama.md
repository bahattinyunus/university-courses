[← Kademe](./README.md) · [📚 Bölüm](../README.md) · [🌌 UAOS Ana Sayfa](../../../readme.md)

# ⚙️ Çekirdek Makine Öğrenmesi, Derin Öğrenme ve Veri Mühendisliği

### *Yapay Zeka ve Veri Mühendisliği · Kademe 02 Ders ve Uygulama Modülü*

> *“Veri mühendisliği olmadan yapay zeka, yakıtsız bir roket motorundan ibarettir.”* — **Andrew Ng**

---

## 1. Haftalık Çekirdek Ders İzlencesi

| Hafta | Konu Başlığı | Kuramsal Odak | Uygulama / Laboratuvar |
| :---: | :--- | :--- | :--- |
| 1–2 | Veri Modelleme ve ETL/ELT Boru Hatları | Şema tasarımı, Apache Parquet, veri kalitesi | DuckDB + Polars ile veri gölü işleme |
| 3–4 | Doğrusal Modeller ve Genelleştirilmiş Doğrusal Modeller | En küçük kareler, lojistik regresyon, Ridge/Lasso | Sıfırdan NumPy lojistik regresyon |
| 5–6 | Karar Ağaçları ve Topluluk Yöntemleri | Bilgi kazancı, Bagging, Gradient Boosting (XGBoost/LightGBM) | Tablosal veri üzerinde hiperparametre ayarı |
| 7–8 | Gözetimsiz Öğrenme ve Temsil İndirgeme | $k$-means, GMM/EM algoritması, PCA, UMAP | Müşteri segmentasyonu ve anomali tespiti |
| 9–10 | Çok Katmanlı Algılayıcılar ve Geri Yayılım | Otomatik türevleme, AdamW, Batch/LayerNorm | PyTorch ile modüler eğitim döngüsü |
| 11–12 | Evrişimli ve Öz-Dikkatli Mimariler (CNN & Transformer) | Evrişim, çok başlıklı öz-dikkat, konum kodlama | Küçük ölçekli Transformer kodlayıcı eğitimi |
| 13–14 | Değerlendirme, Kalibrasyon ve Hata Analizi | ROC-AUC, PR-AUC, ECE, veri sızıntısı denetimi | Uçtan uca çapraz doğrulama raporu |

---

## 2. Biçimsel Modeller

### 2.1 Düzenlileştirilmiş Ampirik Risk Minimizasyonu (ERM)
Sınıflandırma ve regresyonda model parametreleri $\boldsymbol{\theta}$, veri uyumu ile karmaşıklık cezasının toplamını minimize edecek şekilde seçilir:

$$\hat{\boldsymbol{\theta}} = \arg\min_{\boldsymbol{\theta}} \left[ \frac{1}{N} \sum_{i=1}^{N} \mathcal{L}\big(f_{\boldsymbol{\theta}}(\mathbf{x}_i), y_i\big) + \lambda \|\boldsymbol{\theta}\|_2^2 \right]$$

### 2.2 Ölçeklenmiş Nokta Çarpım Dikkat Mekanizması (Scaled Dot-Product Attention)
Modern derin öğrenmenin çekirdek yapı taşı olan Transformer katmanı, sorgu ($\mathbf{Q}$), anahtar ($\mathbf{K}$) ve değer ($\mathbf{V}$) matrisleri üzerinde çalışır:

$$\operatorname{Attention}(\mathbf{Q}, \mathbf{K}, \mathbf{V}) = \operatorname{softmax}\!\left(\frac{\mathbf{Q}\mathbf{K}^\top}{\sqrt{d_k}}\right)\mathbf{V}$$

---

## 3. Uçtan Uca Veri ve Model Eğitim Mimarisi

```mermaid
flowchart LR
    RAW["Ham Veri Kaynakları (Log, DB, Akış)"] --> ING["Veri Alımı ve Doğrulama (Schema Check)"]
    ING --> FS["Öznitelik Deposu (Feature Store / Parquet)"]
    FS --> TR["Eğitim Boru Hattı (PyTorch / LightGBM)"]
    TR --> EVAL["Çapraz Doğrulama ve Kalibrasyon"]
    EVAL --> REG["Model Kayıt Defteri (Model Registry)"]
    REG --> SERV["Çıkarım Servisi (REST / gRPC)"]
```

---

## 4. Uygulamalı Python Laboratuvarı: L2 Düzenlileştirmeli Lojistik Regresyon

Aşağıdaki laboratuvar, dış bir ML kütüphanesi kullanmadan yalnızca `numpy` ile gradyan inişi ve $L_2$ düzenlileştirmesini doğrular:

```python
import numpy as np

def sigmoid(z: np.ndarray) -> np.ndarray:
    return 1.0 / (1.0 + np.exp(-np.clip(z, -500, 500)))

def fit_logistic_l2(X: np.ndarray, y: np.ndarray, lr: float = 0.1, lam: float = 1e-2, steps: int = 500):
    n_samples, n_features = X.shape
    w = np.zeros(n_features)
    b = 0.0
    for _ in range(steps):
        probs = sigmoid(X @ w + b)
        error = probs - y
        grad_w = (X.T @ error) / n_samples + 2.0 * lam * w
        grad_b = np.mean(error)
        w -= lr * grad_w
        b -= lr * grad_b
    loss = -np.mean(y * np.log(probs + 1e-12) + (1 - y) * np.log(1 - probs + 1e-12)) + lam * np.sum(w ** 2)
    return w, b, loss

rng = np.random.default_rng(42)
X_demo = rng.normal(size=(200, 4))
y_demo = (X_demo[:, 0] * 1.5 - X_demo[:, 1] > 0).astype(float)
w_hat, b_hat, final_loss = fit_logistic_l2(X_demo, y_demo)
print(f"Son kayıp: {final_loss:.4f} | Ağırlık normu: {np.linalg.norm(w_hat):.4f}")
```

**Laboratuvar Görevi:** $\lambda \in \{0, 10^{-3}, 10^{-1}, 1.0\}$ değerleri için eğitim ve doğrulama kayıplarını karşılaştırarak yanlılık–varyans eğrisini çiziniz.

---

## 5. Kanonik Ders Kitapları

1. **Christopher M. Bishop & Hugh Bishop**, *Deep Learning: Foundations and Concepts*, Springer, 2024.
2. **Trevor Hastie, Robert Tibshirani, Jerome Friedman**, *The Elements of Statistical Learning* (2nd Ed.), Springer, 2009.
3. **Ian Goodfellow, Yoshua Bengio, Aaron Courville**, *Deep Learning*, MIT Press, 2016.
4. **Martin Kleppmann**, *Designing Data-Intensive Applications*, O'Reilly Media, 2017.
