[← Fakülte Ana Sayfası](../README.md) · [🌌 UAOS Ana Sayfa](../../readme.md) · [🗂️ Müfredat İndeksi](../../SUMMARY.md)

# ⚛️ Kuantum Mühendisliği

> *“Doğa klasik değildir; eğer doğanın bir simülasyonunu yapmak istiyorsanız, onu kuantum mekaniği cinsinden inşa etmek zorundasınız.”* — **Richard Feynman**

**Kuantum Mühendisliği**, süperpozisyon, dolanıklık ve kuantum girişimi gibi mikroskobik ilkeleri kontrol edilebilir donanım mimarilerine, hata düzeltmeli kuantum işlemcilere ve ultra hassas algılama/iletişim sistemlerine dönüştüren ileri teknoloji disiplinidir. UAOS bünyesinde bu bölüm; Hilbert uzayı cebrinden kriyojenik süperiletken Transmon çiplerine ve yüzey kodlarına (Surface Codes) uzanan tam yığın (full-stack) bir kuantum mühendisliği yolu sunar.

---

## 🏛️ Epistemik Çekirdek ve Mühendislik İlkeleri

- **Koherens ve Gürültü Bütçesi Yönetimi:** $T_1$ enerji gevşemesi ve $T_2$ faz bozulması sürelerini mikrodalga/lazer kontrol darbesi hassasiyetiyle dengeleyerek kapı sadakatini (gate fidelity) maksimize etmek.
- **Fizikselden Mantıksal Kübite Ölçekleme:** Gürültülü orta ölçekli (NISQ) aygıtların sınırlarını aşmak için topolojik ve stabilizatör tabanlı Kuantum Hata Düzeltme (QEC) kodları tasarlamak.
- **Donanım–Yazılım Ortak Tasarımı (Co-Design):** Kuantum algoritmalarını (Shor, Grover, VQE, QAOA) doğrudan hedef işlemcinin bağlantı topolojisine ve doğal kapı kümesine göre derlemek.

---

## 📂 7 Katmanlı Çekirdek Müfredat Mimarisi

| Katman | Çekirdek Konular | Hedeflenen Yetkinlik | Çıktı / Teslimat |
| :--- | :--- | :--- | :--- |
| [00 — Akademik Hazırlık ve Dil](00_Akademik_Hazirlik_ve_Dil/) | Dirac bra-ket notasyonu, karmaşık sayılar, Python/Qiskit ortamı, kriyojenik güvenlik | Bloch küresi ve üniter matris notasyonunu akıcı biçimde kullanma | Bra-ket alıştırma seti & kurulum raporu |
| [01 — Temel Bilimler ve Giriş](01_Temel_Bilimler_ve_Giris/) | Lineer Cebir (Hermitik/Üniter Operatörler), Kuantum Mekaniği Temelleri, Elektromagnetik | Tensör çarpımı, Bell durumları, ölçüm postulatları ve süperpozisyon analizi | Tek/çift kübit durum simülatörü |
| [02 — Alan Dersleri](02_Alan_Dersleri/) | Kuantum Devreleri ve Algoritmaları, Devre QED, Süperiletken/Tuzak İyon Fiziği, Mikrodalga | Grover/QFT devreleri kurma, Josephson eklemi ve anharmonik osilatör modelleme | QFT/Grover devresi & Hamiltonian modeli |
| [03 — Seçmeli ve İleri Uygulama](03_Secmeli_ve_Ileri_Uygulama/) | Kuantum Hata Düzeltme (Surface Code), VQE/QAOA, Kuantum Kontrol & Darbe Şekillendirme | Sendrom ölçümü, MWPM kod çözme ve gürültü kanalı (Lindblad) simülasyonu | Gürültülü devre & QEC sendrom simülasyonu |
| [04 — Araştırma ve Bitirme](04_Arastirma_ve_Bitirme/) | Transmon/Fluxonium Mimarileri, Hata Eşiği Teoremi, Fotonik/Nötral Atom Platformları | Fizikselden mantıksala ölçekleme analizi ve kriyojenik kontrol bütçesi hesabı | Araştırma monografı & hata eşiği deneyi |
| [05 — Lisansüstü ve Akademik Kariyer](05_Lisansustu_ve_Akademik_Kariyer/) | Topolojik Kuantum Hesaplama (Anyonlar), qLDPC Kodları, Açık Kuantum Sistemleri | PRX Quantum / Nature Quantum Information makalelerini analiz ve yeniden üretim | qLDPC benchmark & seminer sunumu |
| [06 — Sertifikasyon ve Endüstriyel Standartlar](06_Sertifikasyon_ve_Endustriyel_Standartlar/) | Qiskit Developer Sertifikasyonu, OpenQASM 3.0, PQC Geçişi, Kriyojenik/RF Laboratuvar | Bulut QPU'larda derleme (transpilation), kalibrasyon ve endüstriyel standart uyumu | OpenQASM 3.0 derleme raporu & QPU kıyaslaması |

---

## 🧭 Kademeli Yetkinlik ve Donanım Yol Haritası

