[← Fakülte Ana Sayfası](../README.md) · [🌌 UAOS Ana Sayfa](../../readme.md) · [🗂️ Müfredat İndeksi](../../SUMMARY.md)

# ☁️ AWS Certified Architect (Bulut Çözüm Mimarisi)

> *“Her şey her an bozulur; bu yüzden mimari, hatayı önlemeyi değil, hata altında kesintisiz ve güvenli çalışmayı tasarlamaktır.”* — **Werner Vogels**

**AWS Certified Architect**, küresel ölçekli dağıtık bulut altyapılarını Amazon Web Services (AWS) ekosistemi üzerinde yüksek erişilebilirlik, sıfır-güven güvenliği, operasyonel mükemmeliyet ve maliyet (FinOps) optimizasyonu ilkeleriyle tasarlama disiplinidir. UAOS çatısı altında bu program; SAA-C03 ve SAP-C02 sertifikasyon standartlarını çok bölgeli (multi-region) aktif-aktif topolojiler, hücresel izolasyon (cell-based architecture) ve kaos mühendisliğiyle derinleştirir.

---

## 🏛️ Epistemik Çekirdek ve Bulut Tasarım İlkeleri

- **Hata İzolasyonu ve Hücresel Dayanıklılık:** Tekil hata noktalarını (SPOF) ortadan kaldırmak için çoklu Erişilebilirlik Alanı (Multi-AZ), çok bölgeli (Multi-Region) ve bölme duvarlı (bulkhead / cell-based) topolojiler kurmak.
- **Kod Olarak Altyapı ve Değişmezlik:** Tüm ağ, kimlik (IAM) ve hesaplama kaynaklarını elle yapılandırmak yerine Terraform/AWS CDK ile sürümlenebilir, denetlenebilir ve tekrarlanabilir biçimde tanımlamak.
- **Well-Architected Dengeleme:** Operasyonel mükemmeliyet, güvenlik, güvenilirlik, performans verimliliği, maliyet optimizasyonu ve sürdürülebilirlik arasındaki ödünleşimleri RPO/RTO ve kuyruk gecikmesi (p99) metrikleriyle yönetmek.

---

## 📂 7 Katmanlı Çekirdek Müfredat Mimarisi

| Katman | Çekirdek Konular | Hedeflenen Yetkinlik | Çıktı / Teslimat |
| :--- | :--- | :--- | :--- |
| [00 — Akademik Hazırlık ve Dil](00_Akademik_Hazirlik_ve_Dil/) | Linux/Bash ve Ağ Temelleri, AWS CLI v2, Git İş Akışı, Bulut Terminolojisi | Güvenli kök/IAM başlangıç hesabı kurma ve AWS belgelerini etkin okuma | Hesap sertleştirme (IAM/MFA) & CLI kurulum notu |
| [01 — Temel Bilimler ve Giriş](01_Temel_Bilimler_ve_Giris/) | Sanallaştırma (Nitro), TCP/IP ve Alt Ağlar (CIDR), IAM Politika Mantığı, S3/EC2 | VPC alt ağ tasarımı, en az ayrıcalık (least-privilege) IAM politikası yazma | Çok katmanlı VPC şeması & IAM JSON politika seti |
| [02 — Alan Dersleri](02_Alan_Dersleri/) | VPC/Transit Gateway, Serverless (Lambda/EventBridge), RDS/DynamoDB, CloudFront | Olay güdümlü, sunucusuz ve ilişkisel/NoSQL veri katmanlarını ölçeklendirme | Sunucusuz REST/olay boru hattı & DynamoDB tek-tablo |
| [03 — Seçmeli ve İleri Uygulama](03_Secmeli_ve_Ileri_Uygulama/) | EKS/ECS Konteyner Orkestrasyonu, Terraform & AWS CDK, FinOps, Zero-Trust KMS/WAF | Kurumsal çoklu hesap (AWS Organizations/Control Tower) ve IaC otomasyonu kurma | Terraform/CDK ile çok katmanlı üretim ortamı |
| [04 — Araştırma ve Bitirme](04_Arastirma_ve_Bitirme/) | Aktif-Aktif Çok Bölgeli Mimari, Quorum Tutarlılığı, Hücresel İzolasyon, Kaos | RPO/RTO Markov modelleriyle dayanıklılık ölçme ve etki alanı (blast radius) azaltma | Monograf & Chaos/FIS çok bölgeli failover testi |
| [05 — Lisansüstü ve Akademik Kariyer](05_Lisansustu_ve_Akademik_Kariyer/) | Dağıtık Bulut Araştırmaları (SOSP/NSDI), Kuyruk Gecikmesi (Tail Latency) Analizi | Küresel bulut sistemlerinde tutarlılık–gecikme ödünleşimlerini deneysel olarak sınama | Hedged requests kıyaslama raporu & mimari tez |
| [06 — Sertifikasyon ve Endüstriyel Standartlar](06_Sertifikasyon_ve_Endustriyel_Standartlar/) | AWS SAA-C03 & SAP-C02 Sınav Alanları, AWS Well-Architected Framework, SOC2/ISO 27001 | Mimari inceleme (WAFR) yürütme ve profesyonel sertifikasyon senaryolarını çözme | Well-Architected denetim raporu & deneme çözümü |

---

## 🧭 Kademeli Yetkinlik ve Mimari Yol Haritası

