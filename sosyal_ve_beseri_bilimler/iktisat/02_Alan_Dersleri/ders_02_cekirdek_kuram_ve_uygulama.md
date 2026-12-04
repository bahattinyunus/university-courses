[← Kademe](./README.md) · [📚 Bölüm](../README.md) · [🌌 UAOS Ana Sayfa](../../../readme.md)

# 📈 Çekirdek İktisat Kuramı: Mikro, Makro, Ekonometri ve Oyun Kuramı

### *İktisat · Kademe 02 Ders ve Uygulama Modülü*

> *“İktisat teorisi, hemen uygulamaya hazır yerleşik sonuçlar bütünü değil; sahibinin doğru sonuçlara ulaşmasını sağlayan bir yöntem, bir düşünme tekniğidir.”* — **John Maynard Keynes**

---

## 🎯 Modül Hedefi

Bu çekirdek alan dersi, iktisat disiplininin dört temel sütununu —İleri Mikroiktisat, Makroiktisat, Ekonometri ve Oyun Kuramı— analitik bütünlük içinde işler. Öğrenci, genel denge ve stratejik etkileşim modellerini çözebilmeli, IS-LM / Solow büyüme modellerinde politika şoklarını analiz edebilmeli ve En Küçük Kareler (OLS) tahmincisini Python ile uygulayıp teşhis testlerini yorumlayabilmelidir.

---

## 📅 14 Haftalık Çekirdek Ders Planı

| Hafta | Konu Başlığı | Çekirdek Model ve Analitik Araçlar |
| :---: | :--- | :--- |
| **01–02** | **Mikroiktisat I: Talep ve Refah** | Slutsky denklemi, telafi edilmiş (Hicksgil) talep, tüketici fazlası ve refah değişimi. |
| **03–04** | **Mikroiktisat II: Piyasa Yapıları ve Genel Denge** | Tekel, Cournot/Bertrand oligopolü, Refah İktisadının I. ve II. Temel Teoremleri. |
| **05–06** | **Oyun Kuramı ve Bilgi İktisadı** | Normal/yaygın biçimli oyunlar, Alt-oyun Mükemmel Nash Dengesi (SPNE), asimetrik bilgi ve sinyalleme. |
| **07–08** | **Makroiktisat I: Kısa Dönem Dengesi** | IS-LM-PC (Yeni Keynesyen 3-Denklem) modeli, para ve maliye politikası aktarım mekanizmaları. |
| **09–10** | **Makroiktisat II: Uzun Dönem Büyüme** | Solow-Swan sermaye birikimi modeli, Altın Kural ve içsel büyüme (Romer) temelleri. |
| **11–12** | **Ekonometri I: Klasik Doğrusal Regresyon** | Çoklu OLS tahmincisi, Gauss-Markov varsayımları (BLUE) ve hipotez testleri ($t$, $F$). |
| **13–14** | **Ekonometri II: Varsayım İhlalleri ve Panel** | Değişen varyans (White/HC3), otokorelasyon, sabit etkiler (FE) ve araç değişkenler (2SLS) giriş. |

---

## 🧮 Çekirdek Biçimsel Modeller

### 1. Slutsky Denklemi (Fiyat Değişiminin Ayrıştırılması)
$$\frac{\partial x_i(p, M)}{\partial p_j} = \underbrace{\frac{\partial h_i(p, u)}{\partial p_j}}_{\text{İkame Etkisi}} - \underbrace{\frac{\partial x_i(p, M)}{\partial M} x_j}_{\text{Gelir Etkisi}}$$

### 2. Solow-Swan Büyüme Modeli Temel Hareket Denklemi
Etkin işçi başına sermaye $k = K/(AL)$ için durağan durum ($\dot{k} = 0$) koşulu:
$$\dot{k} = s\, f(k) - (n + g + \delta) k = 0 \implies s\, f(k^*) = (n + g + \delta) k^*$$

### 3. Çoklu Doğrusal Regresyon (EKK / OLS) Matris Çözümü
$$y = X\beta + u \implies \hat{\beta}_{\text{OLS}} = (X^\top X)^{-1} X^\top y$$

```mermaid
flowchart LR
    M["İktisadi Kuram & Model<br/>(Mikro / Makro / Oyun)"] --> H["Test Edilebilir Hipotez<br/>(Örn: Eğitim -> Ücret)"]
    H --> D["Veri Toplama & Temizleme<br/>(Kesit / Panel / Zaman Serisi)"]
    D --> E["Ekonometrik Tahmin<br/>(OLS / Robust SE / FE)"]
    E --> T["Teşhis ve Nedensellik Kontrolü<br/>(İçsellik, Heteroskedastisite)"]
    T --> P["Politika Çıkarımı ve Geri Bildirim"]
```

---

## 💻 Uygulamalı Ekonometri Laboratuvarı: Python ile Mincer Ücret Denklemi (OLS)

Aşağıdaki Python betiği, insan sermayesi teorisindeki klasik **Mincer Ücret Denklemi**'ni ($\ln w_i = \beta_0 + \beta_1 \text{Eğitim}_i + \beta_2 \text{Deneyim}_i + \beta_3 \text{Deneyim}_i^2 + u_i$) sentetik veri üzerinde heteroskedastisiteye dirençli (`HC3`) standart hatalarla tahmin eder:

```python
import numpy as np
import pandas as pd
import statsmodels.api as sm

rng = np.random.default_rng(42)
n = 500
educ = rng.integers(8, 21, size=n)
exper = rng.integers(0, 35, size=n)
u = rng.normal(0, 0.25 + 0.005 * exper, size=n)  # Değişen varyanslı hata

log_wage = 1.2 + 0.095 * educ + 0.045 * exper - 0.0008 * (exper ** 2) + u
df = pd.DataFrame({"log_wage": log_wage, "educ": educ, "exper": exper, "exper_sq": exper ** 2})

X = sm.add_constant(df[["educ", "exper", "exper_sq"]])
model = sm.OLS(df["log_wage"], X).fit(cov_type="HC3")
print(model.summary().tables[1])
```

**Laboratuvar Görevi:** $\hat{\beta}_1$ katsayısını yüzde getiri olarak yorumlayın (`%9.5` ek yıl getirisi) ve $-\hat{\beta}_2 / (2\hat{\beta}_3)$ formülüyle ücretin maksimize olduğu deneyim yılını hesaplayın.

---

## 📚 Kanonik Ders Kitapları

1. **Andreu Mas-Colell, Michael D. Whinston & Jerry R. Green**, *Microeconomic Theory* — Mikroiktisat ve genel dengenin küresel standardı.
2. **Hal R. Varian**, *Microeconomic Analysis* — Optimizasyon, dualite ve oyun kuramı.
3. **Olivier Blanchard**, *Macroeconomics* — Modern kısa/orta/uzun dönem makroekonomi analizi.
4. **Jeffrey M. Wooldridge**, *Introductory Econometrics: A Modern Approach* — Uygulamalı ekonometrinin başucu kitabı.
5. **Robert Gibbons**, *Game Theory for Applied Economists* — İktisatçılar için stratejik oyunlar.
