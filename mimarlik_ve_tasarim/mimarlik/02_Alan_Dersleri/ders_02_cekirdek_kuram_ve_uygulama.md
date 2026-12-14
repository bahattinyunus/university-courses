[← Kademe](./README.md) · [📚 Bölüm](../README.md) · [🌌 UAOS Ana Sayfa](../../../readme.md)

# 🏗️ Mimari Tasarım Stüdyosu, Parametrik Geometri ve Çevresel Simülasyon

### *Mimarlık · Kademe 02 Ders ve Uygulama Modülü*

> *“İyi bir bina yalnızca biçim yaratmaz; gün ışığını yakalar, rüzgârı yönlendirir, malzemeyi israf etmeden strüktürü zarafete dönüştürür.”* — **Renzo Piano (uyarlama)**

---

## 1. Haftalık Çekirdek Müfredat Planı (14 Hafta)

| Hafta | Alan | İşlenecek Çekirdek Konular | Stüdyo / Laboratuvar Çıktısı |
| :---: | :--- | :--- | :--- |
| **1–2** | Mimarlık Tarihi & Kuramı | Antikite'den Rönesans'a, Osmanlı (Sinan), Modernizm ve Eleştirel Bölgeselcilik | Analitik tipoloji ve kesit eskizleri |
| **3–4** | Stüdyo Program & Konsept | Kentsel bağlam analizi, sirkülasyon omurgası, güneş/rüzgâr diyagramı | Konsept paftası & 1/200 kütle maketi |
| **5–6** | Yapı Teknolojisi & Kabuk | Giydirme cephe, eğimli çatı, temel/su yalıtımı, yangın kompartımanı | 1/20 sistem detayı kesit çizimi |
| **7–8** | Akustik & Aydınlatma Fiziği | Sabine çınlama süresi ($RT_{60}$), kamaşma (UGR), gölgeleme elemanları | Konferans salonu akustik hesabı |
| **9–10** | BIM & OpenBIM (IFC4) | Parametrik family/bileşen üretimi, disiplinlerarası çakışma kontrolü (MEP) | 1/50 BIM uygulama modeli |
| **11–12** | Hesaplamalı Tasarım | Çekici noktalar, güneş açısına duyarlı kinetik cephe, Voronoi kafesleri | Grasshopper / Python parametrik kabuk |
| **13–14** | Stüdyo Final Jürisi | Tüm pafta, fiziksel maket, enerji/karbon özeti ve jüri savunması | Final jüri sunumu & portfolyo |

---

## 2. Kuramsal Modeller: Akustik Çınlama ve Parametrik Cephe Rasyonalizasyonu

### 2.1 Sabine Çınlama Süresi Denklemi
Hacmi $V$ ($\text{m}^3$), yüzey alanları $S_i$ ve ses yutuculuk katsayıları $\alpha_i$ olan bir salonda sesin 60 dB sönümlenme süresi:

$$RT_{60} = \frac{0.161 \, V}{\sum_{i} S_i \alpha_i} \quad (\text{saniye})$$

Konuşma netliği için $0.6\text{–}1.0\text{ s}$, senfonik müzik salonları için $1.8\text{–}2.2\text{ s}$ hedeflenir.

```mermaid
flowchart LR
    SITE["Arazi & İklim Verisi\n(EPW Hava Dosyası + GIS)"] --> PARA["Parametrik Kütle &\nGüneş Kırıcı Geometri"]
    PARA --> SIM["Simülasyon Motoru\n(EnergyPlus / Radiance / FEA)"]
    SIM --> OPT["Çok Amaçlı Optimizasyon\n(Min Karbon + Max Gün Işığı)"]
    OPT --> BIM["OpenBIM IFC4 &\n1/20 Detay Paftaları"]
```

---

## 3. Hesaplamalı Yapı Fiziği Laboratuvarı: Python ile Oda Akustiği ($RT_{60}$) Hesabı

Aşağıdaki Python betiği; bir amfi/stüdyo mekânının yüzey malzemelerine göre 500 Hz frekansındaki Sabine çınlama süresini ($RT_{60}$) hesaplayıp akustik hedefin tutturulup tutturulmadığını denetler:

```python
# 18m x 12m x 4.5m konferans/stüdyo salonu akustik kontrolü
en, boy, yukseklik = 18.0, 12.0, 4.5
hacim = en * boy * yukseklik
duvar_alani = 2 * (en + boy) * yukseklik

# Yüzeyler: (ad, alan_m2, yutuculuk_alpha_500Hz)
yuzeyler = [
    ("Zemin (Halı kaplı)", en * boy, 0.30),
    ("Tavan (Akustik alçı/panel)", en * boy, 0.72),
    ("Yan Duvarlar (Delikli ahşap akustik)", duvar_alani * 0.65, 0.55),
    ("Arka/Ön Duvar & Cam", duvar_alani * 0.35, 0.12),
]

toplam_yutma = sum(alan * alpha for _, alan, alpha in yuzeyler)
rt60 = 0.161 * hacim / toplam_yutma
print(f"Salon Hacmi: {hacim:.1f} m³ | Toplam Ses Yutma (A): {toplam_yutma:.2f} Sabin")
print(f"Sabine RT60 = {rt60:.2f} s (Hedef konuşma aralığı: 0.60 - 1.00 s)")
assert 0.60 <= rt60 <= 1.00, "Akustik panel oranını artırın!"
```

---

## 4. Kanonik Ders Kitapları

- **Kenneth Frampton**, *Studies in Tectonic Culture* (MIT Press).
- **Helmut Pottmann vd.**, *Architectural Geometry* (Bentley Institute Press).
- **Edward Allen & Joseph Iano**, *Fundamentals of Building Construction* (Wiley).
