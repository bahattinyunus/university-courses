[← Fakülte Ana Sayfası](../README.md) · [🌌 UAOS Ana Sayfa](../../readme.md) · [🗂️ Müfredat İndeksi](../../SUMMARY.md)

# 🛡️ Siber Güvenlik Mühendisliği

> *“Güvenlik bir ürün değil, sürekli doğrulanan bir süreçtir; saldırgan yalnızca tek bir açık bulmaya ihtiyaç duyarken savunmacı tüm saldırı yüzeyini kapatmak zorundadır.”* — **Bruce Schneier**

**Siber Güvenlik Mühendisliği**, kriptografinin matematiksel kesinliğini işletim sistemi çekirdeği, ağ protokolleri ve donanım sınırlarındaki savunma/saldırı mühendisliğiyle birleştiren kritik güvenlik disiplinidir. UAOS kapsamında bu portal; bellek güvenliği ve tersine mühendislikten post-kuantum kriptografi ve Sıfır Güven (Zero Trust) mimarilerine uzanan bütüncül bir mühendislik yol haritası sunar.

---

## 🏛️ Epistemik Çekirdek ve Tasarım İlkeleri

- **Saldırı Yüzeyi Minimizasyonu ve En Az Yetki:** Her bileşeni varsayılan olarak güvensiz kabul edip kriptografik kimlik ve mikrosegmentasyon ile izole etmek.
- **Derinlemesine Savunma (Defense in Depth):** Uygulama, çekirdek (eBPF/LSM), ağ ve donanım (TPM/TEE) katmanlarında birbirinden bağımsız güvenlik bariyerleri kurmak.
- **Hasım Modellemesi (Adversarial Thinking):** Tehdit modelleme (STRIDE/PASTA), fuzzing ve kırmızı/mor takım simülasyonlarıyla sistemleri bozulma noktasında test etmek.

---

## 📂 7 Katmanlı Çekirdek Müfredat Mimarisi

| Katman | Çekirdek Konular | Hedeflenen Yetkinlik | Çıktı / Teslimat |
| :--- | :--- | :--- | :--- |
| [00 — Akademik Hazırlık ve Dil](00_Akademik_Hazirlik_ve_Dil/) | Linux sistem yönetimi, ağ temelleri, güvenlik terminolojisi, yasal etik çerçeve | İzole laboratuvar (VM/sandbox) kurulumu ve sorumlu zafiyet bildirimi | Laboratuvar topolojisi & etik kılavuz |
| [01 — Temel Bilimler ve Giriş](01_Temel_Bilimler_ve_Giris/) | Sayılar Teorisi, Soyut Cebir, Bilgisayar Mimarisi (x86-64/ARM), C & Assembly | Modüler aritmetik, bellek yerleşimi (stack/heap) ve ağ paket analizi | C bellek analiz aracı & paket yakalayıcı |
| [02 — Alan Dersleri](02_Alan_Dersleri/) | Uygulamalı Kriptografi, İşletim Sistemi Güvenliği, Ağ Güvenliği, Web & API Güvenliği | Simetrik/asimetrik protokol analizi, TLS 1.3, IAM ve zafiyet sınıflandırma | Tehdit modeli & güvenli protokol uygulaması |
| [03 — Seçmeli ve İleri Uygulama](03_Secmeli_ve_Ileri_Uygulama/) | Tersine Mühendislik, İkili İstismar (Binary Exploitation), eBPF Güvenliği, Bulut Güvenliği | Fuzzing (AFL++/libFuzzer), çekirdek kancaları (LSM/XDP) ve konteyner izolasyonu | eBPF izleme modülü & zafiyet analiz raporu |
| [04 — Araştırma ve Bitirme](04_Arastirma_ve_Bitirme/) | Post-Kuantum Kriptografi (ML-KEM/ML-DSA), Zero Trust (SPIFFE/SPIRE), XDP/eBPF | Kuantum sonrası geçiş mimarisi ve çekirdek düzeyi sıfır güven politikası tasarlama | Araştırma monografı & PQC hibrit prototipi |
| [05 — Lisansüstü ve Akademik Kariyer](05_Lisansustu_ve_Akademik_Kariyer/) | Biçimsel Güvenlik İspatları (ProVerif/Tamarin), IEEE S&P / USENIX Security Okumaları | Kriptografik protokol doğrulama ve akademik güvenlik makalesi değerlendirme | Protokol doğrulama modeli & makale eleştirisi |
| [06 — Sertifikasyon ve Endüstriyel Standartlar](06_Sertifikasyon_ve_Endustriyel_Standartlar/) | NIST CSF 2.0, NIST FIPS 203/204/205, ISO/IEC 27001, OSCP/CISSP, MITRE ATT&CK | Uyumluluk denetimi, olay müdahale (IR) ve SOC algılama mühendisliği | ATT&CK kapsama matrisi & IR oyun kitabı |

---

## 🧭 Kademeli Yetkinlik ve Laboratuvar Yol Haritası