1. **Aşama 1 — Kuantum Bilgi Temeli (`00–01`):** Hilbert uzayları, yoğunluk matrisleri, dolanıklık ölçütleri ve temel kuantum mantık kapılarının matris analizi.
2. **Aşama 2 — Algoritmalar ve Fiziksel Platformlar (`02`):** Kuantum Fourier Dönüşümü, faz kestirimi, Josephson eklemi fiziği ve tuzak iyon / fotonik donanım mimarileri.
3. **Aşama 3 — Hata Düzeltme ve Darbe Mühendisliği (`03–04`):** Stabilizatör formalizmi, Yüzey Kodu sendrom çıkarımı, MWPM dekoderleri ve 10 mK kriyojenik mikrodalga yığını tasarımı.
4. **Aşama 4 — Ölçeklenebilirlik ve Endüstriyel Standart (`05–06`):** qLDPC yüksek oranlı kodlar, donanım-farkında devre derleme (transpilation) ve açık kaynak QPU kalibrasyon protokolleri.

---

## 🔬 Öne Çıkan Araştırma Monografı

> [!IMPORTANT]
> **Ana Araştırma Raporu:** [⚛️ Kuantum Hesaplama, Süperiletken Kübit Mimarileri ve Kuantum Hata Düzeltme (QEC)](./04_Arastirma_ve_Bitirme/arastirma_kuantum_hesaplama_ve_kubit_mimarileri.md)
>
> Bloch küresi ve yoğunluk matrisi temellerini, Süperiletken Transmon vs. Tuzak İyon platformlarının karşılaştırmasını, Shor 9-kübit ve Yüzey Kodu (Surface Code) topolojilerini, eşik teoremini ve seyreltme buzdolabı (10 mK) kriyojenik kontrol yığınını inceler.

---

## 📚 Kanonik Kaynaklar ve Açık Kaynak Araç Seti

### Temel Ders Kitapları ve Başvuru Eserleri
- **Michael A. Nielsen & Isaac L. Chuang** — *Quantum Computation and Quantum Information* ("Mike & Ike"): Kuantum bilişimin evrensel başucu kitabı.
- **John Preskill** — *Lecture Notes for Quantum Computation* (Caltech): Kuantum enformasyon ve hata düzeltme ders notları.
- **Alexandre Blais, Arne L. Grimsmo, S. M. Girvin, Andreas Wallraff** — *Circuit Quantum Electrodynamics*: Süperiletken kübit ve kavite QED teorisi.
- **Daniel A. Lidar & Todd A. Brun** — *Quantum Error Correction*: Stabilizatör, topolojik ve hata bastırma yöntemleri.
- **Chris Bernhardt** — *Quantum Computing for Everyone*: Sezgisel lineer cebirden kuantum algoritmalarına giriş.
- **Scott Aaronson** — *Quantum Computing Since Democritus*: Kuantum karmaşıklık sınıfları ve kuramsal sınırlar.

### Açık Kaynak Laboratuvar ve Araç Yığını
- **Kuantum SDK & Derleyiciler:** `Qiskit`, `Cirq`, `PennyLane`, `TKET`, `OpenQASM 3.0`
- **Hata Düzeltme & Fizik Simülasyonu:** `Stim (stabilizer QEC)`, `PyMatching`, `QuTiP`, `scQubits`
- **Donanım & Kontrol:** `Qiskit Metal (süperiletken çip tasarımı)`, `ARTIQ (tuzak iyon kontrolü)`

---

## 🎯 İleri Uzmanlaşma Odakları (Specialization Tracks)

| Odak Alanı | Çekirdek Problem Uzayı | Hedeflenen Başyapıt Çıktısı |
| :--- | :--- | :--- |
| **Süperiletken Kübit & Devre QED** | Transmon/Fluxonium tasarımı, Purcell filtresi, 10 mK yığın | `scQubits` + `Qiskit Metal` ile kavite-kübit kuplaj modeli |
| **Kuantum Hata Düzeltme (QEC)** | Yüzey kodu, qLDPC, mantıksal hata eşiği ve sendrom çözme | `Stim` + `PyMatching` ile mantıksal hata eşiği eğrisi |
| **Kuantum Algoritmalar & Derleme** | VQE, QAOA, topolojiye duyarlı kapı sentezi (transpilation) | Özel OpenQASM 3.0 devre optimizasyon geçişi |
| **Kuantum Kontrol & Darbe Tasarımı** | DRAG darbeleri, sızıntı bastırma, Lindblad gürültü analizi | QuTiP ile optimal kontrol (GRAPE) darbe şekillendirmesi |

---

## 🌉 Disiplinlerarası UAOS Köprüleri

- [🌌 Fizik](../../temel_bilimler/fizik/README.md) — Kuantum mekaniği, yoğun madde fiziği ve kuantum optik
- [💻 Bilgisayar Mühendisliği](../../meta_muhendislik/bilgisayar_muhendisligi/README.md) — Karmaşıklık sınıfları (BQP), derleyici tasarımı ve kontrol sistemleri
- [📐 Matematik](../../temel_bilimler/matematik/README.md) — Hilbert uzayları, grup temsilleri ve cebirsel topoloji

---

> [!TIP]
> Bu bölüm altına yeni bir ders veya çalışma notu eklerken kök dizindeki [templates/COURSE_TEMPLATE.md](../../templates/COURSE_TEMPLATE.md) şablonunu kopyalayıp ilgili katman klasörüne yerleştirin.
