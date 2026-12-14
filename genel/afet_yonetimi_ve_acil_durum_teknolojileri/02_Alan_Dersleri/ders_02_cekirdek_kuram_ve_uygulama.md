[← Kademe](./README.md) · [📚 Bölüm](../README.md) · [🌌 UAOS Ana Sayfa](../../../readme.md)

# 🛰️ CBS/Uzaktan Algılama, Stokastik Afet Lojistiği ve Kriz Haberleşmesi

### *Afet Yönetimi ve Acil Durum Teknolojileri · Kademe 02 Ders ve Uygulama Modülü*

> *“Kriz anında doğrulanmamış bilgi gürültüdür; zamanında ulaşmayan yardım ise lojistik başarısızlıktır.”* — **İnsani Lojistik İlkesi**

---

## 1. Haftalık Çekirdek Müfredat Planı (14 Hafta)

| Hafta | Alan | İşlenecek Çekirdek Konular | Uygulama / Çıktı |
| :---: | :--- | :--- | :--- |
| **1–2** | CBS & Uzaktan Algılama | Sentinel-1 SAR interferometri (InSAR), optik değişim tespiti, DEM | Afet öncesi/sonrası hasar maskesi |
| **3–4** | Sismik & Taşkın Modelleme | Shakemap interpolasyonu, HEC-RAS taşkın yayılımı, heyelan duyarlılığı | QGIS ile çoklu tehlike katmanı |
| **5–6** | Acil Haberleşme Ağları | Uydu (LEO/GEO), TETRA, LoRa/Meshtastic ad-hoc mesh topolojileri | Kesintisiz ağ kapsama simülasyonu |
| **7–8** | Ön Konumlandırma (Pre-Positioning) | İki aşamalı stokastik programlama, depo yeri seçimi | Stokastik depo optimizasyon modeli |
| **9–10** | İnsani Yardım Rotalama | Kapasite kısıtlı VRP, yol çökmesi olasılığı, İHA destekli teslimat | Python/OR-Tools ile yardım rotalama |
| **11–12** | Kentsel Arama-Kurtarma Tek. | Akustik/sismik dinleme, UWB duvar arkası radar, termal İHA tarama | USAR sensör füzyonu senaryosu |
| **13–14** | Kritik Altyapı Dayanıklılığı | Enerji, su ve hastane şebekelerinin kademeli çökme (cascading failure) analizi | Şebeke dayanıklılık simülasyonu |

---

## 2. Kuramsal Modeller ve Teknoloji Mimarisi

### 2.1 İki Aşamalı Stokastik Afet Lojistiği
1. **Afet Öncesi (First-Stage):** $i \in I$ aday merkezlerinde $x_i$ depo açma ve $s_i$ stok tutma kararları verilir.
2. **Afet Sonrası (Second-Stage, Senaryo $\omega \in \Omega$):** $p_\omega$ olasılıklı senaryoda hasarlı yol kapasiteleri ve talep $d_j(\omega)$ gerçekleşir; amaç toplam maliyet ile **karşılanamayan talep cezasını** en aza indirmektir:

$$\min_{x, s} \; c^{\top} x + \mathbb{E}_{\omega}\left[ Q(x, s, \omega) \right]$$

```mermaid
flowchart LR
    SAT["Uydu & İHA Verisi\n(SAR / Optik / Termal)"] --> GIS["CBS Hasar & Yol\nDurum Motoru"]
    SENSOR["Sismik & IoT Sensörler\n(EEW / Su Seviyesi)"] --> GIS
    GIS --> OPT["Stokastik Lojistik &\nRotalama Çözücüsü"]
    OPT --> HUB["Bölgesel Afet Lojistik\nDepoları"]
    HUB --> FIELD["Saha Ekipleri & Mobil\nSağlık / Barınma"]
```

---

## 3. Sayısal Laboratuvar: Python ile Afet Sonrası Eşitlikçi Yardım Dağıtımı

Aşağıdaki Python betiği, sınırlı acil yardım stokunu (ör. su/tıbbi kit) üç hasarlı bölgeye öncelik ve marjinal fayda azalması (maksimum kapsama / minimum adaletsizlik) gözeterek dağıtır:

```python
# Kısıtlı stok altında ağırlıklı en-küçük-karşılanmayan-oran (Min-Max Deprivation) dağıtımı
bolgeler = [
    {"ad": "Bölge-A", "talep": 1200, "oncelik": 1.5},
    {"ad": "Bölge-B", "talep": 800,  "oncelik": 1.2},
    {"ad": "Bölge-C", "talep": 500,  "oncelik": 1.0},
]
toplam_stok = 1500

# Ağırlıklı oransal tahsis + tam sayı yuvarlama düzeltmesi
agirlikli_toplam = sum(b["talep"] * b["oncelik"] for b in bolgeler)
tahsisler = {}
for b in bolgeler:
    pay = int(toplam_stok * (b["talep"] * b["oncelik"]) / agirlikli_toplam)
    tahsisler[b["ad"]] = min(pay, b["talep"])

kalan = toplam_stok - sum(tahsisler.values())
for b in bolgeler:
    if kalan == 0:
        break
    ek = min(kalan, b["talep"] - tahsisler[b["ad"]])
    tahsisler[b["ad"]] += ek
    kalan -= ek

for b in bolgeler:
    oran = 100 * tahsisler[b["ad"]] / b["talep"]
    print(f"{b['ad']}: Tahsis={tahsisler[b['ad']]} / Talep={b['talep']} (Karşılama: %{oran:.1f})")
```

---

## 4. Kanonik Ders Kitapları

- **M. Tomasini & L. N. Van Wassenhove**, *Humanitarian Logistics* (Palgrave Macmillan).
- **Brian Tomaszewski**, *Geographic Information Systems (GIS) for Disaster Management* (CRC Press).
- **C. Scawthorn & W. F. Chen**, *Earthquake Engineering Handbook* (CRC Press).
