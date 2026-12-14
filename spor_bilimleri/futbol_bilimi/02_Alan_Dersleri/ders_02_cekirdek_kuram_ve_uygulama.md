[← Kademe](./README.md) · [📚 Bölüm](../README.md) · [🌌 UAOS Ana Sayfa](../../../readme.md)

# 📊 Antrenman Planlama, GPS Yük İzleme ve Futbol Analitiği

### *Futbol Bilimi · Kademe 02 Ders ve Uygulama Modülü*

> *“Ölçemediğiniz şeyi geliştiremezsiniz; ancak her ölçtüğünüz şey de önemli değildir.”* — **Spor Bilimi İlkesi**

---

## 1. Haftalık Çekirdek Müfredat Planı (14 Hafta)

| Hafta | Alan | İşlenecek Çekirdek Konular | Uygulama Çıktısı |
| :---: | :--- | :--- | :--- |
| **1–2** | Periyodizasyon | Taktik periyodizasyon (Frade), maç günü (MD-4 … MD+1) yapısı | Haftalık mikro döngü planı |
| **3–4** | Kuvvet & Güç | Squat, Nordic hamstring, pliometri, hız-kuvvet profili | Bireysel kuvvet programı |
| **5–6** | GPS & Yük İzleme | HSR, sprint, ivmelenme/yavaşlama, ACWR, EWMA | Takım yük raporu |
| **7–8** | Küçük Alan Oyunları | Oyuncu sayısı ve alan boyutunun fizyolojik etkisi | SSG yük karşılaştırması |
| **9–10** | Olay Verisi Analitiği | xG modeli, şut haritaları, pas ağları | Lojistik regresyon xG modeli |
| **11–12** | Takip Verisi Analitiği | Pitch control, savunma blok kompaktlığı, EPV | Mekânsal kontrol görselleştirmesi |
| **13–14** | Sakatlık Önleme & Dönüş | Hamstring/ACL risk faktörleri, sahaya dönüş (RTP) protokolü | RTP karar algoritması |

---

## 2. Kuramsal Yapı: xG Lojistik Modeli ve Pitch Control

### 2.1 Beklenen Gol (xG) Lojistik Regresyonu
Şutun gole dönüşme olasılığı, kaleye uzaklık $d$ ve kale açısı $\theta$ gibi özelliklerle modellenir:

$$xG = P(\text{Gol} \mid d, \theta) = \frac{1}{1 + e^{-(\beta_0 + \beta_1 d + \beta_2 \theta)}}$$

Kale açısı, şut noktasından iki direğe çizilen doğrular arasındaki açıdır; kale genişliği $7.32\text{ m}$ için açı arttıkça xG yükselir.

```mermaid
flowchart LR
    GPS["GPS / Takip Verisi\n(10–25 Hz)"] --> LOAD["Fiziksel Yük Metrikleri\n(HSR, Sprint, ACWR)"]
    EVT["Olay Verisi\n(Pas, Şut, Müdahale)"] --> MOD["Analitik Modeller\n(xG, EPV, Pitch Control)"]
    LOAD --> DEC["Teknik Ekip Kararı\n(Kadro, Yük, Taktik)"]
    MOD --> DEC
```

---

## 3. Analitik Laboratuvar: Python ile Geometrik xG Hesabı

Aşağıdaki betik şut konumundan kale açısını hesaplar ve basitleştirilmiş katsayılarla xG tahmin eder:

```python
import math

KALE_GENISLIK = 7.32  # metre

def kale_acisi(x, y):
    # x: kale çizgisine uzaklık, y: kale merkezinden yatay sapma (metre)
    a = math.atan2(KALE_GENISLIK * x, x**2 + y**2 - (KALE_GENISLIK / 2) ** 2)
    return a if a > 0 else a + math.pi

def xg(x, y, b0=-1.20, b_mesafe=-0.11, b_aci=1.60):
    d = math.hypot(x, y)
    z = b0 + b_mesafe * d + b_aci * kale_acisi(x, y)
    return 1 / (1 + math.exp(-z))

for ad, (x, y) in {"Penaltı noktası": (11, 0), "Ceza sahası köşesi": (16.5, 15), "Uzak mesafe": (28, 5)}.items():
    print(f"{ad:20s}: açı={math.degrees(kale_acisi(x, y)):5.1f}°  xG={xg(x, y):.3f}")
```

---

## 4. Kanonik Ders Kitapları

- **Christopher Carling, Thomas Reilly & A. Mark Williams**, *Performance Assessment for Field Sports* (Routledge).
- **Ian McHale & Laurie Shaw**, Friends of Tracking açık eğitim serisi (Pitch Control & EPV).
- **Rory Smith**, *Expected Goals: The Story of How Data Conquered Football* (Mudlark).
