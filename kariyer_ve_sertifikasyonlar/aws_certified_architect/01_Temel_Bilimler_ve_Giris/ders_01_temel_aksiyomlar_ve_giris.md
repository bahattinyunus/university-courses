[← Kademe](./README.md) · [📚 Bölüm](../README.md) · [🌌 UAOS Ana Sayfa](../../../readme.md)

# 🔐 VPC Ağ Mimarisi, IAM Güvenlik Aksiyomları ve Dağıtık Güvenilirlik

### *AWS Certified Architect · Kademe 01 Ders ve Uygulama Modülü*

> *“Bulutta güvenlik, çevre duvarı örmekle değil; her kimliğin, her paketin ve her API çağrısının en az ayrıcalıkla doğrulanmasıyla kurulur.”* — **AWS Zero-Trust İlkesi**

---

## 🎯 Modülün Amacı

Kademe 01; AWS ağ topolojisinin temel taşlarını (`VPC`, alt ağlar, yönlendirme tabloları, Security Group vs NACL), IAM politika değerlendirme cebirini ve çoklu AZ yüksek erişilebilirlik ilkelerini aksiyomatik olarak kurar.

---

## ⚖️ Bulut Mimarisi Aksiyomları

### 1. IAM Politika Değerlendirme Mantığı (En Az Ayrıcalık Cebiri)
Bir AWS API isteğinin izin kararı şu deterministik mantık kapısından geçer:

$$\text{İzin} = \left(\bigvee_{p \in \text{Allow}} p\right) \;\land\; \neg \left(\bigvee_{d \in \text{Deny}} d\right) \;\land\; \text{SCP}_{\text{Org}} \;\land\; \text{PermissionBoundary}$$

Herhangi bir katmanda tek bir açık `Deny` bulunması, tüm `Allow` ifadelerini geçersiz kılar.

### 2. Durum Bilgili (Stateful) vs. Durumsuz (Stateless) Ağ Güvenliği
- **Security Group (EC2/ENI düzeyi):** Durum bilgilidir; gelen trafiğe izin verdiğinizde dönüş trafiği otomatik açılır. Yalnızca `Allow` kuralı içerir.
- **Network ACL (Subnet düzeyi):** Durumsuzdur; hem gelen (*inbound*) hem giden (*outbound*) kuralları geçici portlar (`1024–65535`) dahil açıkça yazılmalıdır. Sıra numarasına göre ilk eşleşen kural uygulanır.

### 3. Çoklu AZ Güvenli 3-Katmanlı VPC Referans Topolojisi

```mermaid
flowchart TB
    INET["İnternet / Edge\n(Route 53 + CloudFront + WAF)"] --> IGW["Internet Gateway"]
    IGW --> PUB["Public Subnets (AZ-a & AZ-b)\nALB + NAT Gateway"]
    PUB --> APP["Private App Subnets (AZ-a & AZ-b)\nECS Fargate / EC2 ASG"]
    APP --> DB["Isolated Data Subnets (AZ-a & AZ-b)\nAmazon Aurora Multi-AZ / ElastiCache"]
    APP -.->|"VPC Gateway / Interface Endpoint\n(İnternete Çıkmadan)"| S3["Amazon S3 & KMS & Secrets Manager"]
```

---

## 🔬 Çözümlü Mimari Uygulama: CIDR Alt Ağ Planlama ve SLA Hesabı

**Senaryo:** Kurumsal bir uygulama için `10.20.0.0/16` (65,536 IP) VPC bloğu ayrılmıştır. Uygulama 3 Erişilebilirlik Alanında (`eu-central-1a/b/c`) Public, Private-App ve Private-Data katmanlarına bölünecektir.
1. **Alt Ağ Tasarımı:**
   - AWS her alt ağda **5 IP adresini rezerve eder** (`.0` ağ, `.1` VPC router, `.2` DNS, `.3` gelecek kullanım, `.255` broadcast).
   - Her `/24` alt ağda $256 - 5 = 251$ kullanılabilir IP vardır.
   - Public (AZ a/b/c): `10.20.0.0/24`, `10.20.1.0/24`, `10.20.2.0/24`
   - Private App (AZ a/b/c): `10.20.10.0/24`, `10.20.11.0/24`, `10.20.12.0/24`
   - Isolated Data (AZ a/b/c): `10.20.20.0/24`, `10.20.21.0/24`, `10.20.22.0/24`
2. **Maliyet & Güvenlik İyileştirmesi:** Private App katmanından S3 ve DynamoDB trafiğini NAT Gateway üzerinden geçirmek GB başına veri işleme maliyeti doğurur. Ücretsiz **Gateway VPC Endpoint** tanımlayarak hem trafik maliyetini sıfırlar hem de trafiği AWS omurgası içinde tutarsınız.

---

## 📚 Temel Kaynaklar

- **AWS**, *Amazon VPC User Guide* & *AWS Security Best Practices Whitepaper*.
- **Amazon Builders' Library**, *Avoiding Fallback in Distributed Systems* & *Static Stability Using Availability Zones*.
