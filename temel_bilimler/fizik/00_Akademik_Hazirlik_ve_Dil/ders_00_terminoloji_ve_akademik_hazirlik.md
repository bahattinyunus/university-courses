[← Kademe](./README.md) · [📚 Bölüm](../README.md) · [🌌 UAOS Ana Sayfa](../../../readme.md)

# ⚛️ Fizik Terminolojisi, SI Birim Sistemi ve Akademik Hazırlık

### *Fizik · Kademe 00 Ders ve Uygulama Modülü*

> *“Fizik, doğaya doğru soruları sormak ve onun yanıtlarını ölçülebilir büyüklükler diliyle eksiksiz kaydetmektir.”* — **Richard P. Feynman (uyarlama)**

---

## 1. Modülün Amacı ve Kapsamı

Bu hazırlık modülü, öğrencinin lisans fizik derslerine (Klasik Mekanik, Elektromanyetizma, Kuantum Mekaniği, İstatistiksel Fizik) geçmeden önce **uluslararası fizik terminolojisine**, **2019 sonrası güncellenmiş SI temel birim sistemine**, **boyut analizine** ve **deneysel belirsizlik (hata) yayılımına** tam hakimiyet kazanmasını sağlar. Fiziksel bir problemin yalnızca formül ezberiyle değil, ölçek, simetri ve boyut tutarlılığıyla çözümlenmesi hedeflenir.

---

## 2. Çekirdek Fizik Terminolojisi (TR / EN Sözlük)

Uluslararası fizik literatüründe (Feynman, Griffiths, Landau–Lifshitz, Sakurai) ve Türkçe müfredatta en sık kullanılan temel kavramların karşılıkları:

| Türkçe Terim | İngilizce Karşılık | Sembol / SI Birimi | Fiziksel Anlam |
| :--- | :--- | :--- | :--- |
| **Eylemsiz Gözlem Çerçevesi** | Inertial Reference Frame | $S, S'$ | Net kuvvetin sıfır olduğu cismin sabit hızla hareket ettiği sistem |
| **Eylem (Aksiyon)** | Action | $S = \int L \, dt \; [\text{J}\cdot\text{s}]$ | Lagranjiyenin zaman integrali; en az eylem ilkesinin öznesi |
| **Açısal Momentum** | Angular Momentum | $\mathbf{L} = \mathbf{r} \times \mathbf{p} \; [\text{kg}\cdot\text{m}^2/\text{s}]$ | Dönme hareketinin korunumlu vektörel büyüklüğü |
| **Akı** | Flux | $\Phi_E = \int \mathbf{E}\cdot d\mathbf{A}$ | Bir vektör alanının yüzeyden geçen toplam şiddeti |
| **Ayrışma / Iraksama** | Divergence | $\nabla \cdot \mathbf{F}$ | Vektör alanının bir noktadaki kaynak veya kuyu yoğunluğu |
| **Rotasyonel (Körl)** | Curl | $\nabla \times \mathbf{F}$ | Vektör alanının yerel dönme (sirkülasyon) ölçüsü |
| **Özdeğer / Özdurum** | Eigenvalue / Eigenstate | $\hat{H}|\psi\rangle = E|\psi\rangle$ | Operatör uygulandığında yönü değişmeyen kuantum durumu ve ölçüm değeri |
| **Dalga Fonksiyonu** | Wavefunction | $\psi(\mathbf{r}, t)$ | Kuantum sisteminin olasılık genliğini kodlayan karmaşık alan |
| **Bölüşüm Fonksiyonu** | Partition Function | $Z = \sum_i e^{-\beta E_i}$ | İstatistiksel mekanikte tüm termodinamik nicelikleri üreten fonksiyon |
| **Entropi** | Entropy | $S = k_B \ln \Omega \; [\text{J/K}]$ | Sistemin erişilebilir mikro-durum sayısının logaritmik ölçüsü |
| **Ayar Değişmezliği** | Gauge Invariance | $A_\mu \to A_\mu + \partial_\mu \chi$ | Fiziksel gözlenebilirleri değiştirmeyen yerel faz/potansiyel dönüşümü |
| **Çapraz Kesit** | Cross Section | $\sigma \; [\text{m}^2 \text{ veya barn}]$ | Parçacık saçılma ve çarpışma olasılığının etkin alan ölçüsü |
| **Ölçüm Belirsizliği** | Measurement Uncertainty | $x \pm \Delta x$ | Deneysel sonucun istatistiksel ve sistematik hata aralığı |
| **Boyut Analizi** | Dimensional Analysis | $[F] = M L T^{-2}$ | Denklemlerin fiziksel tutarlılığını ve ölçekleme yasalarını test etme |

