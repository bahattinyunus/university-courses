[← Kademe](./README.md) · [📚 Bölüm](../README.md) · [🌌 UAOS Ana Sayfa](../../../readme.md)

# 📷 Fotoğraf Terminolojisi, Optik Dili ve Görsel Okuryazarlık Hazırlığı

### *Fotoğraf · Kademe 00 Ders ve Uygulama Modülü*

> *“Fotoğraf yalnızca bir kamerayla değil; bakmayı bilen bir göz, ışığı hesaplayan bir zihin ve zamanı seçen bir bilinçle çekilir.”* — **Henri Cartier-Bresson (uyarlama)**

---

## 1. Modülün Amacı ve Kapsamı

Bu hazırlık modülü; klasik analog karanlık odadan modern sayısal sensörlere ve **hesaplamalı fotoğrafçılığa** uzanan temel optik, fotometrik ve estetik terminolojiyi kazandırır. Amaç, öğrenciyi otomatik çekim alışkanlığından çıkarıp **ışığı ve geometriyi bilinçli biçimde yöneten görsel müellifliğe** hazırlamaktır.

---

## 2. Çekirdek Fotoğraf ve Optik Terminolojisi (TR / EN Sözlük)

| Türkçe Terim | İngilizce Karşılık | Sembol / Birim | Kavramsal Açıklama |
| :--- | :--- | :--- | :--- |
| **Pozlama Değeri** | Exposure Value | `EV` | Diyafram ve enstantane kombinasyonlarının ürettiği eşdeğer ışık miktarı |
| **Diyafram Açıklığı** | Aperture / f-stop | $N = f / D$ | Mercekten geçen ışık demetinin çapı ve alan derinliği denetleyicisi |
| **Enstantane (Örtücü Hızı)** | Shutter Speed | `1/1000 s – 30 s` | Sensör veya filmin ışığa maruz kalma süresi; hareket dondurma/akış |
| **Alan Derinliği** | Depth of Field | `DoF` | Netleme düzleminin önünde ve arkasında kabul edilebilir netlikte kalan bölge |
| **Odak Uzaklığı** | Focal Length | $f$ ($\text{mm}$) | Merceğin optik merkezinden sensör düzlemine mesafe; görüş açısı belirleyicisi |
| **Dinamik Aralık** | Dynamic Range | `DR (Stop)` | Bir sahnede aynı anda ayrıntı korunabilen en parlak ve en koyu ton oranı |
| **Sinyal-Gürültü Oranı** | Signal-to-Noise Ratio | `SNR` ($\text{dB}$) | Gerçek foton sinyalinin sensör ve okuma gürültüsüne oranı |
| **Bölge Sistemi** | Zone System | `Zone 0 – X` | Ansel Adams'ın parlaklık tonlarını 11 basamağa ayıran pozlama/baskı yöntemi |
| **Ham Veri Dosyası** | RAW Image Format | `DNG / CR3 / NEF` | Sensörden gelen doğrusal, sıkıştırılmamış ham fotodiyot verisi |
| **Renk Sıcaklığı** | Color Temperature | `Kelvin (K)` | Işık kaynağının tayfsal dağılımı (örn. mum 2000K, gün ışığı 5500K) |
| **Modülasyon Aktarım Fonk.** | Modulation Transfer Function | `MTF` | Merceğin farklı uzamsal frekanslarda kontrastı ve keskinliği aktarma başarısı |
| **Nöral Işınım Alanı** | Neural Radiance Field | `NeRF` | Çok açılı 2B fotoğraflardan sürekli 3B sahne ışınım alanı üreten yöntem |

---

## 3. Pozlama Üçgeni, Durak (Stop) Matematiği ve Renk Uzayları

Fotoğrafçılıkta her $+1\text{ EV}$ (1 durak) artışı sensöre ulaşan ışık enerjisini **2 katına** çıkarır:

$$\text{EV} = \log_2\left(\frac{N^2}{t}\right)$$

- **Tam Durak Diyafram Serisi:** $f/1.4 \to f/2 \to f/2.8 \to f/4 \to f/5.6 \to f/8 \to f/11 \to f/16$ (her adımda $N$ değeri $\sqrt{2}$ kat artar, ışık yarıya düşer).
- **Renk Uzayları:** Web için `sRGB`, baskı ve geniş gamut iş akışı için `Adobe RGB` ve `ProPhoto RGB` kullanılır.

---

## 4. Görsel Eleştiri ve Aktif Portfolyo Okuma Protokolü

1. **Işık Yönü ve Kalitesi:** Işığın kaynağını (ana, dolgu, ters ışık), sertliğini (gölge kenar geçişi) ve renk sıcaklığını çözümleyin.
2. **Kompozisyon ve Zamanlama:** Çerçeve içi denge, ön-arka plan ayrımı, bakış çizgileri ve "karar anı" (*decisive moment*) ilişkisini inceleyin.
3. **Ton Histogramı:** Fotoğrafın gölge-orta ton-açık ton dağılımını (*highlight clipping* olmadan) teknik olarak okuyun.

---

## 5. Kademe 01'e Geçiş Önkoşul Kontrol Listesi

- [ ] Manuel (`M`) modda diyafram, enstantane ve ISO arasındaki eşdeğer pozlama değişimlerini hatasız kurabiliyorum.
- [ ] Histogram grafiğini okuyarak aşırı pozlama (*clipped highlights*) ve gölge ezilmesini önleyebiliyorum.
- [ ] Odak uzaklığının perspektif sıkışması üzerindeki değil, kamera-konu mesafesiyle perspektif ilişkisini doğru açıklayabiliyorum.
- [ ] RAW ve JPEG iş akışları arasındaki bit derinliği (12/14-bit vs 8-bit) farkını biliyorum.
- [ ] Temel fotoğraf tarihi akımlarını (Piktoriyalizm, Straight Photography, Magnum belgeselciliği) tanıyorum.

---

## 6. Önerilen Hazırlık Kaynakları

- **Ansel Adams**, *The Camera*, *The Negative*, *The Print* (Little, Brown and Company) — Fotoğraf tekniğinin üçlü başyapıtı.
- **Susan Sontag**, *Fotoğraf Üzerine (On Photography)* — Fotoğrafın felsefi ve kültürel eleştirisi.
- **Michael Freeman**, *The Photographer's Eye* — Kompozisyon ve görsel tasarım grameri.
