[← Kademe](./README.md) · [📚 Bölüm](../README.md) · [🌌 UAOS Ana Sayfa](../../../readme.md)

# ✨ Hesaplamalı Fotoğrafçılık, 3D Gaussian Splatting ve Küratöryel Proje

### *Fotoğraf · Kademe 03 Ders ve Uygulama Modülü*

> *“Klasik fotoğraf tek bir anın düzlemdeki iziydi; hesaplamalı fotoğraf ise o anı ışığın dört boyutlu plenoptik alanından yeniden inşa eder.”* — **Marc Levoy**

---

## 1. İleri Uzmanlaşma Odakları

| Uzmanlaşma Alanı | Problem Uzayı | Araç Seti | Beklenen Çıktı |
| :--- | :--- | :--- | :--- |
| **Nöral Sahneler (NeRF & 3DGS)** | Çok açılı fotoğraflardan fotogerçekçi 3B ışınım alanı sentezi | `COLMAP`, `Nerfstudio`, `gsplat` | Etkileşimli 3B sahne gezintisi |
| **Belgesel & Fotokitap Tasarımı** | Uzun soluklu görsel hikâye, sekans kurgusu ve tipografi | `InDesign / Scribus`, `Darktable` | Baskıya hazır 48 sayfalık fotokitap maketi |
| **Bilimsel & Makro Görüntüleme** | Fotogrametri, UV/IR multispektral belgeleme, odak yığınlama | `Helicon / Enfuse`, `Metashape / Meshroom` | Kültürel miras yüksek çözünürlüklü arşivi |
| **Moda & Ticari Prodüksiyon** | Karmaşık stüdyo seti, tethered çekim ve renk tutarlılığı | `Capture One / Darktable`, `X-Rite ColorChecker` | Ticari kampanya prodüksiyon dosyası |

---

## 2. Açık Kaynak ve Profesyonel Araç Yığını

- **RAW İşleme & Renk Yönetimi:** `Darktable`, `RawTherapee`, `DisplayCAL` (ICC profilleme)
- **3B Fotogrametri & NeRF:** `COLMAP`, `Meshroom (AliceVision)`, `Nerfstudio`
- **Görüntü İşleme & Otomasyon:** `OpenCV`, `ImageMagick`, `ExifTool` (IPTC/XMP arşiv metaverisi)

---

## 3. Bitirme Projesi: Çoklu Görüntüden Işık Alanı / 3B Kültür Varlığı Rekonstrüksiyonu ve Sergi Kurgusu

Öğrenci, seçtiği bir mimari mekân veya heykelsi obje üzerinde hem klasik sanatsal belgelemeyi hem de 3B hesaplamalı yeniden inşayı birleştirir:

```mermaid
flowchart LR
    CAP["60+ Kalibre RAW Çekim\n(ColorChecker + Sabit Işık)"] --> SF["COLMAP SfM\nKamera Poz Kestirimi"]
    SF --> GS["3D Gaussian Splatting /\nFotogrametri Mesh"]
    CAP --> CUR["Seçilmiş 15 Fine Art\nKüratöryel Baskı Serisi"]
    GS & CUR --> EXH["Hibrit Fiziksel +\nSayısal Sergi Sunumu"]
```

### Değerlendirme Rubriği
1. **Renk & Ton Doğruluğu:** Baskı serisinde ColorChecker referansında ortalama $\Delta E < 2.0$ ve gölge/açık ton detayı.
2. **3B Rekonstrüksiyon Kalitesi:** `PSNR >= 28 dB` ve temiz kamera yörüngesi (sıfır yüzen gürültü artefaktı).
3. **Kavramsal Bütünlük:** Küratöryel sergi metni ile görsel sekans arasında güçlü kavramsal tutarlılık.
