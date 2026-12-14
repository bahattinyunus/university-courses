[← Kademe](./README.md) · [📚 Bölüm](../README.md) · [🌌 UAOS Ana Sayfa](../../../readme.md)

# 🧬 Kantitatif Genetik, Islahçı Denklemi ve Seleksiyonun Temel Aksiyomları

### *Biyolojik Islah Teknolojisi · Kademe 01 Ders ve Uygulama Modülü*

> *“Varyasyon olmadan seleksiyon, seleksiyon olmadan ilerleme olmaz.”* — **Charles Darwin & Ronald A. Fisher (uyarlama)**

---

## 🎯 Modülün Amacı

Kademe 01; bitki ıslahının matematiksel temelini oluşturan kantitatif genetik modellerini, Hardy-Weinberg dengesini ve seleksiyona yanıtı tahmin eden ıslahçı denklemini kurar.

---

## ⚖️ Islah Biliminin Temel Aksiyomları

### 1. Fenotipik Varyansın Ayrıştırılması
Bir özelliğin toplam fenotipik varyansı genetik, çevresel ve etkileşim bileşenlerine ayrılır:

$$\sigma^2_P = \sigma^2_A + \sigma^2_D + \sigma^2_I + \sigma^2_E + \sigma^2_{G \times E}$$

Burada $\sigma^2_A$ eklemeli, $\sigma^2_D$ dominans, $\sigma^2_I$ epistatik varyanstır. Seleksiyonla kalıcı olarak aktarılabilen yalnızca eklemeli varyanstır.

### 2. Islahçı Denklemi (Breeder's Equation)
Yıllık genetik kazanç; seleksiyon yoğunluğu $i$, seleksiyon doğruluğu $r$, eklemeli genetik standart sapma $\sigma_A$ ve kuşak süresi $L$ ile belirlenir:

$$\Delta G = \frac{i \cdot r \cdot \sigma_A}{L}$$

Genomik seleksiyon ve hızlandırılmış ıslah, $r$'yi artırıp $L$'yi kısaltarak genetik kazancı katlar.

### 3. Hardy-Weinberg Dengesi
Rastgele çiftleşen büyük bir popülasyonda alel frekansları $p$ ve $q$ ($p + q = 1$) için genotip frekansları kuşaklar boyu sabit kalır:

$$p^2 + 2pq + q^2 = 1$$

```mermaid
flowchart LR
    VAR["Genetik Varyasyon\n(Germplazm, Melezleme, Mutasyon)"] --> EVAL["Fenotipleme &\nGenotipleme"]
    EVAL --> SEL["Seleksiyon\n(i, r, h²)"]
    SEL --> REC["Rekombinasyon\n(Yeni Melezler)"]
    REC --> VAR
    SEL --> REL["Çeşit Tescili"]
```

---

## 🔬 Çözümlü Uygulama: Buğday Veriminde Seleksiyona Yanıt

**Problem:** Bir buğday popülasyonunda dekar verim ortalaması $450\text{ kg}$, fenotipik standart sapma $\sigma_P = 40\text{ kg}$ ve dar anlamda kalıtım derecesi $h^2 = 0.35$'tir. En iyi %10'luk bitkiler seçilmiştir (seleksiyon yoğunluğu $i = 1.755$).

1. **Seleksiyon Farklılığı:** $S = i \cdot \sigma_P = 1.755 \times 40 = 70.2\text{ kg}$
2. **Seleksiyona Yanıt:** $R = h^2 \cdot S = 0.35 \times 70.2 \approx 24.6\text{ kg}$
3. **Beklenen Yeni Ortalama:** $450 + 24.6 = 474.6\text{ kg/da}$ (bir kuşakta yaklaşık %5.5 artış).

**Yorum:** Kalıtım derecesi düşük özelliklerde (ör. kuraklık toleransı, $h^2 \approx 0.15$) fenotipik seçim verimsizdir; bu durumda markör destekli veya genomik seleksiyon tercih edilir.

---

## 📚 Temel Kaynaklar

- **D. S. Falconer & T. F. C. Mackay**, *Introduction to Quantitative Genetics*.
- **Rex Bernardo**, *Breeding for Quantitative Traits in Plants* (Stemma Press).
- **Neal C. Stoskopf vd.**, *Plant Breeding: Theory and Practice* (Westview).
