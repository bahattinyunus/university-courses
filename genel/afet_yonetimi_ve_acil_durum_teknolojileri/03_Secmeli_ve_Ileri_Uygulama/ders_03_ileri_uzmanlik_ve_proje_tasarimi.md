[← Kademe](./README.md) · [📚 Bölüm](../README.md) · [🌌 UAOS Ana Sayfa](../../../readme.md)

# 🚁 İnsansız Sistemler, Sayısal İkizler ve Kriz Karar Destek Tasarımı

### *Afet Yönetimi ve Acil Durum Teknolojileri · Kademe 03 Ders ve Uygulama Modülü*

> *“Kentsel bir afetin karmaşıklığı ancak gerçek zamanlı sensör verisiyle beslenen yaşayan bir kentsel sayısal ikiz üzerinden yönetilebilir.”* — **Akıllı Dirençli Kentler İlkesi**

---

## 1. İleri Uzmanlaşma Odakları

| Odak Alanı | Çekirdek Problem Uzayı | Teknoloji Yığını | Beklenen Çıktı |
| :--- | :--- | :--- | :--- |
| **Otonom İHA Filo Tarama** | Afet sonrası yol blokajı ve bina çökmesi haritalama | `ROS 2`, `PX4`, `OpenDroneMap`, `YOLO` | Otonom ortofoto ve enkaz tespit hattı |
| **Kentsel Sayısal İkiz (Digital Twin)** | Kritik altyapı bağımlılıkları ve tahliye simülasyonu | `CesiumJS`, `QGIS`, `PostGIS`, `SUMO` | 3B kriz simülasyon ve tahliye haritası |
| **Stokastik Rotalama & CVaR** | Belirsiz yol ağı altında kuyruk riski minimize edilmiş yardım dağıtımı | `Python`, `OR-Tools`, `PuLP / Pyomo` | Çok senaryolu lojistik optimizasyon motoru |
| **Altyapısız Mesh Haberleşme** | Baz istasyonu yokluğunda düşük enerjili acil mesajlaşma | `LoRaWAN`, `Meshtastic`, `DTN`, `CAP` | Sahada çalışır acil durum röle ağı |

---

## 2. Açık Kaynak Araç Yığını

- **CBS & Haritalama:** `QGIS`, `PostGIS`, `OpenStreetMap (HOT Tasking Manager)`, `OpenDroneMap`
- **Optimizasyon & Simülasyon:** `Google OR-Tools`, `Pyomo`, `NetworkX`, `Mesa` (Ajan-tabanlı tahliye)
- **Acil Veri Standartları:** `CAP v1.2`, `GeoJSON`, `EDXL`

---

## 3. Bitirme Projesi: Yapay Zekâ ve CBS Destekli Altın 72 Saat Karar Destek Sistemi

Öğrenci, sentetik veya tarihsel bir deprem senaryosu için bina hasar önceliklendirme ve ambulans/USAR rota planlama sistemi kurar:

```mermaid
flowchart TB
    IMG["Uydu / İHA Görüntüsü\n(xBD Formatı)"] --> CV["Hasar Sınıflandırıcı\n(Sınıf 0–3)"]
    OSM["Yol Ağı Grafiği\n(OSM + Kapanma Olasılığı)"] --> GRAPH["Ağırlıklı Ulaşım Grafiği"]
    CV --> GRAPH
    GRAPH --> VRP["Çoklu Depo USAR\nRotalama Motoru"]
    VRP --> MAP["Etkileşimli Kriz Panosu\n(ETA & Öncelik Matrisi)"]
```

### Değerlendirme Rubriği
1. **Ağ Dayanıklılığı:** Yolların %30'u rastgele kapatıldığında dahi alternatif erişim rotalarını $\le 5\text{ s}$ içinde yeniden hesaplama.
2. **Adalet Kısıtı (Equity):** En uzak/dezavantajlı mahallelerin ortalama erişim süresi varyansını kontrol altına alma.
3. **Standart Çıktı:** Müdahale planının `GeoJSON` ve `CAP` mesaj formatında dışa aktarılabilir olması.
