[← Kademe](./README.md) · [📚 Bölüm](../README.md) · [🌌 UAOS Ana Sayfa](../../../readme.md)

# 📐 Tasarı Geometri, Strüktür Mekaniği ve Yapı Fiziği Aksiyomları

### *Mimarlık · Kademe 01 Ders ve Uygulama Modülü*

> *“Strüktür, mimarlıkta yalnızca ayakta kalmanın aracı değil; mekâna biçim ve ışık veren sessiz müziktir.”* — **Louis I. Kahn**

---

## 🎯 Modülün Amacı

Kademe 01; mimari biçimin arkasındaki fiziksel yasaları — kuvvet dengesi, eğilme momenti, ısı transferi ve akustik sönümleme ilkelerini — tasarı geometri ve strüktürel sezgiyle bütünleştirir.

---

## ⚖️ Mimarlık ve Yapı Biliminin Temel Aksiyomları

### 1. Statik Denge ve Eğilme Gerilmesi
Her taşıyıcı sistem, üzerine etkiyen düşey ve yatay (deprem/rüzgâr) yükleri zemine güvenle aktarırken statik denge denklemlerini ($\sum F_x = 0, \sum F_y = 0, \sum M = 0$) sağlar. $M$ eğilme momenti altındaki bir kirişte en büyük normal gerilme $\sigma_{\max}$:

$$\sigma_{\max} = \frac{M \, c}{I}, \qquad I_{\text{dikdörtgen}} = \frac{b h^3}{12}$$

Atalet momenti $I$, kesit yüksekliğinin **küpüyle** ($h^3$) arttığı için kirişin dik konumda kullanılması yatay konuma göre katbekat fazla rijitlik sağlar.

### 2. Çok Katmanlı Yapı Kabuğunda Isı Geçirgenliği ($U$-Değeri)
İç yüzey direnci $R_{si}$, dış yüzey direnci $R_{se}$ ve $k$ katman kalınlığı $d_i$ ile ısı iletkenliği $\lambda_i$ olan bir dış duvarda toplam ısıl direnç ve $U$-değeri:

$$R_T = R_{si} + \sum_{i=1}^{k} \frac{d_i}{\lambda_i} + R_{se}, \qquad U = \frac{1}{R_T} \quad \left(\text{W/m}^2\text{K}\right)$$

### 3. Performans Odaklı Mimari Tasarım Döngüsü

```mermaid
flowchart LR
    PROG["Program & Bağlam\n(İklim, Topoğrafya, Kentsel Doku)"] --> FORM["Mekânsal Kurgu &\nStrüktür Seçimi"]
    FORM --> PHYS["Yapı Fiziği Simülasyonu\n(Gün Işığı, Isı, Rüzgâr)"]
    PHYS -->|"Performans Yetersiz"| FORM
    PHYS -->|"Optimum Denge"| DET["1/20 & 1/5 Tektonik\nDetay Çözümü"]
```

---

## 🔬 Çözümlü Uygulama: Dış Duvar Isı Yalıtım Kalınlığı ve $U$-Değeri Hesabı

**Problem:** Bir yapının dış duvarı içten dışa şu katmanlardan oluşmaktadır: 2 cm alçı sıva ($\lambda = 0.70$), 19 cm gazbeton blok ($\lambda = 0.14$), $d_{\text{yal}}$ cm taşyünü ($\lambda = 0.035$) ve 2 cm dış sıva ($\lambda = 0.87$). Yüzey dirençleri $R_{si} = 0.13$ ve $R_{se} = 0.04\text{ m}^2\text{K/W}$ iken hedefin $U \le 0.25\text{ W/m}^2\text{K}$ olması için en az kaç cm taşyünü gereklidir?

1. **Gerekli Toplam Direnç:** $R_{T,\text{gerekli}} = 1 / 0.25 = 4.00\text{ m}^2\text{K/W}$.
2. **Yalıtımsız Mevcut Direnç:**
   $$R_{\text{mevcut}} = 0.13 + \frac{0.02}{0.70} + \frac{0.19}{0.14} + \frac{0.02}{0.87} + 0.04 \approx 0.13 + 0.029 + 1.357 + 0.023 + 0.04 = 1.579\text{ m}^2\text{K/W}$$
3. **Gerekli Yalıtım Direnci ve Kalınlığı:**
   $$R_{\text{yal}} = 4.00 - 1.579 = 2.421\text{ m}^2\text{K/W} \implies d_{\text{yal}} = 2.421 \times 0.035 \approx 0.0847\text{ m} \approx 8.5\text{ cm}$$
   Piyasa standardı olarak **10 cm taşyünü** seçildiğinde $U \approx 0.225\text{ W/m}^2\text{K}$ ile yüksek enerji verimliliği sağlanır.

---

## 📚 Temel Kaynaklar

- **Mario Salvadori**, *Why Buildings Stand Up* (W. W. Norton) — Strüktürel sezginin klasik kitabı.
- **Norbert Lechner**, *Heating, Cooling, Lighting: Sustainable Design Methods for Architects* (Wiley).
- **Andrea Deplazes**, *Constructing Architecture* (Birkhäuser).
