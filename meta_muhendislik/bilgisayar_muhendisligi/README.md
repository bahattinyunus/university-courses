[← Fakülte Ana Sayfası](../README.md) · [🌌 UAOS Ana Sayfa](../../readme.md) · [🗂️ Müfredat İndeksi](../../SUMMARY.md)

# 💻 Bilgisayar Mühendisliği

> *“Bilgisayar bilimi, en az teleskopların astronomi ile ilgili olduğu kadar bilgisayarlarla ilgilidir.”* — **Edsger W. Dijkstra**

**Bilgisayar Mühendisliği**, hesaplama teorisinin soyut matematiksel sınırlarını silikon mimarisi, işletim sistemleri ve dağıtık ağ protokolleriyle birleştiren temel mühendislik disiplinidir. UAOS çatısı altında bu bölüm; Turing makinelerinden çok çekirdekli işlemci boru hatlarına, derleyici tasarımından hata toleranslı küresel dağıtık sistemlere uzanan epistemik omurgayı temsil eder.

---

## 🏛️ Epistemik Çekirdek ve Tasarım İlkeleri

- **Soyutlama Katmanları (Abstraction Stack):** Transistör fiziğinden kapı mantığına, ISA'dan çekirdek uzayına ve dağıtık konsensüse kadar her katmanda deterministik arayüzler kurmak.
- **Zaman–Uzay ve İletişim Karmaşıklığı:** Algoritmik karmaşıklığı ($\mathcal{O}$-notasyonu) önbellek yerelliği, bellek hiyerarşisi ve ağ gecikmesiyle birlikte optimize etmek.
- **Hata Toleransı ve Doğrulanabilirlik:** Kısmi arızalar, yarış koşulları ve Bizans hataları altında sistem değişmezlerini (invariants) matematiksel olarak korumak.

---

## 📂 7 Katmanlı Çekirdek Müfredat Mimarisi

| Katman | Çekirdek Konular | Hedeflenen Yetkinlik | Çıktı / Teslimat |
| :--- | :--- | :--- | :--- |
| [00 — Akademik Hazırlık ve Dil](00_Akademik_Hazirlik_ve_Dil/) | Teknik İngilizce, Git/Linux iş akışı, LaTeX, algoritmik problem çözme | Birincil literatürü okuma ve tekrarlanabilir kod ortamı kurma | Kurulum rehberi & teknik özet raporu |
| [01 — Temel Bilimler ve Giriş](01_Temel_Bilimler_ve_Giris/) | Ayrık Matematik, Lineer Cebir, Olasılık, Sayısal Mantık, C ile Programlama | Hesaplamalı modelleri formal olarak kurma ve düşük seviye bellek yönetimi | Mantık devre simülasyonu & C bellek ayırıcı |
| [02 — Alan Dersleri](02_Alan_Dersleri/) | Veri Yapıları, Algoritmalar, Bilgisayar Mimarisi, İşletim Sistemleri, Ağlar, VTYS | Çekirdek zamanlama, sanal bellek, B-Tree/LSM indeksleme ve TCP/IP analizi | Mini Unix kabuğu / RISC-V CPU prototipi |
| [03 — Seçmeli ve İleri Uygulama](03_Secmeli_ve_Ileri_Uygulama/) | Derleyiciler (LLVM), Dağıtık Sistemler, GPU/Paralel Hesaplama, Rust Sistemleri | Çok iş parçacıklı eşzamanlılık, kilit-siz veri yapıları ve kod üretimi | LLVM geçişi veya paralel işleme motoru |
| [04 — Araştırma ve Bitirme](04_Arastirma_ve_Bitirme/) | Konsensüs protokolleri, CAP/PACELC teoremleri, durum makinesi replikasyonu | Dağıtık sistemlerde güvenlik (safety) ve canlılık (liveness) ispatı | Monograf & Raft/Paxos küme uygulaması |
| [05 — Lisansüstü ve Akademik Kariyer](05_Lisansustu_ve_Akademik_Kariyer/) | Biçimsel Doğrulama (TLA+), Sistem Makalesi Okuma (SOSP/OSDI), Tez Metodolojisi | Hakemli sistem değerlendirmesi, kıyaslama (benchmark) ve literatür sentezi | TLA+ spesifikasyonu & araştırma önerisi |
| [06 — Sertifikasyon ve Endüstriyel Standartlar](06_Sertifikasyon_ve_Endustriyel_Standartlar/) | POSIX, IEEE 754, CNCF/Kubernetes, CKA/AWS SAA, ISO/IEC 25010 | Üretim ortamı gözlemlenebilirliği, SRE pratikleri ve standart uyumluluğu | Üretim mimarisi denetimi & SRE runbook |

---

## 🧭 Kademeli Yetkinlik ve Laboratuvar Yol Haritası

