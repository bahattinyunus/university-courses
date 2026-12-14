[← Kademe](./README.md) · [📚 Bölüm](../README.md) · [🌌 UAOS Ana Sayfa](../../../readme.md)

# 🚨 Afet Yönetimi Terminolojisi, TAMP/ICS Dili ve Hazırlık

### *Afet Yönetimi ve Acil Durum Teknolojileri · Kademe 00 Ders ve Uygulama Modülü*

> *“Afetlere müdahale kriz anında başlar, ancak hayat kurtaran gerçek başarı krizden yıllar önce kurulan hazırlık ve ortak komuta dilindedir.”* — **Sendai Afet Risk Azaltma Çerçevesi**

---

## 1. Modülün Amacı ve Kapsamı

Bu hazırlık modülü; **Bütünleşik Afet Yönetimi Döngüsü**nü, **Türkiye Afet Müdahale Planı (TAMP)** ile uluslararası **Olay Komuta Sistemi (ICS)** terminolojisini, sismoloji/hidrometeoroloji metriklerini ve acil durum teknolojileri sözlüğünü kazandırır.

---

## 2. Çekirdek Afet Yönetimi Terminolojisi (TR / EN Sözlük)

| Türkçe Terim | İngilizce Karşılık | Kısaltma / Birim | Kavramsal Açıklama |
| :--- | :--- | :--- | :--- |
| **Tehlike** | Hazard | `H` | Can, mal veya çevre kaybına yol açabilecek doğa veya insan kaynaklı olay olasılığı |
| **Maruziyet** | Exposure | `E` | Tehlike bölgesinde bulunan nüfus, yapı stoğu ve kritik altyapı varlıkları |
| **Kırılganlık (Savunmasızlık)** | Vulnerability | `V` | Topluluğun veya yapının tehlike karşısında hasar görme duyarlılığı |
| **Afet Riski** | Disaster Risk | $R = H \times E \times V$ | Tehlike, maruziyet ve kırılganlığın birleşik beklenen kayıp düzeyi |
| **Olay Komuta Sistemi** | Incident Command System | `ICS` | Çok kurumluk acil müdahalede standart komuta, lojistik ve planlama hiyerarşisi |
| **Bütünleşik Afet Döngüsü** | Disaster Management Cycle | `4 Evre` | Zarar Azaltma, Hazırlık, Müdahale ve İyileştirme evreleri |
| **Deprem Erken Uyarı** | Earthquake Early Warning | `EEW` | Hızlı $P$-dalgasını algılayarak yıkıcı $S$/yüzey dalgası gelmeden uyarı üretme |
| **En Yüksek Yer İvmesi** | Peak Ground Acceleration | `PGA` ($\text{g}$ veya $\text{cm/s}^2$) | Deprem sırasında zeminde ölçülen maksimum ivme büyüklüğü |
| **Arama ve Kurtarma** | Urban Search and Rescue | `USAR / Kentsel AK` | Enkaz altında teknik cihazlar ve köpeklerle canlı tespiti ve tahliyesi |
| **Coğrafi Bilgi Sistemleri** | Geographic Information Systems | `CBS / GIS` | Tehlike haritalama, enkaz yoğunluğu ve tahliye rotası analizi |
| **İş Sürekliliği Yönetimi** | Business Continuity Management | `BCM / ISO 22301` | Kritik hizmetlerin kesinti sonrası belirlenen hedef sürede (`RTO`) sürdürülmesi |
| **İnsani Yardım Lojistiği** | Humanitarian Logistics | `VRP / Pre-positioning` | Afetzedelere su, gıda, çadır ve tıbbi malzemenin stokastik zaman-kritik ulaştırılması |

---

## 3. Afet Büyüklük Ölçekleri ve Müdahale Kodları

- **Deprem Ölçekleri:** Moment Büyüklüğü ($M_w$, logaritmik enerji ölçeği; her $+1.0$ artış $\approx 31.6\times$ enerji demektir) ve Mercalli/EMS-98 **Şiddet Ölçeği** (yerel yapısal hasar ve hissedilme derecesi).
- **Acil Durum İletişim Protokolleri:** `CAP` (*Common Alerting Protocol*, OASIS XML), `TETRA / DMR` telsiz ağları, `MESH / LoRaWAN` altyapısız geçici haberleşme ağları.
- **Triage (Önceliklendirme) Renk Kodları:** Kırmızı (Acil/Hayati), Sarı (Geciktirilebilir), Yeşil (Ayakta/Hafif), Siyah (Yaşam belirtisi yok).

---

## 4. Kriz ve Teknik Doküman Okuma Stratejisi

1. **Olay-Kapasite Ayrımı:** Raporlardaki *tehlike şiddeti* ile *yerel müdahale kapasitesi* arasındaki açığı (kapasite boşluğu) ilk adımda tespit edin.
2. **Zaman Çizelgesi Çıkarma:** İlk "Altın 72 Saat" içindeki darboğazları (haberleşme çökmesi, yol kapanması, soğuk zincir) kronolojik sıralayın.
3. **Standart Eşleme:** Her müdahale adımını TAMP çalışma grupları (26 Ana Çözüm Ortağı) veya ICS birimleriyle eşleyin.

---

## 5. Kademe 01'e Geçiş Önkoşul Kontrol Listesi

- [ ] Tehlike (*hazard*) ile afet (*disaster*) arasındaki kavramsal farkı risk formülü üzerinden açıklayabiliyorum.
- [ ] Bütünleşik Afet Yönetimi'nin 4 ana evresini ve her evredeki somut teknolojileri sıralayabiliyorum.
- [ ] Depremde $P$-dalgası ile $S$-dalgası arasındaki hız ve yıkıcılık farkını biliyorum.
- [ ] Temel olasılık, Poisson dağılımı ve harita koordinat sistemleri (WGS84 / UTM) hakkında temel fikrim var.
- [ ] Uluslararası UNDRR, FEMA ve Sphere insani yardım raporlarını okuyabiliyorum.

---

## 6. Önerilen Hazırlık Kaynakları

- **AFAD**, *Türkiye Afet Müdahale Planı (TAMP)* & *Açıklamalı Afet Yönetimi Terimleri Sözlüğü*.
- **UNDRR**, *Sendai Framework for Disaster Risk Reduction 2015–2030*.
- **George D. Haddow, Jane A. Bullock, Damon P. Coppola**, *Introduction to Emergency Management* (Butterworth-Heinemann).
