[← Kademe](./README.md) · [📚 Bölüm](../README.md) · [🌌 UAOS Ana Sayfa](../../../readme.md)

# 🎓 Lisansüstü Literatür, Seminal Makaleler ve Kuantum Araştırma Metodolojisi

### *Kuantum Mühendisliği · Kademe 05 Ders ve Uygulama Modülü*

> *“Hata toleranslı bir kuantum bilgisayara giden yol, fiziğin temel sınırları ile kodlama kuramının derin zarafetinin kesiştiği yerden geçer.”* — **Alexei Kitaev**

---

## 🎯 Modül Amacı

Bu lisansüstü modül, kuantum hesaplama ve donanım mühendisliğinin yönünü belirleyen kurucu makaleleri tarihsel ve matematiksel derinliğiyle incelemeyi, açık kuantum sistemleri ve qLDPC/topolojik kodlar gibi güncel araştırma cephelerinde özgün bilimsel yöntem geliştirmeyi amaçlar.

---

## 📚 Seminal (Kurucu) Literatür Okuma Listesi

| # | Yazar(lar) ve Yıl | Makale Başlığı ve Dergi | Temel Bilimsel Katkı |
| :--- | :--- | :--- | :--- |
| **1** | **David Deutsch (1985)** | *Quantum theory, the Church–Turing principle and the universal quantum computer* (*Proc. R. Soc. A*) | Evrensel kuantum Turing makinesini ve kuantum paralelliğinin biçimsel temelini tanımladı. |
| **2** | **Peter W. Shor (1994 / 1997)** | *Polynomial-Time Algorithms for Prime Factorization and Discrete Logarithms on a Quantum Computer* (*SIAM J. Comput.*) | RSA ve ayrık logaritma problemlerinde üstel kuantum hızlanmasını kanıtlayarak alanı tetikledi. |
| **3** | **Alexei Yu. Kitaev (1997 / 2003)** | *Fault-tolerant quantum computation by anyons* (*Annals of Physics*, 303(1)) | Torik kod (Toric Code) ve topolojik hata korumasını tanıtarak modern yüzey kodlarının önünü açtı. |
| **4** | **Daniel Gottesman (1997)** | *Stabilizer Codes and Quantum Error Correction* (Caltech Doktora Tezi) | Pauli grubu alt grupları üzerinden QEC kodlarını ve Gottesman–Knill teoremini birleştirdi. |
| **5** | **Austin G. Fowler et al. (2012)** | *Surface codes: Towards practical large-scale quantum computation* (*Phys. Rev. A*, 86, 032324) | 2D donanımlarda yüzey kodu mimarisi, hata eşiği ve mantıksal kapı (lattice surgery) mühendisliğini sistemleştirdi. |
| **6** | **Frank Arute et al. (2019)** | *Quantum supremacy using a programmable superconducting processor* (*Nature*, 574) | 53-kübitlik Sycamore işlemcisinde rastgele devre örneklemesi (RCS) ile ilk deneysel kuantum üstünlüğü kilometre taşını gösterdi. |
| **7** | **Jens Koch et al. (2007)** | *Charge-insensitive qubit design derived from the Cooper pair box* (*Phys. Rev. A*, 76) | Günümüz süperiletken işlemcilerinin omurgası olan **Transmon** kübit tasarımını ortaya koydu. |

---

## 🔬 Araştırma Metodolojisi: Kuram, Simülasyon ve Deney Üçgeni

Kuantum Mühendisliğinde yüksek etkili bir lisansüstü araştırma şu üç metodolojik disiplini birleştirir:

1. **Analitik ve Karmaşıklık Kuramı Kanıtları:**
   - BQP, QMA karmaşıklık sınıfları, Lindblad ana denklemi ($\dot{\rho} = -\frac{i}{\hbar}[H, \rho] + \sum_k \gamma_k (L_k \rho L_k^\dagger - \frac{1}{2}\{L_k^\dagger L_k, \rho\})$) ile açık sistem çözümü ve hata eşiği alt/üst sınırlarının ispatı.
2. **Yüksek Başarımlı Sayısal Kıyaslama (Benchmarking):**
   - Clifford devreleri için `Stim`, tam durum vektörü / yoğunluk matrisi için `QuTiP` ve tensör ağları (MPS/PEPS) ile klasik simülasyon sınırlarının test edilmesi; randomize kıyaslama (Randomized Benchmarking) ile kapı sadakati ölçümü.
3. **Donanım Deneyi ve Kalibrasyon Tekrarlanabilirliği:**
   - Bulut veya laboratuvar QPU'larında $T_1/T_2$ sürüklenmesinin (drift) zaman damgalı kaydı, okuma hatası matrisi (readout mitigation) doğrulaması ve ham ölçüm verilerinin Zenodo/GitHub üzerinde paylaşılması.

---

## 🏛️ Hedef Akademik Dergiler ve Konferanslar

- **Çekirdek Dergiler:** *PRX Quantum*, *npj Quantum Information* (Nature Portfolio), *Quantum* (açık erişim), *Physical Review Letters (PRL)*, *Nature Physics*, *IEEE Transactions on Quantum Engineering*.
- **Önde Gelen Konferanslar:** *QIP (Quantum Information Processing)*, *APS March Meeting*, *IEEE Quantum Week (QCE)*, *TQC (Theory of Quantum Computation)*, *QEC (International Conference on Quantum Error Correction)*.

---

## ✅ Yüksek Lisans / Doktora Tez Hazırlık Kontrol Listesi

- [ ] **Temel Makale Yeniden Üretimi (Reproduction):** Seçilen güncel bir *PRX Quantum* veya *Quantum* makalesinin ana şekli/deneyi kendi kodunuzla yeniden üretildi.
- [ ] **Açık Araştırma Sorusu:** qLDPC kod çözme, gürültü-farkında derleme (transpilation) veya yeni kübit kontrol darbesi üzerine özgün ve ölçülebilir hipotez kuruldu.
- [ ] **Klasik Kıyaslama Tabanı (Baseline):** Önerilen kuantum yönteminin en güçlü klasik alternatif (örn. tensör ağı, CPLEX/Gurobi) karşısındaki kaynak ve doğruluk dengesi adil biçimde test edildi.
- [ ] **arXiv Ön-Baskı (Preprint) Hazırlığı:** Makale `quant-ph` kategorisi standartlarında LaTeX (REVTeX 4.2) ile yazıldı ve tekrarlanabilirlik deposu eklendi.
