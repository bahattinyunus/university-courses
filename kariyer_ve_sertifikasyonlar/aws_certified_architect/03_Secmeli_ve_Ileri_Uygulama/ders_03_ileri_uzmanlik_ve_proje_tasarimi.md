[← Kademe](./README.md) · [📚 Bölüm](../README.md) · [🌌 UAOS Ana Sayfa](../../../readme.md)

# ⚙️ Terraform/CDK ile Kod Olarak Altyapı, FinOps ve Kaos Mühendisliği

### *AWS Certified Architect · Kademe 03 Ders ve Uygulama Modülü*

> *“Tekrarlanamayan bir bulut altyapısı teknik borçtur; kaos altında test edilmemiş bir yüksek erişilebilirlik diyagramı ise yalnızca iyi niyettir.”* — **Kaos Mühendisliği İlkesi**

---

## 1. İleri Uzmanlaşma Odakları

| Uzmanlaşma Alanı | Problem Uzayı | Teknoloji Yığını | Beklenen Çıktı |
| :--- | :--- | :--- | :--- |
| **IaC & Multi-Account Governance** | AWS Organizations, Control Tower, SCP ve modüler altyapı | `Terraform / OpenTofu`, `AWS CDK` | Tekrarlanabilir çoklu ortam Landing Zone |
| **Kaos Mühendisliği & Dayanıklılık** | Üretim benzeri ortamda AZ çöküşü, gecikme ve paket kaybı enjeksiyonu | `AWS Fault Injection Service (FIS)`, `Gremlin` | Otomatik GameDay dayanıklılık raporu |
| **FinOps & Maliyet Mimarisi** | Savings Plans, Spot orkestrasyonu, S3 Intelligent-Tiering ve Graviton (ARM64) | `AWS Cost Explorer`, `Compute Optimizer`, `Karpenter` | %35+ maliyet düşüşlü optimizasyon planı |
| **Yüksek Ölçekli Serverless & EDA** | Step Functions orkestrasyonu, Idempotency ve EventBridge Pipes | `Lambda`, `Step Functions`, `DynamoDB` | Hata toleranslı Saga işlem akışı |

---

## 2. Açık Kaynak ve Bulut Araç Yığını

- **IaC & Politika-as-Code:** `Terraform / OpenTofu`, `AWS CDK (Python/TypeScript)`, `Checkov`, `tfsec`, `OPA`
- **Gözlemlenebilirlik:** `CloudWatch`, `AWS X-Ray`, `OpenTelemetry`, `Prometheus + Grafana`
- **Yerel Emülasyon:** `LocalStack` (Offline S3, SQS, DynamoDB, Lambda geliştirme testi)

---

## 3. Bitirme Projesi: Multi-Region Active-Active Sunucusuz API ve Kaos Test Hattı

Öğrenci; tamamen kod olarak tanımlanmış (`Terraform` veya `AWS CDK`), iki bölge arasında çalışan, idempotent ve otomatik arıza enjeksiyonuyla sınanmış bir mimari kurar:

```mermaid
flowchart LR
    IAC["Terraform / AWS CDK\n(Checkov Güvenlik Taraması)"] --> DEPLOY["Multi-Region Stack\n(API GW + Lambda + DynamoDB Global)"]
    DEPLOY --> OBS["OpenTelemetry + CloudWatch\n(SLI/SLO Alarmları)"]
    DEPLOY --> FIS["AWS Fault Injection Service\n(Bölge/AZ Arıza Simülasyonu)"]
    FIS --> VERIFY["Otomatik RPO/RTO Doğrulama\n(Failover < 30s & 0 Veri Kaybı)"]
```

### Değerlendirme Rubriği
1. **Güvenlik Taraması:** `Checkov` / `tfsec` taramasında sıfır kritik bulgu (KMS şifreleme açık, S3 Public Access Block etkin, wildcard `*` IAM politikası yok).
2. **Idempotency & Saga:** Yinelenen API çağrılarında DynamoDB koşullu yazma (*ConditionExpression*) ile çift kayıt oluşmamalıdır.
3. **Maliyet Farkındalığı:** Graviton2/3 ARM64 kullanımı ve gereksiz NAT Gateway trafiğinin endpoint'lerle elimine edilmesi.
