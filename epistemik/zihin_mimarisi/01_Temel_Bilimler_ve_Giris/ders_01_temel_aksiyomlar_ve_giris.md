[← Kademe](./README.md) · [📚 Bölüm](../README.md) · [🌌 UAOS Ana Sayfa](../../../readme.md)

# 📐 Zihin Mimarisi Temel Aksiyomları: Bilişsel Yük, Çift Sistem ve Bayesci İnanç Güncellemesi

### *Zihin Mimarisi · Kademe 01 Ders ve Uygulama Modülü*

> *“Hiçbir şey, üzerinde düşündüğünüz sırada düşündüğünüz kadar önemli değildir.”* — **Daniel Kahneman**

---

## 🎯 Modül Amacı

Bu modül, zihinsel işletim sistemini keyfi verimlilik ipuçlarından ayırıp **ilk ilkeler (first principles)** düzeyinde bilişsel bilim ve olasılık kuramına oturtur. Çalışma belleğinin biyolojik sınırları, Çift Süreç Kuramı (Dual-Process Theory), Bilişsel Yük Teorisi (Sweller), bellek sönümleme dinamikleri ve Bayesci inanç güncellemesi matematiksel biçimsellikleriyle incelenir.

---

## 🏛️ Birinci İlkeler ve Biçimsel Aksiyomlar

### Aksiyom 1 — Bilişsel Yük Korunumu (Sweller)
Çalışma belleğinin sınırlı işlem kapasitesi $C_{\text{WM}}$ altında toplam bilişsel yük, üç bileşenin toplamı olarak modellenir:

$$L_{\text{toplam}} = L_{\text{içsel}} + L_{\text{dışsal}} + L_{\text{üretken}} \le C_{\text{WM}}$$

- **$L_{\text{içsel}}$ (Intrinsic Load):** Konunun doğal eleman etkileşim karmaşıklığı.
- **$L_{\text{dışsal}}$ (Extraneous Load):** Kötü arayüz, dağınık not yapısı ve dikkat bölünmesinden doğan israf yük.
- **$L_{\text{üretken}}$ (Germane Load):** Uzun süreli bellekte kalıcı şema inşasına ayrılan üretken kapasite.

**Mühendislik Çıkarımı:** $L_{\text{dışsal}} \to 0$ hedefine ulaşılmadan $L_{\text{üretken}}$ maksimize edilemez. Bilişsel boşaltma (offloading), $L_{\text{dışsal}}$ bileşenini dışsal ortama devreder.

### Aksiyom 2 — Çift Süreç Kuramı (Dual-Process Theory)
İnsan yargısı iki etkileşimli bilişsel mod arasında dağılır:
- **Sistem 1 (Hızlı, Otomatik, Sezgisel):** Düşük metabolik maliyetli örüntü tanıma; bilişsel kısayollara (heuristics) ve önyargılara açıktır.
- **Sistem 2 (Yavaş, Çabalı, Analitik):** Çalışma belleği yoğun, yüksek enerjili doğrulama ve soyut modelleme mekanizması.

Zihin mimarisi, rutin kararları güvenilir kontrol listeleriyle Sistem 1'e devrederken, yüksek kaldıraçlı stratejik kararlarda Sistem 2'yi bilinçli biçimde devreye sokacak tetikleyiciler (decision triggers) tasarlar.

### Aksiyom 3 — Bayesci İnanç Güncellemesi (Epistemik Kalibrasyon)
Rasyonel bir zihin, bir $H$ hipotezine dair önsel inancını $P(H)$, yeni bir $E$ kanıtı gözlemlendiğinde Bayes Teoremi uyarınca günceller:

$$P(H \mid E) = \frac{P(E \mid H)\, P(H)}{P(E)} = \frac{P(E \mid H)\, P(H)}{P(E \mid H)\,P(H) + P(E \mid \neg H)\,P(\neg H)}$$

Log-olasılık (log-odds) biçiminde bu güncelleme doğrusal bir toplama dönüşür:

$$\log \frac{P(H \mid E)}{P(\neg H \mid E)} = \log \frac{P(H)}{P(\neg H)} + \log \frac{P(E \mid H)}{P(E \mid \neg H)}$$

### Aksiyom 4 — Bellek Geri Çağırılabilirliği (Ebbinghaus / FSRS Yaklaşımı)
Bir bilginin $t$ gün sonra hatırlanma olasılığı $R(t)$, bellek kararlılığı $S$ (stability) parametresine bağlı olarak sönümlenir:

$$R(t, S) = \left(1 + \frac{19}{81} \cdot \frac{t}{S}\right)^{-0.5}$$

Her başarılı aktif geri çağırma $S$ değerini katlayarak unutma eğrisini düzleştirir.

---

## 🧭 Bilişsel Bilgi Akış Mimarisi

```mermaid
flowchart LR
    A["Dışsal Girdi Akışı"] --> B["Dikkat Filtresi (S1)"]
    B --> C["Çalışma Belleği (4 ± 1 Chunk)"]
    C -->|"Bilişsel Boşaltma"| D["Dışsal Hafıza / PKM"]
    C -->|"Şema İnşası (Germane)"| E["Uzun Süreli Bellek"]
    E -->|"Aktif Geri Çağırma (FSRS)"| C
    D -->|"Bağlam ve Sentez"| F["Analitik Doğrulama (S2)"]
    F -->|"Bayesci Güncelleme"| E
```

---

## 🧮 Çözümlü Uygulama Örneği: Bayesci Hipotez Kalibrasyonu

**Problem:** Yeni bir öğrenme yönteminin ($H$) sınav performansını anlamlı biçimde artırdığına dair önsel inancınız $P(H) = 0.25$ olsun. Kontrollü bir denemede yüksek başarı ($E$) gözlemleniyor. Yöntem gerçekten etkiliyse bu sonucu görme olasılığı $P(E \mid H) = 0.80$, etkili değilse (şans/plasebo) $P(E \mid \neg H) = 0.20$ olarak biliniyor. Sonsal inanç $P(H \mid E)$ nedir?

**Çözüm:**
1. Kanıtın toplam olasılığı:
   $$P(E) = (0.80)(0.25) + (0.20)(0.75) = 0.20 + 0.15 = 0.35$$
2. Sonsal olasılık:
   $$P(H \mid E) = \frac{0.80 \times 0.25}{0.35} = \frac{0.20}{0.35} \approx 0.571$$
3. **Yorum:** Tek bir olumlu deney inancı $\%25$'ten $\%57.1$'e yükseltmiştir; ancak kesinlik ($>\%90$) için bağımsız bir ikinci deney daha gereklidir. Sistem 1 "yöntem kesin çalışıyor" yanılgısına düşerken, Bayesci çerçeve ölçülü kalibrasyon sağlar.

---

## 📚 Temel Kaynaklar

1. **John Sweller, Paul Ayres & Slava Kalyuga** — *Cognitive Load Theory* (Springer, 2011).
2. **Daniel Kahneman** — *Thinking, Fast and Slow* (Farrar, Straus and Giroux, 2011).
3. **Nelson Cowan** — *The Magical Mystery Four: How Is Working Memory Capacity Limited, and Why?* (Current Directions in Psychological Science, 2010).
4. **E. T. Jaynes** — *Probability Theory: The Logic of Science* (Cambridge University Press, 2003).
