# 🌱 Toprak Mikrobiyomu, Karbon Tutulumu ve Hassas Tarım Optimizasyonu
### *İleri Toprak Bilimi Araştırma Raporu & Biyojeokimyasal Sistem Modellemesi Monografı (2026+)*

> **Odak Alanı:** Toprak Organik Karbonu (RothC/CENTURY), Rizosfer Mikrobiyom Ağları, Değişken Oranlı Gübreleme (VRA), Hiperspektral NDVI Optimizasyonu

> *“Toprak yalnızca inert bir mineral taşıyıcı değil; trilyonlarca mikrobiyal simbiyonun küresel karbon döngüsünü ve bitki besin akışını yönettiği canlı bir biyoreaktördür.”*

---

## 📌 1. Giriş ve Kuramsal Temeller

Yoğun tarımsal uygulamalarda standart dozda uygulanan sentetik azotlu gübrelerin yalnızca %35–50'si hedef kültür bitkisi tarafından alınabilmekte; geri kalanı nitrat yıkanması ($\text{NO}_3^-$) veya azot oksit ($\text{N}_2\text{O}$) emisyonu olarak biyosfere karışmaktadır. Bu ekolojik ve ekonomik kaybı tersine çevirmek için **Hassas Tarım (Precision Agriculture)**, **Toprak Organik Karbonu (SOC) Dinamiği** ve **Rizosfer Mikrobiyom Mühendisliği** tek bir kapalı döngü karar çerçevesinde birleştirilmektedir.

Toprak mikrobiyomunun (arbusküler mikorizal mantarlar, *Rhizobium* ve *Azospirillum* suşları) karbon kullanım verimliliği (Carbon Use Efficiency - CUE), bitkisel atıkların kararlı mineral-ilişkili organik maddeye (MAOM) dönüşüm hızını doğrudan belirler. Bu monograf, çok havuzlu karbon bozunma denklemlerini uydu/İHA tabanlı değişken oranlı azot optimizasyonu ile bütünleştirmektedir.

---

## 📐 2. Matematiksel ve Biçimsel Modeller

### 2.1. RothC Çok Havuzlu Toprak Organik Karbonu (SOC) Dinamiği
Coleman ve Jenkinson (1996) RothC modelinde toprak organik karbonu; ayrışabilir bitki materyali ($C_{\text{DPM}}$), dirençli bitki materyali ($C_{\text{RPM}}$), mikrobiyal biyokütle ($C_{\text{BIO}}$) ve humikleşmiş organik madde ($C_{\text{HUM}}$) havuzlarına ayrılır. Her $i$ havuzu için birinci mertebeden bozunma kinetiği sıcaklık ($a$), nem ($b$) ve toprak örtüsü ($c$) çarpanlarıyla ölçeklenir:

$$\frac{dC_i}{dt} = I_i(t) - a(T) \cdot b(W) \cdot c(V) \cdot k_i C_i(t) + \sum_{j \neq i} \alpha_{ji} a b c \, k_j C_j(t)$$

Burada $\alpha_{ji}$ mikrobiyal CUE ve kil içeriğine bağlı transfer katsayısını temsil eder; net $\text{CO}_2$ mineralizasyon oranı $1 - \sum_i \alpha_{ji}$ ile belirlenir.

### 2.2. Kısıtlı Değişken Oranlı Azot (VRA) ve NDVI Verim Fonksiyonu
Bir parsel hücresi $(x, y)$ için spektral bitki indeksinden ($\text{NDVI} = \frac{\rho_{\text{NIR}} - \rho_{\text{RED}}}{\rho_{\text{NIR}} + \rho_{\text{RED}}}$) tahmin edilen potansiyel verim $Y_0$ ve kuadratik azot tepki eğrisi altında net ekonomik kârı maksimize ederken nitrat yıkanma cezasını ($\gamma_{\text{env}}$) sınırlayan amaç fonksiyonu:

$$\max_{N(x, y) \ge 0} \; J(N) = P_Y \left[ Y_0 + \beta_1 N - \beta_2 N^2 \right] - P_N N - \gamma_{\text{env}} \max\left(0, N - N_{\text{uptake}}(x, y)\right)^2$$

