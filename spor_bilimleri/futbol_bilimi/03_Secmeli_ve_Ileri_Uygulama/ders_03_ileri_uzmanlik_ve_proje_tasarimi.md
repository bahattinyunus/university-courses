[← Kademe](./README.md) · [📚 Bölüm](../README.md) · [🌌 UAOS Ana Sayfa](../../../readme.md)

# 🎯 Taktik Veri Bilimi, Oyuncu Scouting ve Performans Departmanı Projesi

### *Futbol Bilimi · Kademe 03 Ders ve Uygulama Modülü*

> *“Veri, scout'un gözünün yerini almaz; ona nereye bakması gerektiğini söyler.”* — **Modern Recruitment İlkesi**

---

## 1. İleri Uzmanlaşma Odakları

| Uzmanlaşma Alanı | Problem Uzayı | Araç Seti | Beklenen Çıktı |
| :--- | :--- | :--- | :--- |
| **Veri Tabanlı Scouting** | Lig kalitesi düzeltmeli oyuncu benzerlik ve değer analizi | `Python`, `pandas`, `scikit-learn`, `mplsoccer` | Transfer kısa listesi raporu |
| **Taktik Takip Analitiği** | Pres tetikleyicileri, blok kompaktlığı ve hat arası mesafeler | `kloppy`, `Metrica/SkillCorner` örnek veri | Taktik görselleştirme paneli |
| **Kuvvet & Kondisyon** | Hamstring ve ACL sakatlık önleme programları | `Force plate`, `NordBord`, `VALD` | Önleme protokolü ve izlem verisi |
| **Video Analiz** | Maç kodlama, klip montajı ve oyuncu geri bildirimi | `Hudl Sportscode`, `LongoMatch`, `Kinovea` | Rakip analiz sunumu |

---

## 2. Açık Kaynak Araç Yığını

- **Futbol Verisi:** `StatsBomb Open Data`, `kloppy`, `socceraction (VAEP)`, `mplsoccer`
- **Video & Biyomekanik:** `Kinovea`, `LongoMatch`, `OpenPose`
- **Analiz:** `Python (pandas, NumPy, scikit-learn)`, `R (tidyverse)`

---

## 3. Bitirme Projesi: Rakip Analiz ve Oyuncu Değerleme Raporu

Öğrenci; açık veri (StatsBomb Open Data) kullanarak bir takımın oyun modelini çözümler ve belirli bir pozisyon için veri destekli transfer önerisi sunar:

```mermaid
flowchart LR
    DATA["StatsBomb Açık Olay Verisi"] --> CLEAN["Veri Hazırlama\n(kloppy / pandas)"]
    CLEAN --> TAC["Taktik Profil\n(Pas Ağı, PPDA, xG Akışı)"]
    CLEAN --> SC["Oyuncu Metrikleri\n(per-90, Persentil Radar)"]
    TAC & SC --> REP["Teknik Direktöre Sunum\n(Video Klip + Grafik)"]
```

### Değerlendirme Rubriği
1. **Metodolojik Doğruluk:** Metrikler 90 dakikaya normalize edilmeli ve minimum süre eşiği (ör. 900 dk) uygulanmalıdır.
2. **Görselleştirme:** Şut haritası, pas ağı ve oyuncu radar grafikleri açık ve doğru ölçeklenmiş olmalıdır.
3. **Futbol Bağlamı:** Sayısal bulgular video kliplerle doğrulanmalı ve taktik dille anlatılmalıdır.
