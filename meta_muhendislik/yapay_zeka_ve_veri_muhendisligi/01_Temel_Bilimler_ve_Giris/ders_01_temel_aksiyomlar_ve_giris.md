[← Kademe](./README.md) · [📚 Bölüm](../README.md) · [🌌 UAOS Ana Sayfa](../../../readme.md)

# 📐 Yapay Zeka ve Veri Mühendisliğinin Matematiksel Aksiyomları ve İlk İlkeleri

### *Yapay Zeka ve Veri Mühendisliği · Kademe 01 Ders ve Uygulama Modülü*

> *“Olasılık kuramı, belirsizlik altındaki sağduyunun kalkülüse indirgenmiş hâlidir.”* — **Pierre-Simon Laplace**

---

## 1. İlk İlkeler (First-Principles) Çerçevesi

Modern yapay zeka sistemleri sihirli kara kutular değil; **doğrusal cebir**, **olasılık kuramı**, **bilgi kuramı** ve **dışbükey/dışbükey-olmayan optimizasyon** aksiyomlarının yüksek boyutlu uzaylarda birleştirilmesidir. Bu modül, bir öğrenme algoritmasını sıfırdan türetebilmek için gerekli üç kurucu sütunu formalize eder.

---

## 2. Kurucu Matematiksel Sütunlar

### 2.1 Doğrusal Cebir: Tekil Değer Ayrışımı (SVD)
Herhangi bir $\mathbf{A} \in \mathbb{R}^{m \times n}$ veri matrisi, dikey (ortogonal) dönüşümler ve ölçekleme matrisi cinsinden ayrıştırılabilir; bu yapı PCA, düşük dereceli yaklaşım (LoRA) ve öneri sistemlerinin temelidir:

$$\mathbf{A} = \mathbf{U} \boldsymbol{\Sigma} \mathbf{V}^\top, \qquad \mathbf{U}^\top \mathbf{U} = \mathbf{I}_m, \quad \mathbf{V}^\top \mathbf{V} = \mathbf{I}_n$$

Burada $\boldsymbol{\Sigma} = \operatorname{diag}(\sigma_1, \sigma_2, \dots, \sigma_r)$ tekil değerleri ($\sigma_1 \ge \sigma_2 \ge \dots \ge \sigma_r > 0$) taşır.

### 2.2 Olasılık Kuramı: Bayes Teoremi ve En Büyük Olabilirlik (MLE)
Gözlemlenen $\mathcal{D}$ verisi ışığında model parametresi $\boldsymbol{\theta}$ üzerindeki inanç güncellemesi Bayes aksiyomu ile verilir:

$$p(\boldsymbol{\theta} \mid \mathcal{D}) = \frac{p(\mathcal{D} \mid \boldsymbol{\theta})\, p(\boldsymbol{\theta})}{p(\mathcal{D})} \propto p(\mathcal{D} \mid \boldsymbol{\theta})\, p(\boldsymbol{\theta})$$

Önsel dağılım $p(\boldsymbol{\theta})$ düzgün kabul edildiğinde sonsal maksimizasyon (MAP), En Büyük Olabilirlik Kestirimine (MLE) indirgenir: $\hat{\boldsymbol{\theta}}_{\text{MLE}} = \arg\max_{\boldsymbol{\theta}} \sum_{i=1}^{N} \log p(\mathbf{x}_i \mid \boldsymbol{\theta})$.

### 2.3 Bilgi Kuramı: Shannon Entropisi ve KL Iraksaması
Bir ayrık dağılımın belirsizliği Shannon entropisiyle, gerçek dağılım $P$ ile model dağılımı $Q$ arasındaki bilgi kaybı ise Kullback–Leibler (KL) ıraksamasıyla ölçülür:

$$H(P) = -\sum_{x} P(x) \log_2 P(x), \qquad D_{\text{KL}}(P \,\|\, Q) = \sum_{x} P(x) \log \frac{P(x)}{Q(x)} \ge 0$$

Çapraz entropi kaybı $H(P, Q) = H(P) + D_{\text{KL}}(P \,\|\, Q)$ olduğundan, sınıflandırmada çapraz entropiyi minimize etmek doğrudan KL ıraksamasını minimize etmekle eşdeğerdir.

---

## 3. Kavramsal Bağımlılık Diyagramı

```mermaid
flowchart LR
    LA["Doğrusal Cebir (Vektör Uzayları, SVD)"] --> OPT["Optimizasyon (Gradyan, Hessian)"]
    PR["Olasılık Kuramı (Bayes, MLE/MAP)"] --> IT["Bilgi Kuramı (Entropi, KL Iraksaması)"]
    IT --> LOSS["Kayıp Fonksiyonları (Çapraz Entropi, MSE)"]
    OPT --> LEARN["İstatistiksel Öğrenme ve Genelleme"]
    LOSS --> LEARN
```

---

## 4. Çözümlü Uygulama Problemi

**Problem:** İkili sınıflandırmada gerçek etiket dağılımı $P = (0.8, 0.2)$ ve modelin tahmin ettiği olasılık dağılımı $Q = (0.5, 0.5)$ olsun. $H(P)$, $H(P, Q)$ ve $D_{\text{KL}}(P \,\|\, Q)$ değerlerini bit cinsinden ($\log_2$) hesaplayınız.

**Çözüm:**
1. **Shannon Entropisi:**
   $$H(P) = -\left(0.8 \log_2 0.8 + 0.2 \log_2 0.2\right) \approx -\left(0.8(-0.3219) + 0.2(-2.3219)\right) \approx 0.7219\text{ bit}$$
2. **Çapraz Entropi:**
   $$H(P, Q) = -\left(0.8 \log_2 0.5 + 0.2 \log_2 0.5\right) = -(0.8 + 0.2)(-1) = 1.0000\text{ bit}$$
3. **KL Iraksaması:**
   $$D_{\text{KL}}(P \,\|\, Q) = H(P, Q) - H(P) = 1.0000 - 0.7219 = 0.2781\text{ bit}$$

**Yorum:** Model $Q$, gerçek dağılıma kıyasla örnek başına ortalama $0.2781$ bit ek kodlama maliyeti (bilgi kaybı) üretmektedir. Eğitim sırasında gradyan inişi bu ıraksamayı sıfıra yaklaştırmaya çalışır.

---

## 5. Temel Referans Kaynakları

1. **Gilbert Strang**, *Linear Algebra and Learning from Data*, Wellesley-Cambridge Press, 2019.
2. **Marc Peter Deisenroth, A. Aldo Faisal, Cheng Soon Ong**, *Mathematics for Machine Learning*, Cambridge University Press, 2020.
3. **Thomas M. Cover & Joy A. Thomas**, *Elements of Information Theory* (2nd Ed.), Wiley, 2006.
4. **Sheldon Ross**, *A First Course in Probability* (10th Ed.), Pearson, 2019.