1. **Aşama 1 — Ağ, Kimlik ve Çekirdek Servisler (`00–01`):** CIDR planlaması, rota tabloları, Security Group/NACL katmanları ve IAM değerlendirme mantığının (Explicit Deny vs Allow) kavranması.
2. **Aşama 2 — Elastik ve Olay Güdümlü Mimari (`02`):** Auto Scaling, ALB/NLB yük dengeleme, SQS/SNS/EventBridge ayrıştırması (decoupling) ve S3/RDS/DynamoDB veri modellemesi.
3. **Aşama 3 — Kurumsal IaC, Çok Bölgeli Yapı ve Kaos (`03–04`):** AWS CDK/Terraform ile altyapı otomasyonu, Route 53 failover, hücresel izolasyon ve AWS Fault Injection Service (FIS) deneyleri.
4. **Aşama 4 — Well-Architected ve Sertifikasyon Ustalığı (`05–06`):** Hibrit bağlantılar (Direct Connect/Transit Gateway), büyük ölçekli göç stratejileri (7Rs) ve SAA-C03 / SAP-C02 yeterliliği.

---

## 🔬 Öne Çıkan Araştırma Monografı

> [!TIP]
> **Ana Araştırma Raporu:** [☁️ Çok Bölgeli Bulut Mimarisi, Dağıtık Konsensüs ve Kaos Mühendisliği](./04_Arastirma_ve_Bitirme/arastirma_cok_bolgeli_bulut_mimarisi_ve_kaos_muhendisligi.md)
>
> Aktif-aktif çok bölgeli topolojileri, RPO/RTO Markov erişilebilirlik modellerini, quorum kesişim koşulunu ($R + W > N$), hücresel etki alanı (blast radius) indirgemesini ve kaos mühendisliği doğrulamasını inceler.

---

## 📚 Kanonik Kaynaklar ve Bulut Mühendisliği Araç Yığını

### Temel Ders Kitapları ve Başvuru Eserleri
- **AWS Well-Architected Framework & Builders' Library** — *Amazon Web Services*: Hücresel mimari, shuffle sharding, geri çekilme/titreme (backoff & jitter) ve dayanıklılık ilkeleri.
- **Martin Kleppmann** — *Designing Data-Intensive Applications*: Replikasyon, bölümleme, quorum tutarlılığı ve olay akışı temelleri.
- **Casey Rosenthal & Nora Jones** — *Chaos Engineering: System Resiliency in Practice*: Kontrollü hata enjeksiyonu ve kararlı durum (steady-state) hipotezleri.
- **Yevgeniy Brikman** — *Terraform: Up & Running*: Kod olarak altyapı, durum yönetimi ve modüler bulut dağıtımı.
- **Alex DeBrie** — *The DynamoDB Book*: Yüksek ölçekli NoSQL tek-tablo tasarımı ve erişim deseni modelleme.
- **Mark Richards & Neal Ford** — *Fundamentals of Software Architecture*: Mimari özellikler, ayrıştırma ve servis sınırları.

### Açık Kaynak ve Bulut Araç Yığını
- **IaC & Yerel Emülasyon:** `Terraform / OpenTofu`, `AWS CDK`, `LocalStack`, `AWS SAM`
- **Gözlemlenebilirlik & Kaos:** `OpenTelemetry`, `Prometheus / Grafana`, `AWS FIS (konsept)`, `Chaos Mesh`, `k6 / Locust`
- **Güvenlik & Maliyet:** `Checkov / tfsec`, `IAM Access Analyzer`, `Infracost`, `aws-nuke`

---

## 🎯 İleri Uzmanlaşma Odakları (Specialization Tracks)

| Odak Alanı | Çekirdek Problem Uzayı | Hedeflenen Başyapıt Çıktısı |
| :--- | :--- | :--- |
| **Çok Bölgeli Aktif-Aktif Mimari** | Küresel yönlendirme, veri çakışması ve RPO/RTO hedefleri | DynamoDB Global Tables + Route 53 failover IaC şablonu |
| **Sunucusuz ve Olay Güdümlü Sistemler** | İdempotency, geri basınç (backpressure) ve soğuk başlatma | EventBridge + SQS DLQ + Step Functions iş akışı |
| **Bulut Güvenliği ve Zero-Trust** | KMS zarf şifreleme, VPC uç noktaları ve IAM sınırları | Çoklu hesap SCP ve otomatik uyumluluk denetim hattı |
| **FinOps ve Sürdürülebilir Bulut** | Graviton/Spot optimizasyonu, veri transfer maliyeti ve sağ-ölçekleme | Infracost + otomatik kaynak yaşam döngüsü politikası |

---

## 🌉 Disiplinlerarası UAOS Köprüleri

- [💻 Bilgisayar Mühendisliği](../../meta_muhendislik/bilgisayar_muhendisligi/README.md) — İşletim sistemleri, sanallaştırma ve dağıtık konsensüs kuramı
- [🛡️ Siber Güvenlik Mühendisliği](../../meta_muhendislik/siber_guvenlik_muhendisligi/README.md) — Kriptografik anahtar yönetimi, sıfır-güven ağları ve tehdit modelleme
- [📊 Yönetim Bilişim Sistemleri](../../sosyal_ve_beseri_bilimler/yonetim_bilisim_sistemleri/README.md) — Kurumsal BT yönetişimi, dijital dönüşüm ve bulut ekonomisi

---

> [!NOTE]
> Bu bölüm altına yeni bir ders veya çalışma notu eklerken kök dizindeki [templates/COURSE_TEMPLATE.md](../../templates/COURSE_TEMPLATE.md) şablonunu kopyalayıp ilgili katman klasörüne yerleştirin.
