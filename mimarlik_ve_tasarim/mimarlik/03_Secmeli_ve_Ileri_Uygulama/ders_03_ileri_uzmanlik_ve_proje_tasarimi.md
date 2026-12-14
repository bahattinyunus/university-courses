[← Kademe](./README.md) · [📚 Bölüm](../README.md) · [🌌 UAOS Ana Sayfa](../../../readme.md)

# 🌿 Hesaplamalı Morfogenez, Topolojik Optimizasyon ve Net-Sıfır Tasarım Projesi

### *Mimarlık · Kademe 03 Ders ve Uygulama Modülü*

> *“Geleceğin mimarisi doğayı yalnızca dış görünüş olarak taklit eden değil; doğanın minimum malzemeyle maksimum dayanım üreten büyüme algoritmalarını kullanan mimaridir.”* — **Neri Oxman (uyarlama)**

---

## 1. İleri Uzmanlaşma Odakları

| Uzmanlaşma Alanı | Problem Uzayı | Araç Seti | Beklenen Çıktı |
| :--- | :--- | :--- | :--- |
| **SIMP Topolojik Optimizasyon** | Karmaşık kabuk ve köprü düğümlerinde ağırlık minimizasyonu | `Karamba3D`, `CalculiX`, `TopOpt` | Ağırlığı %40 azaltılmış optimum strüktür |
| **İklim-Pozitif Pasif Mimari** | Sıfıra yakın mekanik soğutma/ısıtma ile termal konfor | `EnergyPlus`, `Ladybug/Honeybee`, `OpenFOAM` | Yıllık enerji ve gömülü karbon raporu |
| **Robotik & Eklemeli Üretim** | Ahşap CNC birleşim ve 3B beton baskı takım yolu üretimi | `HAL Robotics`, `Blender`, `G-Code` | 1:5 ölçekli kenetlenen prototip düğüm |
| **HBIM & Miras Restorasyonu** | LiDAR nokta bulutundan tarihi yapıların rölöve ve güçlendirme modeli | `CloudCompare`, `BlenderBIM`, `QGIS` | IFC4 uyumlu koruma ve güçlendirme dosyası |

---

## 2. Açık Kaynak Araç Yığını

- **BIM & 3B Modelleme:** `Blender (Bonsai / BlenderBIM)`, `FreeCAD`, `Rhino / Grasshopper`
- **Simülasyon & Analiz:** `EnergyPlus`, `OpenFOAM`, `Radiance`, `CalculiX (FEA)`, `Ladybug Tools`
- **Yaşam Döngüsü Karbonu (LCA):** `One Click LCA / EC3`, `OpenLCA`

---

## 3. Bitirme Projesi: Performans Odaklı Net-Sıfır Kamusal Pavyon / Karma Kullanım Yapısı

Öğrenci; belirli bir iklim bölgesinde (ör. Akdeniz veya Karasal iklim) hem taşıyıcı topolojisi hem enerji/gün ışığı performansı simülasyonlarla doğrulanmış bir yapı tasarlar:

```mermaid
flowchart TB
    BIO["İklim & Yerel Malzeme\n(CLT Ahşap / Geri Dönüşüm Çelik)"] --> FORM["Parametrik Strüktür &\nPasif Cephe"]
    FORM --> FEA["Sonlu Elemanlar (FEA)\nDeplasman & Gerilme Kontrolü"]
    FORM --> ENG["EnergyPlus + Radiance\nEUI & sDA Gün Işığı Analizi"]
    FEA & ENG --> LCA["Beşikten Kapıya Karbon (A1–A3)\n+ 1/20 Detay Paftaları"]
```

### Değerlendirme Rubriği
1. **Enerji Yoğunluğu (EUI):** Yerel referans binaya göre en az %50 net enerji azaltımı ve yerinde PV üretimiyle nZEB dengesi.
2. **Yapısal Dürüstlük:** Kesit, taşıyıcı aks ve detay çizimleri arasında tam tektonik tutarlılık.
3. **Gün Işığı Kalitesi:** Kullanım alanlarının en az %75'inde yıllık yararlı gün ışığı (*sDA*) sağlarken kamaşmayı (*ASE*) %10 altında tutma.