---

## 3. SI Birim Sistemi (2019 Tanımı), Vektör Notasyonu ve Hata Yayılımı

2019 BIPM revizyonuyla birlikte 7 SI temel birimi ($\text{s, m, kg, A, K, mol, cd}$) doğanın 7 kesin sabitine ($\Delta\nu_{\text{Cs}}, c, h, e, k_B, N_A, K_{\text{cd}}$) bağlanmıştır:
- **Işık hızı:** $c = 299\,792\,458\;\text{m/s}$ (kesin)
- **Planck sabiti:** $h = 6.626\,070\,15 \times 10^{-34}\;\text{J}\cdot\text{s}$ (kesin)
- **Temel yük:** $e = 1.602\,176\,634 \times 10^{-19}\;\text{C}$ (kesin)

### Bağımsız Değişkenlerde Standart Hata Yayılımı
Bir fiziksel büyüklük $f(x_1, x_2, \dots, x_n)$ birbirinden bağımsız $\sigma_{x_i}$ belirsizliklerine sahip ölçümlerden hesaplanıyorsa, bileşik standart belirsizlik:

$$\sigma_f = \sqrt{\sum_{i=1}^{n} \left(\frac{\partial f}{\partial x_i}\right)^2 \sigma_{x_i}^2}$$

- **Notasyon Konvansiyonu:** Vektörler koyu ($\mathbf{E}, \mathbf{B}$) veya ok ile ($\vec{r}$), birim vektörler şapka ile ($\hat{\mathbf{n}}$), kuantum operatörleri şapka ile ($\hat{p} = -i\hbar\nabla$) ve zaman türevleri Newton noktası ile ($\dot{q} = dq/dt$) gösterilir.

---

## 4. Fizik Literatürü Okuma ve Problem Çözme Stratejisi

1. **Sınır Durumları (Limiting Cases) Kontrolü:** Bulduğunuz her analitik formülü uç değerlerde ($v \ll c$, $\hbar \to 0$, $r \to \infty$, $T \to 0$) test edin; klasik veya bilinen bir sonuca indirgenmiyorsa denklemde hata vardır.
2. **Boyut ve Simetri Denetimi:** Cebirsel türetmenin her ara adımında her iki tarafın fiziksel boyutunun ($[M^a L^b T^c]$) ve parite/dönme simetrisinin korunduğunu doğrulayın.
3. **Fermi Kestirimi:** Kesin hesaba başlamadan önce sonucun büyüklük mertebesini ($10^n$) zihinsel olarak tahmin edin.

---

## 5. Kademe 01'e Geçiş Önkoşul Kontrol Listesi

- [ ] Tek ve çok değişkenli kalkülüs (kısmi türev, çizgi ve yüzey integralleri) işlemlerini fizik problemlerine uygulayabiliyorum.
- [ ] Vektör cebiri (nokta çarpım, çapraz çarpım, üçlü çarpım) ve kartezyen–silindirik–küresel koordinat dönüşümlerini yapabiliyorum.
- [ ] 1. ve 2. mertebe sabit katsayılı adi diferansiyel denklemleri (basit harmonik salınıcı, sönümlü salınım) çözebiliyorum.
- [ ] Deney verilerinde en küçük kareler doğrusal regresyonu ve hata yayılımı hesabını yapabiliyorum.
- [ ] İngilizce bir fizik ders kitabı bölümünü (ör. Feynman Lectures) kavramsal olarak özetleyebiliyorum.

---

## 6. Önerilen Hazırlık Kaynakları

- **Richard P. Feynman**, *The Feynman Lectures on Physics, Vol. I* (Caltech — Açık erişimli) — Fiziksel sezgi ve temel ilkeler için benzersiz başlangıç.
- **John R. Taylor**, *An Introduction to Error Analysis* (University Science Books) — Ölçüm belirsizliği ve deneysel veri analizi klasiği.
- **Mary L. Boas**, *Mathematical Methods in the Physical Sciences* (Wiley) — Fizikçiler için pratik matematiksel araç seti.
