[← Kademe](./README.md) · [📚 Bölüm](../README.md) · [🌌 UAOS Ana Sayfa](../../../readme.md)

# 🏅 Siber Güvenlikte Endüstriyel Standartlar ve Küresel Sertifikasyon Rehberi

### *Siber Güvenlik Mühendisliği · Kademe 06 Ders ve Uygulama Modülü*

> *“Standartlar ve sertifikasyonlar güvenlik için tavan değil; kurumsal güvenilirliğin asgari tabanıdır.”* — **ISO/IEC 27001 Uygulama Rehberi**

---

## 1. Küresel Güvenlik Standartları ve Uyumluluk Çerçeveleri

Siber güvenlik mühendisleri teknik kontrolleri kurumsal risk diliyle eşleştirmek için aşağıdaki uluslararası çerçeveleri kullanır:

| Standart / Çerçeve | Kurum | Odak Alanı ve Mühendislik Karşılığı |
| :--- | :--- | :--- |
| **ISO/IEC 27001:2022** | ISO / IEC | Bilgi Güvenliği Yönetim Sistemi (BGYS) ve Ek-A teknik/idari kontrolleri |
| **NIST CSF 2.0** | NIST (ABD) | *Govern, Identify, Protect, Detect, Respond, Recover* güvenlik olgunluk modeli |
| **NIST SP 800-53 / 800-207** | NIST (ABD) | Kapsamlı güvenlik kontrol kataloğu ve Sıfır Güven Mimarisi rehberi |
| **OWASP ASVS & SAMM** | OWASP | Uygulama güvenliği doğrulama standardı ve güvenli yazılım olgunluk modeli |
| **PCI-DSS v4.0 / KVKK / DORA** | Sektörel / Yasal | Ödeme sistemleri, kişisel veri güvenliği ve finansal operasyonel dayanıklılık |

---

## 2. Küresel Endüstriyel Sertifikasyon Haritası

| Sertifika | Sağlayıcı | Seviye | Odak ve Sınav Formatı |
| :--- | :--- | :---: | :--- |
| **CompTIA Security+** | CompTIA | Giriş–Orta | Temel ağ/sistem güvenliği, tehditler ve risk yönetimi (çoktan seçmeli + PBQ) |
| **OSCP (OffSec Certified Professional)** | OffSec | İleri (Ofansif) | 24 saatlik canlı laboratuvar sızma testi + 24 saatlik profesyonel raporlama |
| **BTL1 / BTL2 veya CCD** | Security Blue Team / CyberDefenders | Orta–İleri (Defansif) | Uygulamalı SIEM analizi, adli bilişim (DFIR) ve tehdit avcılığı |
| **CISSP** | ISC2 | İleri (Mimari/Yönetim) | 8 güvenlik alanında kurumsal mimari, yönetişim ve risk mühendisliği |
| **CKS (Certified Kubernetes Security Specialist)** | CNCF | İleri (Bulut) | Uygulamalı Kubernetes küme sertleştirme, tedarik zinciri ve çalışma zamanı güvenliği |

---

## 3. Örnek Sınav Planı (Exam Blueprint — CISSP / Uygulamalı Güvenlik)

Kurumsal güvenlik mimarisi ve operasyonları kapsayan ileri düzey sınavların ağırlık dağılımı:

1. **Güvenlik ve Risk Yönetimi (%16):** Yönetişim, uyumluluk, tehdit modelleme, iş sürekliliği.
2. **Güvenlik Mimarisi ve Mühendisliği (%13):** Kriptografi, güvenli tasarım ilkeleri, sistem izolasyonu.
3. **İletişim ve Ağ Güvenliği (%13):** Güvenli protokoller, segmentasyon, Sıfır Güven ağları.
4. **Kimlik ve Erişim Yönetimi (%13):** IAM, federasyon (SAML/OIDC), ayrıcalıklı erişim yönetimi (PAM).
5. **Güvenlik Operasyonları ve Yazılım Güvenliği (%45):** Değerlendirme/test, olay müdahalesi, güvenli SDLC ve DevSecOps.

---

## 4. Endüstriyel Güvenlik Portföyü Kontrol Listesi

- [ ] **Mimari ve Kod Olarak Güvenlik Deposu:** En az bir Sertleştirilmiş Bulut / Kubernetes veya Sıfır Güven referans mimarisi (Terraform + OPA + CI güvenlik kapıları).
- [ ] **Tespit Mühendisliği Koleksiyonu:** MITRE ATT&CK ile eşleştirilmiş özgün Sigma / YARA kuralları ve test senaryoları.
- [ ] **Teknik Analiz Yazıları (Write-ups):** Yasal CTF çözümleri, açık kaynak CVE yama analizleri veya tehdit modelleme vaka incelemeleri.
- [ ] **Sorumlu Bildirim / Açık Kaynak Katkısı:** Güvenlik araçlarına yapılan PR'lar veya belgelenmiş koordineli zafiyet bildirimleri.

---

## 5. Kariyer İlerleme Basamakları

| Rol Kademesi | Deneyim Aralığı | Temel Sorumluluk ve Etki Alanı |
| :--- | :---: | :--- |
| **SOC Analyst / Junior Security Engineer** | 0–2 Yıl | Alarm triyajı, zafiyet tarama doğrulaması, temel olay müdahalesi |
| **Security / AppSec / Detection Engineer** | 2–5 Yıl | DevSecOps entegrasyonu, tespit kuralları, tehdit modelleme ve sızma testi |
| **Senior Security Architect / Lead** | 5–8 Yıl | Sıfır Güven tasarımı, kritik olay liderliği, kurumsal güvenlik standartları |
| **Principal Security Architect / CISO** | 8+ Yıl | Kurum geneli siber dayanıklılık stratejisi, yönetim kurulu risk raporlaması |
