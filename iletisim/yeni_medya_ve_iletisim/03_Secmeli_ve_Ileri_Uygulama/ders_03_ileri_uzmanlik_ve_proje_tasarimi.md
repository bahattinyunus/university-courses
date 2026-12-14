[← Kademe](./README.md) · [📚 Bölüm](../README.md) · [🌌 UAOS Ana Sayfa](../../../readme.md)

# 🔍 OSINT Haber Doğrulama, Ağ Analitiği ve Çoklu-Medya Üretim Projesi

### *Yeni Medya ve İletişim · Kademe 03 Ders ve Uygulama Modülü*

> *“Yapay zekâ çağında gazeteciliğin ve stratejik iletişimin asıl değeri, içerik üretme hızından değil, doğrulama zincirinin şeffaflığından doğar.”* — **Bellingcat Doğrulama İlkesi**

---

## 1. İleri Uzmanlaşma Odakları

| Odak Alanı | Problem Uzayı | Teknoloji Yığını | Beklenen Çıktı |
| :--- | :--- | :--- | :--- |
| **Açık Kaynak Araştırmacılığı (OSINT)** | Kriz bölgelerindeki görüntülerin yer/zaman ve kaynak doğrulaması | `QGIS`, `Sentinel Hub`, `InVID/WeVerify`, `SunCalc` | Adım adım kanıt zincirli doğrulama dosyası |
| **Koordineli İnorganik Davranış** | Bot çiftlikleri ve eşzamanlı hashtag manipülasyonu tespiti | `NetworkX`, `scikit-learn`, Zaman Serisi Korelasyonu | Koordineli ağ raporu ve görselleştirme |
| **İnteraktif Veri Hikâyeciliği** | Uzun biçimli scrollytelling haber ve kamuoyu aracı | `D3.js`, `Observable`, `Datawrapper`, `Flourish` | Yayınlanabilir etkileşimli özel dosya |
| **İçerik Üretiminde Üretken AI** | Haber odalarında halüsinasyon riski olmadan özetleme ve çeviri | `RAG`, `Whisper`, Editoryal Denetim Hattı | İnsan-onaylı AI haber iş akışı |

---

## 2. Açık Kaynak Araç Yığını

- **Doğrulama & OSINT:** `InVID / WeVerify`, `ExifTool`, `SunCalc`, `Bellingcat Online Investigation Toolkit`
- **Veri & Ağ:** `Python (pandas, NetworkX)`, `Gephi`, `Datasette`, `Tabula` (PDF tablo çıkarımı)
- **Görselleştirme & Yayıncılık:** `Datawrapper`, `Flourish`, `D3.js`, `OBS Studio`, `Audacity / Reaper`

---

## 3. Bitirme Projesi: Etkileşimli Veri Gazeteciliği ve Bilgi Doğrulama Portalı

Öğrenci; toplumsal öneme sahip bir kamu verisi (ör. hava kalitesi, ulaşım, eğitim bütçesi veya seçim/deprem verisi) üzerine hem tam doğrulanmış bir veri haberi hem de kamuya açık metodoloji deposu yayınlar:

```mermaid
flowchart LR
    DATA["Kamusal Ham Veri\n(TÜİK / Belediye / Uydu)"] --> CLEAN["Tekrarlanabilir Temizlik\n(Python / Jupyter)"]
    CLEAN --> VIZ["3+ Etkileşimli Grafik\n(Erişilebilir Renk & Kaynakça)"]
    CLEAN --> FACT["Metodoloji & Sınırlılıklar\nNotu (Açık Veri Deposu)"]
    VIZ & FACT --> PUB["Uzun Biçimli Multimedya\nÖzel Dosya Yayını"]
```

### Değerlendirme Rubriği
1. **Veri Dürüstlüğü:** Yanıltıcı eksen kırpması, korelasyon-nedensellik hatası ve seçici dönemleme bulunmamalıdır.
2. **Şeffaflık:** Ham veri ve temizleme betiği okurun/hakemin denetimine açık paylaşılmalıdır.
3. **Anlatı Kalitesi:** Sayısal bulgular somut insan hikâyesi ve erişilebilir görsel hiyerarşiyle bütünleşmelidir.
