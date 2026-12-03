[← Fakülte Ana Sayfası](../README.md) · [🌌 UAOS Ana Sayfa](../../readme.md) · [🗂️ Müfredat İndeksi](../../SUMMARY.md)

# ⚽ Futbol Bilimi

> *“Futbol basit bir oyundur; zor olan onu basit oynamaktır.”* — **Johan Cruyff**

**Futbol Bilimi**, saha içi teknik-taktik karar süreçlerini egzersiz fizyolojisi, spor biyomekaniği, motor öğrenme ve yüksek frekanslı uzay-zamansal veri analitiğiyle birleştiren modern spor bilimleri disiplinidir. UAOS çatısı altında bu bölüm; maç içi metabolik yük yönetiminden 25 Hz optik takip verisiyle mekânsal kontrol (Pitch Control) ve beklenen gol (xG) modellemesine uzanan bilimsel performans omurgasını temsil eder.

---

## 🏛️ Epistemik Çekirdek ve Performans İlkeleri

- **Çok Etmenli Uzay-Zaman Modellemesi:** Saha üzerindeki 22 oyuncuyu ve topu statik istatistiklerle değil, sürekli dinamik Voronoi/olasılık alanları ve oyun kuramı etkileşimleriyle analiz etmek.
- **Bireyselleştirilmiş Yük–Toparlanma Dengesi:** GPS ivmeölçer verileri, kalp hızı değişkenliği (HRV) ve kas-iskelet biyomekaniğini birleştirerek sakatlık riskini minimize eden periyodizasyon kurmak.
- **Bağlamsal Karar Kalitesi:** Skor bazlı sonuç yanlılığından (outcome bias) arınarak, pozisyonların beklenen değerini (xG, xT, EPV) olasılık kalibrasyonuyla ölçmek.

---

## 📂 7 Katmanlı Çekirdek Müfredat Mimarisi

| Katman | Çekirdek Konular | Hedeflenen Yetkinlik | Çıktı / Teslimat |
| :--- | :--- | :--- | :--- |
| [00 — Akademik Hazırlık ve Dil](00_Akademik_Hazirlik_ve_Dil/) | Spor bilimleri terminolojisi, saha gözlem notasyonu, veri okuryazarlığı | Uluslararası futbol literatürünü ve maç raporlama dillerini okuma | Maç gözlem şablonu & literatür özeti |
| [01 — Temel Bilimler ve Giriş](01_Temel_Bilimler_ve_Giris/) | Fonksiyonel Anatomi, Egzersiz Fizyolojisi, Spor Biyomekaniği, Temel İstatistik | Enerji sistemleri ($VO_{2\max}$, laktat eşiği) ve kinematik analiz temelleri | Laktat eşiği test raporu & kinematik çizelge |
| [02 — Alan Dersleri](02_Alan_Dersleri/) | Taktiksel Periyodizasyon, Teknik Beceri Edinimi, Video/Maç Analizi, Spor Beslenmesi | Haftalık mikro-döngü planlama ve faz bazlı oyun analizi (4 temel an) | 6 haftalık taktiksel periyodizasyon planı |
| [03 — Seçmeli ve İleri Uygulama](03_Secmeli_ve_Ileri_Uygulama/) | Python ile Spor Analitiği, GPS/IMU Telemetrisi, Oyuncu İzleme (Scouting), Spor Psikolojisi | Olay ve takip verisinden (StatsBomb/SkillCorner) otomatik metrik üretimi | Python tabanlı oyuncu profilleme & radar panosu |
| [04 — Araştırma ve Bitirme](04_Arastirma_ve_Bitirme/) | Beklenen Gol (xG), Mekânsal Kontrol (Pitch Control), EPV, Takip Verisi Modellemesi | Uzay-zamansal futbol verisi üzerinde olasılıksal değerleme modeli kurma | Hesaplamalı taktik modeli & araştırma monografı |
| [05 — Lisansüstü ve Akademik Kariyer](05_Lisansustu_ve_Akademik_Kariyer/) | Biyoistatistiksel Boylamsal Analiz, Makine Öğrenmesi ile Sakatlık Tahmini, Araştırma Etiği | Çok düzeyli (mixed-effects) performans analizi ve hakemli yayın tasarımı | Sakatlık riski modelleme raporu & makale taslağı |
| [06 — Sertifikasyon ve Endüstriyel Standartlar](06_Sertifikasyon_ve_Endustriyel_Standartlar/) | UEFA Antrenörlük Lisans Çerçevesi, FIFA Performans Standartları, ISAK, NSCA CSCS | Uluslararası kulüp ve federasyon standartlarında saha ve laboratuvar yönetimi | UEFA/CSCS uyumlu sezonluk performans dosyası |

---

## 🧭 Kademeli Yetkinlik ve Saha-Veri Yol Haritası

