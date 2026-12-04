[← Kademe](./README.md) · [📚 Bölüm](../README.md) · [🌌 UAOS Ana Sayfa](../../../readme.md)

# 🏆 Endüstriyel Standartlar, Kalite Güvencesi ve Sertifikasyon Rehberi
### *Yazılım Mühendisliği · Kademe 06 Ders ve Uygulama Modülü*

> *“Ölçemediğiniz şeyi yönetemezsiniz; ancak yalnızca kolay ölçülebilir olanı yönetirseniz asıl önemli olanı bozarsınız.”* — **W. Edwards Deming** (uyarlama)

Bu modül, yazılım mühendisliği birikimini uluslararası kalite ve emniyet standartlarına (ISO/IEC 25010, DO-178C, IEEE 1012), küresel sertifikasyon programlarına (ISTQB, iSAQB, AWS/CNCF) ve yüksek performanslı mühendislik organizasyonlarının teslimat metriklerine (DORA, SLO) dönüştürür.

---

## 1. Küresel Standartlar ve Sertifikasyon Matrisi

| Kategori | Standart / Sertifikasyon | Kurum | Kapsam ve Endüstriyel Değer |
| :--- | :--- | :--- | :--- |
| **Yazılım Kalite Modeli** | **ISO/IEC 25010 (SQuaRE)** | ISO / IEC | İşlevsel uygunluk, güvenilirlik, güvenlik, sürdürülebilirlik ve taşınabilirlik kalite nitelikleri. |
| **Yaşam Döngüsü Süreçleri** | **ISO/IEC/IEEE 12207** | ISO / IEC / IEEE | Yazılım geliştirme, bakım, doğrulama ve yapılandırma yönetimi için küresel süreç standardı. |
| **Emniyet-Kritik Yazılım** | **DO-178C / IEC 61508 / ISO 26262** | RTCA / IEC / ISO | Havacılık (DAL A–E), endüstriyel otomasyon ve otomotivde fonksiyonel emniyet ve izlenebilirlik. |
| **Yazılım Mimarisi** | **iSAQB CPSA-F / CPSA-A** | iSAQB | Mimari tasarım, kalite gereksinimleri, dokümantasyon (arc42) ve teknik borç yönetimi. |
| **Test ve Kalite Güvencesi** | **ISTQB CTFL / CTAL-TA** | ISTQB | Risk tabanlı test tasarımı, kara/beyaz kutu teknikleri, test otomasyonu ve kalite yönetimi. |
| **Bulut & DevOps Teslimat** | **AWS DevOps Engineer / CKA** | AWS / CNCF | Sürekli teslimat hatları, kod olarak altyapı, gözlemlenebilirlik ve Kubernetes operasyonları. |
| **Uygulama Güvenliği** | **OWASP ASVS & CSSLP** | OWASP / ISC2 | Güvenli yazılım geliştirme yaşam döngüsü (SSDLC), tehdit modelleme ve zafiyet doğrulama. |
| **Mühendislik Metrikleri** | **DORA & SRE SLI/SLO/Error Budget** | Google / DORA | Dağıtım sıklığı, değişiklik teslim süresi, değişiklik hata oranı ve ortalama kurtarma süresi. |

---

## 2. Örnek Sertifikasyon Sınav Planı (iSAQB CPSA-F + ISTQB CTFL Odaklı)

1. **Mimari Kavramlar ve Kalite Nitelikleri (%30):** İşlevsel olmayan gereksinimlerin (NFR) senaryolaştırılması, ISO/IEC 25010 ödünleşim analizi ve arc42/C4 dokümantasyon standartları.
2. **Tasarım, Ayrıştırma ve Evrim (%25):** Alan güdümlü sınırlar, bağımlılık yönetimi, çapraz kesen ilgiler (logging, auth, caching) ve mimari uygunluk fonksiyonları.
3. **Test Stratejisi ve Doğrulama (%25):** Eşdeğerlik sınıfları, sınır değer analizi, karar tabloları, sözleşme ve özellik tabanlı test tasarımı.
4. **Güvenli Teslimat ve Operasyonel Olgunluk (%20):** OWASP ASVS doğrulama seviyeleri, SBOM/SLSA tedarik zinciri bütünlüğü, DORA metrikleri ve suçlamasız (blameless) olay analizi.

---

## 3. Üretim Kalitesi (Production-Grade) Portföy Kontrol Listesi

- [ ] **arc42 + ADR Mimari Dosyası:** Bir sistemin bağlamını, yapı taşlarını, çalışma zamanı senaryolarını ve en az 5 mimari kararını içeren eksiksiz teknik dokümantasyon.
- [ ] **DORA ve SLO Ölçüm Panosu:** Gerçek bir CI/CD boru hattından dağıtım sıklığı, değişiklik hata oranı ve hata bütçesi tüketimini hesaplayan otomatik pano.
- [ ] **Tehdit Modeli ve OWASP ASVS Denetimi:** STRIDE metodolojisiyle hazırlanmış tehdit modeli ve SAST/DAST/SCA taramalarının CI kapısına entegrasyonu.
- [ ] **Sözleşme ve Kaos Testi Paketi:** Servisler arası geriye dönük uyumluluğu doğrulayan sözleşme testleri ve bağımlılık arızasında zarif bozulma (graceful degradation) raporu.
- [ ] **İzlenebilirlik Matrisi (Traceability Matrix):** Gereksinim $\to$ Tasarım/ADR $\to$ Kod $\to$ Otomatik Test bağlantısını gösteren denetime hazır kayıt.

---

## 4. Yazılım Mühendisliği Kariyer Merdiveni

| Seviye | Unvan Örnekleri | Temel Sorumluluk ve Etki Alanı |
| :--- | :--- | :--- |
| **L3–L4 (Giriş / Orta)** | Yazılım Mühendisi (SWE I/II) | Özellik geliştirme, temiz kod, kapsamlı test yazımı, kod inceleme ve küçük teknik tasarımlar. |
| **L5 (Kıdemli — Senior)** | Senior Software Engineer | Servis/modül mimarisi sahipliği, teknik tasarım dokümanları (RFC), kalite standartları ve mentorluk. |
| **L6 (Staff / Architect)** | Staff SWE / Solutions Architect | Çoklu takım sınırlarında mimari uyum, evrimsel geçiş yol haritaları ve organizasyonel teknik strateji. |
| **L7+ (Principal / VP Eng)** | Principal Engineer / Chief Architect | Şirket çapında platform vizyonu, emniyet/uyumluluk yönetişimi ve uzun vadeli mühendislik kültürü. |
