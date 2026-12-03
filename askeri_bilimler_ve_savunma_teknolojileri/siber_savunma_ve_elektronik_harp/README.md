[← Fakülte Ana Sayfası](../README.md) · [🌌 UAOS Ana Sayfa](../../readme.md) · [🗂️ Müfredat İndeksi](../../SUMMARY.md)

# 🛡️ Siber Savunma ve Elektronik Harp

> *“Elektronik spektrumu kontrol eden, savaş alanındaki algıyı ve komuta-kontrol döngüsünü kontrol eder.”* — **Thomas P. Ehrhard**

**Siber Savunma ve Elektronik Harp**, dijital ağların savunulması ile elektromanyetik spektrumun (EMS) askeri hakimiyetini tek bir siber-fiziksel harekat doktrininde birleştiren stratejik savunma disiplinidir. UAOS çatısı altında bu bölüm; RF sinyal istihbaratından (SIGINT) sayısal RF bellek (DRFM) aldatma mimarilerine, sıfır-güven askeri ağlarından bilişsel radar karıştırma algoritmalarına uzanan yüksek dayanıklılıklı mühendislik omurgasını kurar.

---

## 🏛️ Epistemik Çekirdek ve Harekat İlkeleri

- **Spektrum ve Siber Yakınsama (CEMA):** RF katmanındaki elektronik taarruz (EA), elektronik koruma (EP) ve elektronik destek (ES) faaliyetlerini ağ katmanı siber savunmayla eşgüdümlü yürütmek.
- **Sinyal Bütünlüğü ve Sızma Dayanıklılığı:** Düşük yakalanma olasılıklı (LPI/LPD) dalga şekilleri, frekans atlamalı yayılı spektrum (FHSS) ve TEMPEST/EMSEC sızıntı önleme standartlarını uygulamak.
- **Otonom Bilişsel Adaptasyon:** Gerçek zamanlı tehdit kütüphanesi dışındaki bilinmeyen radar/haberleşme sinyallerine karşı pekiştirmeli öğrenme tabanlı hızlı karşı-tedbir sentezlemek.

---

## 📂 7 Katmanlı Çekirdek Müfredat Mimarisi

| Katman | Çekirdek Konular | Hedeflenen Yetkinlik | Çıktı / Teslimat |
| :--- | :--- | :--- | :--- |
| [00 — Akademik Hazırlık ve Dil](00_Akademik_Hazirlik_ve_Dil/) | Askeri Terminoloji, Linux/POSIX Komuta Ortamı, Git, SDR Laboratuvar Kurulumu | NATO/savunma doktrin literatürünü okuma ve tekrarlanabilir analiz ortamı kurma | SDR ortam kurulum raporu & teknik sözlük |
| [01 — Temel Bilimler ve Giriş](01_Temel_Bilimler_ve_Giris/) | Elektromanyetik Dalgalar, Sinyaller ve Sistemler, Ayrık Matematik, C/Python | Fourier/spektral analiz yapma ve düşük seviye paket/sinyal işleme | Dijital spektrum analizörü & C soket modülü |
| [02 — Alan Dersleri](02_Alan_Dersleri/) | Radar Sistemleri, Sayısal Haberleşme, Siber Savunma Mimarileri, Kriptografi, RF | Radar menzil denklemi, $J/S$ oranları, ağ izleme (IDS) ve taktik veri bağları | GNU Radio alıcı-verici & Zeek/Suricata kural seti |
| [03 — Seçmeli ve İleri Uygulama](03_Secmeli_ve_Ileri_Uygulama/) | DRFM Tasarımı, Bilişsel EW, Tersine Mühendislik (Ghidra), SCADA/ICS Güvenliği | RF aldatma (RGPO/VGPO), gömülü aygıt analizi ve kritik altyapı savunması | DRFM aldatma simülasyonu & ICS olay müdahale planı |
| [04 — Araştırma ve Bitirme](04_Arastirma_ve_Bitirme/) | Bilişsel Radar Karıştırıcılar, Spektral Çatışma, Siber-Elektronik Harp (CEMA) | Spektral üstünlük metrikleri, çok etmenli EW karar modelleri ve doğrulama | Monograf & bilişsel radar karıştırıcı prototipi |
| [05 — Lisansüstü ve Akademik Kariyer](05_Lisansustu_ve_Akademik_Kariyer/) | Askeri Yöneylem, IEEE AES / TIFS Makale Analizi, Oyun Kuramsal EW Modelleri | Hakemli savunma araştırması tasarlama ve stokastik simülasyon değerlendirmesi | Oyun kuramsal EW modeli & tez önerisi |
| [06 — Sertifikasyon ve Endüstriyel Standartlar](06_Sertifikasyon_ve_Endustriyel_Standartlar/) | NATO AJP-3.6 / STANAG, TEMPEST, NIST SP 800-82, MITRE ATT&CK / ICS, OSCP/GCIA | Operasyonel SOC tatbikatları, kırmızı/mavi takım tatbikatı ve standart uyumluluğu | Mor takım (Purple Team) denetim raporu & playbook |

---

## 🧭 Kademeli Yetkinlik ve Harekat Yol Haritası

