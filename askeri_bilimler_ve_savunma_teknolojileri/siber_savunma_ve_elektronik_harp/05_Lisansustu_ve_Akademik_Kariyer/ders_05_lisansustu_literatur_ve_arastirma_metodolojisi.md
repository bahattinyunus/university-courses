[← Kademe](./README.md) · [📚 Bölüm](../README.md) · [🌌 UAOS Ana Sayfa](../../../readme.md)

# 🎓 Lisansüstü Savunma Literatürü, Bilişsel EW ve Araştırma Metodolojisi

### *Siber Savunma ve Elektronik Harp · Kademe 05 Ders ve Uygulama Modülü*

> *“Elektronik muharebede üstünlük, fiziksel donanımın ötesinde karar döngüsünün (OODA Loop) rakipten katbekat hızlı ve gürbüz işlemesidir.”* — **John Boyd (uyarlama)**

---

## 🎯 Modülün Amacı

Kademe 05; savunma teknolojileri, bilişsel radar, siber-fiziksel güvenlik ve stratejik komuta-kontrol alanlarında yüksek lisans ve doktora düzeyinde özgün bilimsel araştırma yürütecek araştırmacılar için kuramsal kanonu ve doğrulama metodolojilerini sunar.

---

## 🏛️ Alanın Kurucu Çalışmaları ve Bilimsel Doktrinleri

| Kuramcı / Kurum | Temel Eser veya Çerçeve | Alana Katkısı |
| :--- | :--- | :--- |
| **Simon Haykin** | *Cognitive Radar: A Way of the Future* (IEEE SPM, 2006) | Algı–eylem döngüsüyle ortamdan öğrenen bilişsel radar paradigmasını tanımladı |
| **Joseph Mitola III** | *Cognitive Radio: An Integrated Agent Architecture* (2000) | Dinamik spektrum erişimi ve yazılım tanımlı radyo zekâsının temelini attı |
| **John Boyd** | *Patterns of Conflict / OODA Loop* | Gözlem–Yönelim–Karar–Eylem döngüsüyle bilgi savaşında tempo üstünlüğünü kuramlaştırdı |
| **A. Farina & F. A. Studer** | *Radar Data Processing* | Çoklu sensör füzyonu, Kalman filtreleme ve elektronik karıştırma altında izleme teorisi |
| **DARPA** | *Spectrum Collaboration Challenge (SC2)* | Otonom radyo ağlarının işbirlikçi spektrum paylaşımı için yapay zekâ ölçütleri |

---

## 🔬 Savunma ve Spektrum Araştırma Metodolojileri

1. **Çoklu-Sadakatli Simülasyon (HIL / SIL):** Önce fiziksel kanal ve çoklu yol (*multipath*) modellerinde yazılım-döngüde (SIL) Monte Carlo denemeleri yapılır; ardından FPGA/USRP donanım-döngüde (HIL) testleriyle gecikme ve faz gürültüsü doğrulanır.
2. **Oyun Kuramsal Etki Analizi:** Jammer ile radar/alıcı arasındaki etkileşim sıfır toplamlı veya Stackelberg oyunları olarak modellenip Nash dengesi stratejileri ispatlanır.
3. **Çekişmeli Sağlamlık (Adversarial Robustness):** Derin öğrenme tabanlı modülasyon tanıma (AMC) sınıflandırıcılarının RF bozucu saldırılara (*adversarial RF perturbations*) karşı direnci ölçülür.

---

## 📚 Başlıca Hakemli Dergi ve Konferanslar

- *IEEE Transactions on Aerospace and Electronic Systems (TAES)*
- *IEEE Transactions on Information Forensics and Security (TIFS)*
- *IET Radar, Sonar & Navigation*
- *IEEE Radar Conference / Military Communications Conference (MILCOM)*

---

## ✅ Lisansüstü Tez ve Makale Kontrol Listesi

- [ ] Fiziksel kanal modeli (AWGN, Rayleigh/Rician sönümleme, Doppler kayması) gerçekçi parametrelerle tanımlandı.
- [ ] Önerilen algoritma, klasik baz çizgisi yöntemlerle (ör. CFAR, MVDR, standart HMM) SNR ve $J/S$ eksenlerinde kıyaslandı.
- [ ] Siber güvenlik deneylerinde CVE/CWE ve MITRE ATT&CK referansları eksiksiz verildi; etik açıklık bildirim kurallarına uyuldu.
- [ ] Hesaplama karmaşıklığı ($O$-notasyonu) ve gerçek zamanlı FPGA/DSP uygulanabilirliği raporlandı.