1. **Aşama 1 — Bellek, İkili Kod ve Ağ Temeli (`00–01`):** x86-64/ARM çağrı sözleşmeleri, yığın/yığınak (stack/heap) düzeni, TCP/IP paket anatomisi ve yasal sınırlar içinde izole sanal laboratuvar yönetimi.
2. **Aşama 2 — Kriptografi ve Protokol Savunması (`02`):** AEAD (AES-GCM, ChaCha20-Poly1305), HKDF, TLS 1.3 el sıkışması, kimlik doğrulama protokolleri ve güvenli yazılım yaşam döngüsü (SSDLC).
3. **Aşama 3 — Çekirdek Güvenliği ve PQC Geçişi (`03–04`):** Ghidra ile ikili analiz, AFL++ kapsama güdümlü fuzzing, eBPF/XDP ile çekirdek içi paket filtreleme ve ML-KEM/ML-DSA hibrit entegrasyonu.
4. **Aşama 4 — Biçimsel İspat ve Kurumsal Dayanıklılık (`05–06`):** Tamarin/ProVerif ile protokol güvenliği ispatları, SPIFFE/SPIRE iş yükü kimlikleri ve MITRE ATT&CK tabanlı tehdit avcılığı.

---

## 🔬 Öne Çıkan Araştırma Monografı

> [!IMPORTANT]
> **Ana Araştırma Raporu:** [🛡️ Post-Kuantum Kriptografi (PQC), Sıfır Güven Mimarisi (Zero Trust) ve Çekirdek Güvenliği (eBPF)](./04_Arastirma_ve_Bitirme/arastirma_post_kuantum_kriptografi_ve_sifir_guven.md)
>
> Shor algoritması karşısında klasik kriptografinin çözülüşünü, NIST FIPS 203/204/205 kafes ve hash tabanlı standartlarını (ML-KEM, ML-DSA, SLH-DSA), X25519+ML-KEM-768 hibrit el sıkışmasını, SPIFFE/SPIRE kimlik mimarisini ve eBPF/XDP çekirdek korumasını ele alır.

---

## 📚 Kanonik Kaynaklar ve Açık Kaynak Araç Seti

### Temel Ders Kitapları ve Başvuru Eserleri
- **Ross Anderson** — *Security Engineering: A Guide to Building Dependable Distributed Systems*: Büyük ölçekli güvenlik mimarisi klasiği.
- **Jonathan Katz & Yehuda Lindell** — *Introduction to Modern Cryptography*: İspat temelli modern kriptografi teorisi.
- **Jean-Philippe Aumasson** — *Serious Cryptography*: Uygulamalı kriptografide pratik tuzaklar ve protokol tasarımı.
- **Jon Erickson** — *Hacking: The Art of Exploitation*: Bellek güvenliği ve düşük seviye istismar mekanikleri.
- **Liz Rice** — *Learning eBPF*: Linux çekirdeği içinde programlanabilir güvenlik ve gözlemlenebilirlik.
- **Evan Gilman & Doug Barth** — *Zero Trust Networks*: Çevresiz (perimeterless) ağlarda güven ve kimlik mimarisi.

### Açık Kaynak Laboratuvar ve Araç Yığını
- **Tersine Mühendislik & Analiz:** `Ghidra`, `radare2`, `GDB + pwndbg`, `AFL++`, `Semgrep`
- **Kriptografi & Ağ:** `OpenSSL 3.x + liboqs (Open Quantum Safe)`, `Wireshark`, `Zeek`, `Suricata`
- **Çekirdek, Bulut & Zero Trust:** `Cilium / Tetragon (eBPF)`, `SPIFFE / SPIRE`, `Falco`, `YARA`, `Sigma`

---

## 🎯 İleri Uzmanlaşma Odakları (Specialization Tracks)

| Odak Alanı | Çekirdek Problem Uzayı | Hedeflenen Başyapıt Çıktısı |
| :--- | :--- | :--- |
| **Uygulamalı & Post-Kuantum Kriptografi** | Kafes/hash tabanlı imzalar, hibrit TLS ve anahtar değişimi | `liboqs` tabanlı hibrit X25519+ML-KEM-768 protokol prototipi |
| **Çekirdek & Sistem Güvenliği** | Bellek bozulmaları, LSM kancaları, konteyner kaçışları | eBPF/Tetragon tabanlı çalışma zamanı anomali engelleyici |
| **Sıfır Güven & Bulut Mimarisi** | İş yükü kimlik doğrulaması, mTLS, mikrosegmentasyon | SPIFFE/SPIRE destekli çok bölgeli Zero Trust servis ağı |
| **Saldırgan Araştırma & Olay Müdahale** | Fuzzing, ikili zafiyet keşfi, ATT&CK algılama kuralları | AFL++ fuzzing kampanyası & Sigma/YARA kural seti |

---

## 🌉 Disiplinlerarası UAOS Köprüleri

- [🔐 Kuantum İletişim ve Kriptografi](../../ozel_arastirma_alanlari/kuantum_iletisim_ve_kriptografi/README.md) — QKD protokolleri ve kuantum ağ güvenliği
- [📐 Matematik](../../temel_bilimler/matematik/README.md) — Kafes teorisi (LWE/SIS), eliptik eğriler ve sayılar teorisi
- [🛰️ Siber Savunma ve Elektronik Harp](../../askeri_bilimler_ve_savunma_teknolojileri/siber_savunma_ve_elektronik_harp/README.md) — Kritik altyapı savunması ve stratejik siber harekat

---

> [!TIP]
> Bu bölüm altına yeni bir ders veya çalışma notu eklerken kök dizindeki [templates/COURSE_TEMPLATE.md](../../templates/COURSE_TEMPLATE.md) şablonunu kopyalayıp ilgili katman klasörüne yerleştirin.