1. **Aşama 1 — Sinyal ve Ağ Temeli (`00–01`):** Elektromanyetik yayılım fiziği, I/Q örnekleme, hızlı Fourier dönüşümü (FFT) ve temel ağ protokollerinin paket düzeyinde çözümlenmesi.
2. **Aşama 2 — Radar, Spektrum ve Ağ Savunması (`02`):** Radar kesit alanı (RCS), karıştırma-sinyal ($J/S$) bütçesi, taktik kriptografi ve kurumsal/taktik ağlarda anomali tespiti.
3. **Aşama 3 — Aldatma ve Bilişsel Karşı-Tedbir (`03–04`):** Sayısal RF bellek (DRFM) ile mesafe/hız kapısı çekme (RGPO/VGPO) teknikleri ve çok kollu haydut (MAB) tabanlı bilişsel karıştırma.
4. **Aşama 4 — Doktrin ve Operasyonel Hazırlık (`05–06`):** NATO EW standartları, kritik endüstriyel kontrol sistemlerinin (ICS) savunulması ve siber-elektronik harp tatbikat yönetimi.

---

## 🔬 Öne Çıkan Araştırma Monografı

> [!TIP]
> **Ana Araştırma Raporu:** [📡 Elektronik Harp (EW), Bilişsel Radar Karıştırıcılar ve Sayısal RF Bellek (DRFM) Mimarisi](./04_Arastirma_ve_Bitirme/arastirma_elektronik_harp_ve_bilissel_radar_karistiricilar.md)
>
> Modern elektronik harbin EA/EP/ES üçlüsünü, radar menzil denklemi ve $J/S$ oranlarını, DRFM tabanlı Mesafe Kapısı Çekme (RGPO) aldatma mekaniklerini ve bilişsel elektronik harp algoritmalarını ele alır.

---

## 📚 Kanonik Kaynaklar ve Savunma Araç Yığını

### Temel Ders Kitapları ve Başvuru Eserleri
- **David Adamy** — *EW 101–104: A First Course in Electronic Warfare*: RF elektronik harp fiziği, anten kazancı, karıştırma ve alıcı duyarlılığı kanonu.
- **Merrill I. Skolnik** — *Introduction to Radar Systems*: Radar menzil denklemi, darbe-Doppler işleme ve hedef izleme temelleri.
- **Filippo Neri** — *Introduction to Electronic Defense Systems*: Modern DRFM aldatma teknikleri, LPI radarlar ve elektronik koruma mimarileri.
- **Karen L. Haykin** — *Cognitive Dynamic Systems*: Algı-eylem döngüsü ve bilişsel radar/elektronik harp sistemlerinin kuramsal temeli.
- **Richard Bejtlich** — *The Practice of Network Security Monitoring*: Ağ trafiği telemetrisi, tam paket yakalama ve saldırı tespiti.
- **Eric D. Knapp & Joel Thomas Langill** — *Industrial Network Security*: Kritik altyapı, SCADA/ICS protokolleri ve siber-fiziksel savunma.

### Açık Kaynak Laboratuvar ve Araç Yığını
- **SDR & RF Analizi:** `GNU Radio`, `SDRangel`, `HackRF / USRP`, `inspectrum`, `Liquid-DSP`
- **Ağ & Tehdit Avcılığı:** `Suricata`, `Zeek`, `Wireshark`, `Arkime`, `YARA`, `Sigma`
- **Tersine Mühendislik & Simülasyon:** `Ghidra`, `radare2`, `MATLAB / SciPy`, `Scapy`

---

## 🎯 İleri Uzmanlaşma Odakları (Specialization Tracks)

| Odak Alanı | Çekirdek Problem Uzayı | Hedeflenen Başyapıt Çıktısı |
| :--- | :--- | :--- |
| **Bilişsel Elektronik Harp** | Bilinmeyen dalga şekillerine gerçek zamanlı spektral yanıt | Pekiştirmeli öğrenme tabanlı adaptif karıştırıcı simülatörü |
| **DRFM ve Aldatma Sistemleri** | Mesafe/hız kapısı aldatması ve faz-uyumlu yankı sentezi | RGPO/VGPO ve sahte hedef üretici RF modeli |
| **Siber-Fiziksel ve ICS Savunma** | Taktik veri bağları ve kritik altyapı protokol güvenliği | Modbus/DNP3 anomali tespit motoru ve izolasyon mimarisi |
| **SIGINT ve Spektrum İstihbaratı** | Zayıf sinyal tespiti, modülasyon sınıflandırma, yön bulma | Derin öğrenme destekli otomatik modülasyon tanıma hattı |

---

## 🌉 Disiplinlerarası UAOS Köprüleri

- [🛡️ Siber Güvenlik Mühendisliği](../../meta_muhendislik/siber_guvenlik_muhendisligi/README.md) — Ağ güvenliği, kriptografik protokoller ve zafiyet analizi temelleri
- [📡 Elektronik ve Haberleşme Mühendisliği](../../meta_muhendislik/elektronik_ve_haberlesme_muhendisligi/README.md) — RF devre tasarımı, anten kuramı ve sayısal sinyal işleme
- [🕵️ OSINT ve Siber İstihbarat](../../ozel_arastirma_alanlari/osint_ve_siber_istihbarat/README.md) — Açık kaynak istihbarat füzyonu ve tehdit aktörü atıf metodolojisi

---

> [!NOTE]
> Bu bölüm altına yeni bir ders veya çalışma notu eklerken kök dizindeki [templates/COURSE_TEMPLATE.md](../../templates/COURSE_TEMPLATE.md) şablonunu kopyalayıp ilgili katman klasörüne yerleştirin.
