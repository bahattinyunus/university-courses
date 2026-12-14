[← Kademe](./README.md) · [📚 Bölüm](../README.md) · [🌌 UAOS Ana Sayfa](../../../readme.md)

# ☁️ AWS Bulut Terminolojisi, Well-Architected Dili ve Hazırlık

### *AWS Certified Architect · Kademe 00 Ders ve Uygulama Modülü*

> *“Bulutta her şey her an arızalanabilir; iyi bir mimar arızaların olmayacağını değil, arıza olduğunda sistemin zarifçe ayakta kalacağını tasarlar.”* — **Werner Vogels (Amazon CTO)**

---

## 1. Modülün Amacı ve Kapsamı

Bu hazırlık modülü; Amazon Web Services (AWS) bulut ekosistemine ve kurumsal dağıtık sistem mimarisine geçmeden önce **AWS çekirdek servis terminolojisini**, **Paylaşımlı Sorumluluk Modelini**, **Global Altyapı hiyerarşisini** (Region, Availability Zone, Edge Location) ve **AWS Well-Architected Framework** sözlüğünü kazandırır.

---

## 2. Çekirdek AWS ve Bulut Mimarisi Terminolojisi (TR / EN Sözlük)

| Türkçe Terim | İngilizce Karşılık | AWS Servisi / Kısaltma | Kavramsal Açıklama |
| :--- | :--- | :--- | :--- |
| **Bölge ve Erişilebilirlik Alanı** | Region & Availability Zone | `Region / AZ` | Coğrafi küme içinde düşük gecikmeli, birbirinden izole veri merkezi grupları |
| **Sanal Özel Bulut** | Virtual Private Cloud | `Amazon VPC` | Müşteriye özel izole sanal ağ, alt ağ (subnet), yönlendirme ve güvenlik katmanı |
| **Kimlik ve Erişim Yönetimi** | Identity & Access Management | `AWS IAM` | En az ayrıcalık ilkesiyle rol, politika ve geçici kimlik bilgisi denetimi |
| **Kurtarma Noktası Hedefi** | Recovery Point Objective | `RPO` | Felaket anında tolere edilebilen maksimum veri kaybı süresi |
| **Kurtarma Süresi Hedefi** | Recovery Time Objective | `RTO` | Kesinti sonrasında sistemin tekrar çalışır hale gelmesi için izin verilen azami süre |
| **Yatay / Dikey Ölçekleme** | Auto Scaling (Horizontal) | `ASG / Karpenter` | Yük altında örnek/konteyner sayısını otomatik artırıp azaltma |
| **Nesne Depolama** | Object Storage | `Amazon S3` | %99.999999999 (11 dokuz) dayanıklılığa sahip sunucusuz nesne deposu |
| **Sunucusuz Hesaplama** | Serverless Compute | `AWS Lambda / Fargate` | Sunucu yönetimi olmadan olay-güdümlü veya konteyner bazlı çalışma |
| **İçerik Dağıtım Ağı** | Content Delivery Network | `Amazon CloudFront` | Uç noktalarda (Edge) önbellekleme ve TLS sonlandırma ile düşük gecikme |
| **Kod Olarak Altyapı** | Infrastructure as Code | `Terraform / AWS CDK` | Bulut kaynaklarını tekrarlanabilir ve sürüm kontrollü kodla tanımlama |
| **Hücresel İzolasyon** | Cell-Based Architecture | `Blast Radius Control` | Hataların tüm sisteme yayılmasını önlemek için bağımsız bölmeler kurma |
| **Paylaşımlı Sorumluluk** | Shared Responsibility Model | `Security OF vs IN Cloud` | AWS'in altyapıyı (*OF*), müşterinin veri/IAM/ağ ayarlarını (*IN*) koruması |

---

## 3. SLA Matematiği, CIDR Notasyonu ve Well-Architected 6 Sütun

- **Seri ve Paralel Kullanılabilirlik:** İki bağımsız bileşen paralel (aktif-aktif) çalıştığında her birinin erişilebilirliği $A = 0.999$ ise bileşik erişilebilirlik:

$$A_{\text{paralel}} = 1 - (1 - A_1)(1 - A_2) = 1 - (0.001)^2 = 0.999999 \quad (\%99.9999)$$

- **Well-Architected 6 Sütun:** 1) Operasyonel Mükemmellik, 2) Güvenlik, 3) Güvenilirlik, 4) Performans Verimliliği, 5) Maliyet Optimizasyonu, 6) Sürdürülebilirlik.

---

## 4. AWS Mimari Dokümantasyonu Okuma Stratejisi

1. **Sınır ve Kapsam Belirleme:** Her AWS servisinin *Global* (IAM, Route 53, CloudFront), *Bölgesel* (S3, DynamoDB, Lambda) yoksa *AZ-bazlı* (EC2, EBS, RDS tekil örnek) mı olduğunu ilk anda işaretleyin.
2. **Sınırlamalar (Quotas) ve Maliyet Modeli:** Sadece özelliğe değil; veri transferi (egress), IOPS ve API istek ücretlendirmesine dikkat edin.
3. **Veri Yolu vs. Kontrol Yolu:** Bir mimari diyagramda yüksek erişilebilirlik için veri yolunun (*data plane*) kontrol yolundan (*control plane*) bağımsız ayakta kalabildiğini doğrulayın.

---

## 5. Kademe 01'e Geçiş Önkoşul Kontrol Listesi

- [ ] `CIDR` alt ağ maskelemesini (ör. `/16`, `/24`, `/28` bloklarındaki kullanılabilir IP sayısını) hesaplayabiliyorum.
- [ ] DNS kayıt türlerini (`A`, `AAAA`, `CNAME`, `Route 53 Alias`) ve HTTP/TLS el sıkışma akışını açıklayabiliyorum.
- [ ] AWS Paylaşımlı Sorumluluk Modeli'nde IaaS (EC2), PaaS (RDS) ve SaaS/Serverless (S3/Lambda) farkını biliyorum.
- [ ] IAM politika değerlendirme mantığında *Explicit Deny > Explicit Allow > Implicit Deny* sırasını uygulayabiliyorum.
- [ ] AWS resmi teknik incelemelerini (*Whitepapers*) ve mimari blog yazılarını okuyabiliyorum.

---

## 6. Önerilen Hazırlık Kaynakları

- **AWS Documentation**, *AWS Well-Architected Framework* (Resmi Teknik İnceleme).
- **Adrian Cantrill / Stéphane Maarek**, *AWS Solutions Architect Associate Mimari Kılavuzları*.
- **Michael Wittig & Andreas Wittig**, *Amazon Web Services in Action* (Manning).