1. **Aşama 1 — Fizyolojik ve Biyomekanik Temel (`00–01`):** Koşu mekaniği, yön değiştirme (COD) kuvvet vektörleri, aerobik/anaerobik kapasite testleri ve tanımlayıcı istatistiksel okuryazarlık.
2. **Aşama 2 — Taktiksel Metodoloji ve Video Analizi (`02`):** Hücum, savunma ve geçiş anlarının prensiplere ayrıştırılması; GPS dış yük (yüksek hızlı koşu, sprint) ile algılanan zorluk (sRPE) iç yükünün kalibrasyonu.
3. **Aşama 3 — Hesaplamalı Futbol Analitiği (`03–04`):** Lojistik regresyon/XGBoost ile şut kalitesi (xG) tahmini, Spearman/Fernández yaklaşımıyla 25 Hz Mekânsal Kontrol yüzeyleri ve Beklenen Top Sahipliği Değeri (EPV) hesaplaması.
4. **Aşama 4 — Profesyonel Kulüp ve Bilimsel Standartlar (`05–06`):** Akut:Kronik İş Yükü Oranı (ACWR) ve çok değişkenli yük modellerinin eleştirel değerlendirilmesi, UEFA/FIFA veri protokolleri ve disiplinlerarası performans departmanı yönetimi.

---

## 🔬 Öne Çıkan Araştırma Monografı

> [!TIP]
> **Ana Araştırma Raporu:** [⚽ Futbol Analitiği: Beklenen Gol (xG), Mekânsal Kontrol ve Dinamik Pozisyon Değerleme](./04_Arastirma_ve_Bitirme/arastirma_futbol_analitigi_beklenen_gol_xg_ve_mekansal_kontrol.md)
>
> 25 Hz optik ve GPS takip verileri üzerinde Beklenen Gol (xG) kalibrasyonunu, kinematik varış olasılığına dayalı Mekânsal Kontrol (Pitch Control) denklemlerini ve Markov/derin öğrenme tabanlı EPV pozisyon değerlemesini ele alır.

---

## 📚 Kanonik Kaynaklar ve Açık Kaynak Araç Seti

### Temel Ders Kitapları ve Başvuru Eserleri
- **Jens Bangsbo** — *Fitness Training in Football: A Scientific Approach*: Futbolun fizyolojik talepleri ve antrenman bilimi temeli.
- **David Sumpter** — *Soccermatics*: Futbol taktiklerinin matematik, fizik ve ağ kuramıyla modellenmesi.
- **Chris Anderson & David Sally** — *The Numbers Game*: Futbol istatistiğinde varyans, şut değeri ve karar analitiği.
- **William Spearman** — *Beyond Expected Goals (MIT Sloan)*: Fizik tabanlı Mekânsal Kontrol ve skorlama fırsatı (OBSO) modeli.
- **Javier Fernández & Luke Bornn** — *Wide Open Spaces & Decomposing the Immeasurable Sport*: Pitch control ve EPV çerçeveleri.
- **Vítor Frade / Xavier Tamarit** — *What is Tactical Periodization?*: Morfosiklus ve taktiksel bütünleşik antrenman metodolojisi.

### Açık Kaynak Veri Bilimi ve Analiz Araç Yığını
- **Futbol Veri Kütüphaneleri:** `kloppy`, `mplsoccer`, `statsbombpy`, `socceraction (VAEP)`, `floodlight`
- **Bilimsel Hesaplama & ML:** `Python (NumPy, SciPy, pandas, XGBoost, PyTorch)`, `R (tidyverse)`
- **Video & Saha Telemetrisi:** `Kinovea`, `Nacsport / LongoMatch (Open-source tagging)`, `QGIS / Matplotlib`

---

## 🎯 İleri Uzmanlaşma Odakları (Specialization Tracks)

| Odak Alanı | Çekirdek Problem Uzayı | Hedeflenen Başyapıt Çıktısı |
| :--- | :--- | :--- |
| **Hesaplamalı Taktik & Veri** | xG kalibrasyonu, Pitch Control, VAEP/EPV pas ağı | Açık StatsBomb/Metrica verisi üzerinde canlı EPV motoru |
| **Performans & Yük Yönetimi** | GPS telemetri, kalp hızı toparlanması, sakatlık önleme | Çok haftalı mikro-döngü yük ve yorgunluk kontrol paneli |
| **Oyuncu İzleme (Scouting)** | Yaş eğrisi modelleme, pozisyonel benzerlik (k-NN/PCA) | Veri güdümlü transfer kısa liste ve rol uyum raporu |
| **Biyomekanik & Rehabilitasyon** | Hamstring/ACL kuvvet asimetrisi, sahaya dönüş kriterleri | İzokinetik ve kinematik sahaya dönüş (RTP) protokolü |

---

## 🌉 Disiplinlerarası UAOS Köprüleri

- [🩺 Fizyoterapi ve Rehabilitasyon](../../saglik/fizyoterapi_ve_rehabilitasyon/README.md) — Spor yaralanmaları mekaniği, doku iyileşmesi ve sahaya dönüş protokolleri
- [🤖 Yapay Zeka ve Veri Mühendisliği](../../meta_muhendislik/yapay_zeka_ve_veri_muhendisligi/README.md) — Çok etmenli yörünge tahmini, bilgisayarla görü ve çizge sinir ağları
- [📈 İstatistik](../../temel_bilimler/istatistik/README.md) — Olasılık kalibrasyonu, Bayesyen hiyerarşik modeller ve hayatta kalma analizi

---

> [!NOTE]
> Bu bölüm altına yeni bir ders veya çalışma notu eklerken kök dizindeki [templates/COURSE_TEMPLATE.md](../../templates/COURSE_TEMPLATE.md) şablonunu kopyalayıp ilgili katman klasörüne yerleştirin.
