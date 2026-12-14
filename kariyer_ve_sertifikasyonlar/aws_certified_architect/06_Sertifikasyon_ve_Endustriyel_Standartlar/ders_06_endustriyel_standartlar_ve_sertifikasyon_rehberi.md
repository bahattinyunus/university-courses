[← Kademe](./README.md) · [📚 Bölüm](../README.md) · [🌌 UAOS Ana Sayfa](../../../readme.md)

# 🏅 AWS Sertifikasyon Yol Haritası, Kurumsal Uyum ve Kariyer Rehberi

### *AWS Certified Architect · Kademe 06 Ders ve Uygulama Modülü*

> *“Sertifika sınavı tek başına bir varış noktası değil; mimari kararların arkasındaki ödünleşimleri (trade-off) savunabilme disiplininin belgesidir.”* — **Bulut Mimarlığı İlkesi**

---

## 🎯 Modülün Amacı

Kademe 06; AWS sertifikasyon basamaklarını (`SAA-C03` → `SAP-C02` → Uzmanlıklar), kurumsal güvenlik/uyum denetim çerçevelerini (SOC 2, ISO 27001, PCI-DSS, KVKK) ve kıdemli bulut mimarı mülakat hazırlığını tek rehberde birleştirir.

---

## 🌐 AWS Sertifikasyon Matrisi ve Sınav Mimarisi

| Sertifika Kodu | Düzey | Sınav Odağı ve Zorluk Alanları | Stratejik Hazırlık Odağı |
| :--- | :--- | :--- | :--- |
| **SAA-C03** (*Solutions Architect – Associate*) | Associate | 65 soru / 130 dk; Güvenli, dayanıklı, yüksek performanslı ve maliyet-optimize tasarımlar | VPC, IAM, S3, RDS/Aurora, DynamoDB, SQS/SNS, CloudFront |
| **SAP-C02** (*Solutions Architect – Professional*) | Professional | 75 uzun senaryo sorusu / 180 dk; Çoklu hesap, karmaşık göç (*migration*) ve hibrit ağ | Organizations/SCP, Transit Gateway, Direct Connect, DR, CI/CD |
| **SCS-C02** (*Security – Specialty*) | Specialty | Kriptografi (KMS), olay müdahalesi, tehdit tespiti ve ağ izolasyonu | KMS Key Policies, GuardDuty, Macie, CloudTrail bütünlüğü |
| **ANS-C01** (*Advanced Networking – Specialty*) | Specialty | BGP yönlendirme, hibrit DNS, DX bağlantı yedekliliği ve ağ otomasyonu | BGP AS Path, Route 53 Resolver, PrivateLink, Network Firewall |

---

## ⚙️ Kurumsal Bulut Yönetişimi ve Uyum Standartları

1. **AWS Organizations & Multi-Account Stratejisi:** Üretim (*Prod*), Hazırlık (*Staging*), Güvenlik (*Security Tooling*) ve Paylaşılan Servisler hesaplarının SCP'ler ile ayrılması.
2. **Şifreleme ve Anahtar Yönetimi:** Aktarımda TLS 1.3 zorunluluğu, durgun veride müşteri yönetimli KMS anahtarları (CMK) ile otomatik rotasyon.
3. **Uyum Denetimi:** `AWS Artifact`, `AWS Audit Manager` ve `AWS Config Conformance Packs` ile sürekli ISO 27001 / PCI-DSS / KVKK uyum takibi.

---

## 📁 Bulut Mimarı Profesyonel Portföy Kontrol Listesi

- [ ] **GitHub IaC Deposu:** En az 2 uçtan uca Terraform / AWS CDK referans mimarisi (VPC + Fargate/Lambda + Veritabanı + CI/CD).
- [ ] **Mimari Karar Kayıtları (ADR):** Neden Aurora yerine DynamoDB veya EC2 yerine Fargate seçildiğini açıklayan teknik belgeler.
- [ ] **FinOps Vaka Çalışması:** Somut bir iş yükünde maliyet azaltma (Right-sizing, Spot, Graviton, S3 Lifecycle) analizi.
- [ ] **Aktif Sertifikasyon:** AWS `SAA-C03` (başlangıç) ve hedef olarak `SAP-C02` veya `SCS-C02` akreditasyonu.

---

## 🚀 Kariyer İlerleme Yol Haritası

```mermaid
flowchart LR
    A["SAA-C03\n(Temel Mimari Hakimiyet)"] --> B["Uygulamalı IaC &\nProduction Deneyimi"]
    B --> C["SAP-C02\n(Kurumsal Çoklu-Hesap Mimarisi)"]
    B --> D["SCS-C02 / ANS-C01\n(Güvenlik / İleri Ağ Uzmanlığı)"]
    C & D --> E["Principal Cloud Architect /\nHead of Platform Engineering"]
```