### 2.3. Mikrobiyal Karbon Kullanım Verimliliği (CUE) Dengesi
Mikrobiyal biyokütle sentezinin toplam karbon alımına oranı $\text{CUE} = \frac{G_{\text{bio}}}{G_{\text{bio}} + R_{\text{resp}}}$, substrat $C:N$ stokiyometrisi ve sıcaklık duyarlılığı altında MAOM birikimini kontrol eder.

---

## 🏗️ 3. Sistem Mimarisi

```mermaid
graph TD
    Sat["Uydu ve IHA Hiperspektral Goruntuleme NDVI NDRE"]
    Soil["Yerinde Toprak Sensorleri EC Nem pH NO3"]
    Meta["16S rRNA ITS Metagenomik Mikrobiyom Profili"]
    RothC["RothC CENTURY Biyojeokimyasal Karbon Simulatoru"]
    VRA["Mekansal Verim ve Azot Tepki Optimizasyon Motoru"]
    ISO["ISOBUS Degisken Oranli Gubreleme Haritasi"]
    MRV["Dogrulanabilir Karbon Kredisi MRV Denetimi"]

    Sat --> VRA
    Soil --> RothC
    Soil --> VRA
    Meta --> RothC
    RothC --> MRV
    VRA --> ISO
    ISO --> MRV
```

---

## 📊 4. Karşılaştırmalı Analiz Matrisi

| Yaklaşım / Teknoloji | Karbon İzleme Doğruluğu | Azot Kullanım Verimliliği (NUE) | Uygulama Ölçeği | Sensör / Analiz Maliyeti |
| :--- | :---: | :---: | :---: | :---: |
| **Tek Tip Geleneksel Gübreleme** | Yok | Düşük (%35–45) | Tarla bütünü | Çok Düşük |
| **Uydu NDVI Tabanlı VRA** | Dolaylı (biyokütle vekili) | Yüksek (%60–72) | 10 m × 10 m piksel | Düşük (Sentinel-2 ücretsiz) |
| **Proksimal Sensör + Hiperspektral İHA** | Orta (üst toprak kalibrasyonu) | Çok Yüksek (%70–82) | Alt-metre (cm) | Orta–Yüksek |
| **RothC + Metagenomik Entegrasyon** | Çok Yüksek (havuz bazlı) | Yüksek (mineralizasyon dahil) | Yönetim bölgesi | Yüksek (dizileme maliyeti) |
| **Biyogübre (Mikrobiyal İnokülant) + VRA** | Çok Yüksek (MAOM artışı) | En Yüksek (%78+) | Kök bölgesi (rizosfer) | Orta |

---

## 💻 5. Referans Python Uygulaması

