[← Kademe](./README.md) · [📚 Bölüm](../README.md) · [🌌 UAOS Ana Sayfa](../../../readme.md)

# 🔭 Geometrik Optik, Radyometri ve Görüntüleme Fiziği Aksiyomları

### *Fotoğraf · Kademe 01 Ders ve Uygulama Modülü*

> *“Işık olmadan madde dilsizdir; optik yasalar ise ışığın sensör ve zihinle konuşma biçimidir.”* — **İbn-i Heysem (uyarlama)**

---

## 🎯 Modülün Amacı

Kademe 01; mercek oluşumunun geometrik optik denklemlerini, alan derinliği ve kırınım (*diffraction*) sınırlarını, foton gürültüsü istatistiğini ve insan görme sisteminin renk algısı modellerini kurar.

---

## ⚖️ Fotoğraf Biliminin Temel Aksiyomları

### 1. İnce Mercek, Alan Derinliği ve Hiperfokal Mesafe
Odak uzaklığı $f$ olan bir mercekte cisim mesafesi $s_o$ ile görüntü mesafesi $s_i$ ilişkisi ve kabul edilebilir karışıklık dairesi (*Circle of Confusion*, $c$) için hiperfokal mesafe $H$:

$$\frac{1}{f} = \frac{1}{s_o} + \frac{1}{s_i}, \qquad H = \frac{f^2}{N c} + f$$

Kamerayı tam $H$ mesafesine netlediğinizde, $H/2$ ile sonsuz ($\infty$) arasındaki tüm sahne kabul edilebilir netlikte kalır.

### 2. Kırınım Sınırı (Airy Disk) ve Sensör Örneklemesi
Diyafram kısıldıkça (büyük $N$) ışık dalgaları kenarlardan bükülür; oluşan Airy diski çapı:

$$d_{\text{Airy}} = 2.44 \, \lambda \, N$$

Tam kare bir sensörde ($c \approx 0.03\text{ mm}$) veya yüksek megapikselli gövdelerde $f/16$ ötesi genellikle kırınım nedeniyle keskinlik kaybına yol açar.

### 3. Sayısal Işık Yakalama ve Renk Dönüşüm Zinciri

```mermaid
flowchart LR
    L["Sahne Işınımı\nL(x, y, λ)"] --> LENS["Mercek Optiği\n(MTF & Aberasyonlar)"]
    LENS --> CFA["Bayer Renk Filtresi\n(RGGB Mozaik)"]
    CFA --> ADC["Fotodiyot & ADC\n(Foton Shot + Okuma Gürültüsü)"]
    ADC --> ISP["Demosaicing & Beyaz Dengesi\n(Lineer RAW -> CIE XYZ)"]
    ISP --> OUT["Ton Eğrisi & Gamut\n(sRGB / Adobe RGB / Baskı)"]
```

---

## 🔬 Çözümlü Optik Uygulama: Hiperfokal Mesafe ve Kırınım Dengesi

**Problem:** Tam kare (*Full-Frame*, $c = 0.030\text{ mm}$) bir gövdede $f = 35\text{ mm}$ geniş açı lens ile manzara çekimi yapılacaktır.
1. **$f/8$ diyaframda hiperfokal mesafeyi hesaplayınız:**
   $$H = \frac{35^2}{8 \times 0.030} + 35 = \frac{1225}{0.24} + 35 \approx 5104 + 35 = 5139\text{ mm} \approx 5.14\text{ m}$$
2. **Net Alan Başlangıcı:** $H / 2 \approx 2.57\text{ metreden}$ sonsuza kadar her nokta net çıkar.
3. **Kırınım Kontrolü ($\lambda = 550\text{ nm}$ yeşil ışık):**
   $$d_{\text{Airy}} = 2.44 \times 0.55\,\mu\text{m} \times 8 \approx 10.7\,\mu\text{m}$$
   $4.3\,\mu\text{m}$ piksel aralığına sahip modern bir sensörde $f/8$ henüz kırınım eşiği sınırındayken $f/22$ değerinde $d_{\text{Airy}} \approx 29.5\,\mu\text{m}$ olur ve görüntü belirgin biçimde yumuşar.

---

## 📚 Temel Kaynaklar

- **Sidney F. Ray**, *Applied Photographic Optics* (Focal Press).
- **Rafael C. Gonzalez & Richard E. Woods**, *Digital Image Processing* (Pearson).
- **Roland Barthes**, *Camera Lucida (Karanlık Oda)* — *Studium* ve *Punctum* kavramları.
