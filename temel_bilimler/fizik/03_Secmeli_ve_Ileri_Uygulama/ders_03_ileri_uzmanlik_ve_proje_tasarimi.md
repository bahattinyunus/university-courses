[← Kademe](./README.md) · [📚 Bölüm](../README.md) · [🌌 UAOS Ana Sayfa](../../../readme.md)

# 🌌 İleri Fizik Uzmanlıkları ve Araştırma Projesi Tasarımı

### *Fizik · Kademe 03 Ders ve Uygulama Modülü*

> *“Daha fazla, farklıdır (More is different): Temel yasaları bilmek, karmaşık çok-cisim sistemlerinin emergent fazlarını doğrudan öngörmeye yetmez.”* — **Philip W. Anderson (1972)**

---

## 1. İleri Uzmanlık İzlekleri (Specialization Tracks)

Kademe 03, çekirdek fizik eğitimini tamamlayan öğrenciyi güncel kuramsal, deneysel ve hesaplamalı araştırma cephelerine taşır:

| Uzmanlık İzleği | Kuramsal Çekirdek | Önkoşul Dersler | Öne Çıkan Araştırma Cepheleri |
| :--- | :--- | :--- | :--- |
| **Kuantum Alan Kuramı (QFT) ve Parçacık Fiziği** | İkinci kuantizasyon, Feynman diyagramları, renormalizasyon, ayar alanları | Kuantum Mekaniği, Özel Görelilik, Elektrodinamik | Standart Model ötesi fizik, LHC veri analizi, kafes QCD |
| **Yoğun Madde Fiziği (Condensed Matter)** | Bloch teoremi, bant kuramı, BCS süperiletkenlik, topolojik izolatörler | Kuantum Mekaniği, İstatistiksel Mekanik | Kuantum bilgisayar kübitleri, 2B grafen/moiré malzemeler, spintronik |
| **Genel Görelilik ve Kozmoloji (GR)** | Riemann eğriliği, Einstein alan denklemleri, FLRW metriği, kara delikler | Diferansiyel Geometri, Klasik Alanlar | Kütleçekim dalgaları (LIGO/Virgo), karanlık enerji, erken evren |
| **Kuantum Enformasyon ve Optik** | Yoğunluk matrisi, dolanıklık ölçütleri, açık kuantum sistemleri (Lindblad) | Kuantum Mekaniği, Lineer Cebir | Kuantum hata düzeltme (QEC), kuantum kriptografi, soğuk atomlar |

---

## 2. Örnek İleri Denklemler: Einstein Alan Denklemleri ve Dirac Lagranjiyeni

Kütleçekimin uzay-zaman geometrisi olarak ifadesi (Einstein Alan Denklemleri):

$$R_{\mu\nu} - \frac{1}{2} R g_{\mu\nu} + \Lambda g_{\mu\nu} = \frac{8\pi G}{c^4} T_{\mu\nu}$$

Rölativistik spin-1/2 fermiyonların kuantum elektrodinamik (QED) Lagranjiyen yoğunluğu ($D_\mu = \partial_\mu + ieA_\mu$):

$$\mathcal{L}_{\text{QED}} = \bar{\psi}\left(i\gamma^\mu D_\mu - m\right)\psi - \frac{1}{4} F_{\mu\nu} F^{\mu\nu}$$

---

## 3. İleri Uzmanlık / Hesaplamalı Fizik Proje Mimarisi

Öğrenciler Kademe 03 sonunda aşağıdaki **üç profilden birini** seçerek uçtan uca doğrulanmış bir bitirme projesi geliştirir:

1. **Hesaplamalı Çok-Cisim Projesi:** 2B Ising modelinde Metropolis / Wolff Monte Carlo simülasyonu ile kritik sıcaklık ($T_c \approx 2.269\,J/k_B$) ve kritik üslerin ($\beta, \gamma, \nu$) sonlu boyut ölçeklemesi (*finite-size scaling*) ile belirlenmesi.
2. **Kuramsal Türetim ve Sembolik Doğrulama:** Schwarzschild veya Kerr metriği için Christoffel sembollerinin ve jeodezik yörüngelerin (ör. Merkür'ün günberi kayması) analitik türetimi + Python/SymPy (`EinsteinPy`) doğrulaması.
3. **Deneysel Veri Analizi Projesi:** CERN Open Data (CMS/ATLAS) veya LIGO açık kütleçekim dalgası zaman serileri üzerinden sinyal-gürültü filtreleme (*matched filtering*) ve $Z \to \mu^+\mu^-$ değişmez kütle tepesinin yeniden inşası.

### Proje Değerlendirme Rubriği (100 Puan)

| Değerlendirme Ölçütü | Ağırlık | Mükemmel Düzey (90–100%) |
| :--- | :---: | :--- |
| **Fiziksel Model ve Kuramsal Doğruluk** | %35 | Boyut analizi, sınır durumları ve korunum yasaları eksiksiz doğrulanmış |
| **Sayısal / Deneysel Hata ve Belirsizlik Analizi** | %25 | İstatistiksel hata çubukları, yakınsama testi ve sistematik belirsizlik bütçesi eksiksiz |
| **Tekrarlanabilir Kod ve Veri Boru Hattı** | %20 | Temiz, belgelenmiş, sabit tohumlu (*seed*) ve birim testli açık repo |
| **REVTeX / $\LaTeX$ Raporu ve Savunma** | %20 | *Physical Review* (`REVTeX 4.2`) formatında makale + net görselleştirme ve sözlü savunma |

---

## 4. İleri Okuma Kaynakları

- **Michael E. Peskin & Daniel V. Schroeder**, *An Introduction to Quantum Field Theory* (CRC Press) — QFT ve Feynman diyagramlarının standart kaynağı.
- **Sean M. Carroll**, *Spacetime and Geometry: An Introduction to General Relativity* (Cambridge University Press) — Modern genel görelilik ders kitabı.
- **Steven H. Simon**, *The Oxford Solid State Basics* & **Altland & Simons**, *Condensed Matter Field Theory*.
- **Michael A. Nielsen & Isaac L. Chuang**, *Quantum Computation and Quantum Information* (Cambridge University Press).