1. **Aşama 1 — Temel ve Silikon Sınırı (`00–01`):** C ile işaretçi aritmetiği, sanal bellek temelleri, mantık kapılarından tek-döngü (single-cycle) işlemci taslağına geçiş ve ayrık matematiksel ispat disiplini.
2. **Aşama 2 — Çekirdek ve Sistem Omurgası (`02`):** Süreç/iş parçacığı zamanlayıcıları, dosya sistemleri, B-Tree / LSM-Tree depolama motorları ve soket düzeyinde güvenilir aktarım protokollerinin sıfırdan inşası.
3. **Aşama 3 — Paralellik, Derleyici ve Dağıtık Mimari (`03–04`):** Çok düğümlü kümelerde ağ bölünmesi altında tutarlılık (Raft, Multi-Paxos, PBFT), kilitsiz eşzamanlılık ve LLVM IR optimizasyonu.
4. **Aşama 4 — Doğrulama ve Üretim Standardı (`05–06`):** TLA+ ile durum uzayı model kontrolü, eBPF tabanlı çekirdek telemetrisi ve SRE hata bütçesi (error budget) mühendisliği.

---

## 🔬 Öne Çıkan Araştırma Monografı

> [!IMPORTANT]
> **Ana Araştırma Raporu:** [🌐 Dağıtık Sistemler, Konsensüs Protokolleri (Paxos, Raft, BFT) ve CAP Teoremi Mimarisi](./04_Arastirma_ve_Bitirme/arastirma_dagitik_sistemler_ve_konsensus_protokolleri.md)
>
> Asenkron ağlarda FLP imkansızlık sonucunu, PACELC ödünleşimlerini, Raft lider seçimi/log replikasyonu mekaniklerini, PBFT eşiklerini ($N \ge 3f + 1$) ve TLA+ ile biçimsel doğrulama pratiklerini ele alır.

---

## 📚 Kanonik Kaynaklar ve Açık Kaynak Araç Seti

### Temel Ders Kitapları ve Başvuru Eserleri
- **Donald E. Knuth** — *The Art of Computer Programming (Vol. 1–4A)*: Algoritmik analiz ve veri yapılarının temel ansiklopedisi.
- **Thomas H. Cormen, Charles E. Leiserson, Ronald L. Rivest, Clifford Stein** — *Introduction to Algorithms (CLRS)*: Asimptotik analiz, çizge ve dinamik programlama kanonu.
- **David A. Patterson & John L. Hennessy** — *Computer Organization and Design (RISC-V Edition)*: Donanım–yazılım arayüzü ve boru hattı mimarisi.
- **Remzi H. Arpaci-Dusseau & Andrea C. Arpaci-Dusseau** — *Operating Systems: Three Easy Pieces (OSTEP)*: Sanallaştırma, eşzamanlılık ve kalıcılık temelleri.
- **Martin Kleppmann** — *Designing Data-Intensive Applications*: Dağıtık veri depoları, replikasyon ve konsensüs mimarisi.
- **Alfred V. Aho, Monica S. Lam, Ravi Sethi, Jeffrey D. Ullman** — *Compilers: Principles, Techniques, and Tools*: Sözcüksel analizden kod üretimine derleyici teorisi.

### Açık Kaynak Laboratuvar ve Araç Yığını
- **Diller & Derleyiciler:** `GCC / Clang`, `LLVM`, `Rust (cargo)`, `C++23`, `Python`
- **Sistem & Donanım Simülasyonu:** `QEMU`, `RARS / Spike (RISC-V)`, `Verilator`, `Docker / containerd`
- **Gözlemlenebilirlik & Biçimsel Doğrulama:** `GDB / LLDB`, `perf`, `eBPF / bpftrace`, `TLA+ Toolbox`, `Wireshark`

---

## 🎯 İleri Uzmanlaşma Odakları (Specialization Tracks)

| Odak Alanı | Çekirdek Problem Uzayı | Hedeflenen Başyapıt Çıktısı |
| :--- | :--- | :--- |
| **Sistem & Çekirdek Mimarisi** | Sanal bellek, dosya sistemleri, I/O zamanlayıcıları | `io_uring` / eBPF tabanlı düşük gecikmeli I/O motoru |
| **Dağıtık Veri & Konsensüs** | Durum makinesi replikasyonu, parçalı veri tabanları | TLA+ ile doğrulanmış Raft tabanlı anahtar-değer deposu |
| **Derleyiciler & Dil Tasarımı** | SSA optimizasyonları, tip çıkarımı, hedef kod üretimi | LLVM tabanlı özel ara dil (IR) optimizasyon geçişi |
| **Donanım & RISC-V Tasarımı** | Boru hattı tehlikeleri, önbellek tutarlılığı (MESI) | Verilator ile simüle edilmiş 5 aşamalı RISC-V çekirdeği |

---

## 🌉 Disiplinlerarası UAOS Köprüleri

- [📐 Matematik](../../temel_bilimler/matematik/README.md) — Ayrık yapılar, kategori teorisi ve biçimsel ispat temelleri
- [⚛️ Kuantum Mühendisliği](../../ozel_arastirma_alanlari/kuantum_muhendisligi/README.md) — Kuantum kapı devreleri ve post-klasik hesaplama modelleri
- [🧠 Zihin Mimarisi](../../epistemik/zihin_mimarisi/README.md) — İlk ilkeler düşüncesi, bilişsel sistem tasarımı ve bilgi grafikleri

---

> [!TIP]
> Bu bölüm altına yeni bir ders veya çalışma notu eklerken kök dizindeki [templates/COURSE_TEMPLATE.md](../../templates/COURSE_TEMPLATE.md) şablonunu kopyalayıp ilgili katman klasörüne yerleştirin.