```python
"""Toprak Organik Karbonu (RothC Ayrık Adım) ve Ekonomik/Ekolojik VRA Optimizasyonu"""
import math
from typing import Dict

def step_rothc_pools(
    pools: Dict[str, float], c_dpm: float, c_rpm: float, temp_c: float, moisture: float, clay_pct: float = 25.0
) -> Dict[str, float]:
    """4 aktif SOC havuzunu (DPM, RPM, BIO, HUM) aylık (dt=1/12 yıl) adımda günceller (tC/ha)."""
    t_fac = 47.91 / (1.0 + math.exp(106.06 / (temp_c + 18.27))) if temp_c > -18.0 else 0.0
    rate_mod = t_fac * moisture
    k_rates = {"DPM": 10.0, "RPM": 0.3, "BIO": 0.66, "HUM": 0.02}
    co2_ratio = 1.67 * (1.85 + 1.60 * math.exp(-0.0786 * clay_pct))
    retained = 1.0 / (1.0 + co2_ratio)
    decomposed, remaining = {}, {}
    for name, k in k_rates.items():
        dec = pools[name] * (1.0 - math.exp(-k * rate_mod / 12.0))
        decomposed[name] = dec
        remaining[name] = pools[name] - dec
    tot = sum(decomposed.values())
    return {
        "DPM": remaining["DPM"] + c_dpm,
        "RPM": remaining["RPM"] + c_rpm,
        "BIO": remaining["BIO"] + tot * retained * 0.46,
        "HUM": remaining["HUM"] + tot * retained * 0.54,
    }

def optimize_vra_nitrogen(ndvi: float, soil_n: float, p_y: float = 0.28, p_n: float = 1.10, gamma: float = 0.015) -> float:
    """NDVI tabanlı verim potansiyeli ve yıkanma cezası altında optimal azot dozunu (kg/ha) seçer."""
    cap = 110.0 + 130.0 * max(0.0, min(ndvi, 0.9))
    b1, b2 = 22.0 * (0.6 + ndvi), 0.065
    best_n, best_obj = 0.0, -1e9
    for n_rate in range(0, 260, 2):
        tot_n = n_rate + soil_n
        obj = p_y * (b1 * tot_n - b2 * tot_n ** 2) - p_n * n_rate - gamma * max(0.0, tot_n - cap) ** 2
        if obj > best_obj:
            best_obj, best_n = obj, float(n_rate)
    return best_n

if __name__ == "__main__":
    soc = {"DPM": 0.4, "RPM": 4.2, "BIO": 1.1, "HUM": 38.0}
    for _ in range(12):
        soc = step_rothc_pools(soc, c_dpm=0.18, c_rpm=0.12, temp_c=16.5, moisture=0.85)
    print(f"1 Yıl Sonu Toplam SOC: {sum(soc.values()):.2f} tC/ha | Önerilen VRA Azot: {optimize_vra_nitrogen(0.68, 35.0):.1f} kg/ha")
```

---

## 📚 6. Kanonik Bibliyografya ve Temel Eserler

1. **Coleman, K., & Jenkinson, D. S. (1996):** *“RothC-26.3 - A Model for the Turnover of Carbon in Soil”*, Evaluation of Soil Organic Matter Models, Springer, 237–246.
2. **Parton, W. J., Schimel, D. S., Cole, C. V., & Ojima, D. S. (1987):** *“Analysis of Factors Controlling Soil Organic Matter Levels in Great Plains Grasslands (CENTURY)”*, Soil Science Society of America Journal, 51(5), 1173–1179.
3. **Cotrufo, M. F., Wallenstein, M. D., Boot, C. M., Denef, K., & Paul, E. (2013):** *“The Microbial Efficiency-Matrix Stabilization (MEMS) Framework Integrates Plant Litter Decomposition with Soil Organic Matter Stabilization”*, Global Change Biology, 19(4), 988–995.
4. **Tao, F., Huang, Y., Hungate, B. A., et al. (2023):** *“Microbial Carbon Use Efficiency Promotes Global Soil Carbon Storage”*, Nature, 618, 981–985.
5. **Gebbers, R., & Adamchuk, V. I. (2010):** *“Precision Agriculture and Food Security”*, Science, 327(5967), 828–831.
6. **Mulla, D. J. (2013):** *“Twenty Five Years of Remote Sensing in Precision Agriculture: Key Advances and Remaining Knowledge Gaps”*, Biosystems Engineering, 114(4), 358–371.

---

## 🔬 7. Açık Araştırma Problemleri (2026+)

- **Mikrobiyom-Bilinçli Biyojeokimyasal Modeller (Microbial-Explicit SOC):** Klasik birinci mertebeden doğrusal bozunma katsayıları yerine, enzim kinetiği ve mikrobiyal CUE geri bildirimlerini içeren doğrusal olmayan RothC/MIMICS hibrit modellerinin tarla ölçeğinde kalibrasyonu.
- **Düşük Maliyetli MRV (İzleme, Raporlama ve Doğrulama) Protokolleri:** Fiziksel toprak örnekleme sayısını %80 azaltırken Sentinel-2/PRISMA hiperspektral verileri ve veri asimilasyonu ile karbon kredisi belirsizliğini $< \%5$ bandında tutmak.
- **Sentetik Mikrobiyal Konsorsiyumların (SynCom) Rizosfer Kalıcılığı:** Tasarlanan azot fiksasyonu konsorsiyumlarının yerli toprak mikroflorasıyla rekabetten sağ çıkmasını sağlayacak rizosfer niş mühendisliği.
