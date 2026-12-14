[← Kademe](./README.md) · [📚 Bölüm](../README.md) · [🌌 UAOS Ana Sayfa](../../../readme.md)

# 🏗️ Çok Bölgeli Mimari, Veri Katmanları ve Olay-Güdümlü Sistemler

### *AWS Certified Architect · Kademe 02 Ders ve Uygulama Modülü*

> *“Veri katmanı ölçeklenemediğinde uygulama katmanındaki hiçbir yatay ölçekleme darboğazı çözemez.”* — **Martin Kleppmann (uyarlama)**

---

## 1. Haftalık Çekirdek Müfredat Planı (14 Hafta)

| Hafta | Alan | İşlenecek Çekirdek Servisler & Konular | Mimari / Laboratuvar Çıktısı |
| :---: | :--- | :--- | :--- |
| **1–2** | Hesaplama & Konteyner | EC2 Nitro, Auto Scaling, ECS Fargate, EKS, Lambda soğuk başlangıç | Karma Fargate + Spot ölçekleme planı |
| **3–4** | Depolama Mimarisi | S3 katmanları, Glacier, S3 Lifecycle, EBS gp3/io2, EFS | S3 yaşam döngüsü ve KMS şifreleme |
| **5–6** | İlişkisel & NoSQL Veritabanı | RDS Multi-AZ, Aurora Global, DynamoDB Partition Key & GSI/LSI | Yüksek okuma/yazma DynamoDB şeması |
| **7–8** | Olay-Güdümlü & Mesajlaşma | SQS (Standard/FIFO), SNS, EventBridge, Kinesis Data Streams | Dead-Letter Queue ile asenkron hat |
| **9–10** | Hibrit Ağ & Bağlantı | Transit Gateway, Site-to-Site VPN, Direct Connect, PrivateLink | Çoklu-hesap (Multi-Account) Transit ağı |
| **11–12** | Güvenlik & Denetim | KMS Envelope Encryption, WAF, GuardDuty, CloudTrail, Config | Çok katmanlı savunma derinliği |
| **13–14** | Felaket Kurtarma & Çok Bölge | Backup & Restore, Pilot Light, Warm Standby, Active-Active (Route 53) | RPO/RTO Markov dayanıklılık analizi |

---

## 2. Kuramsal Yapı: Dayanıklılık, DynamoDB Bölümleme ve Felaket Kurtarma

### 2.1 Felaket Kurtarma (DR) Stratejileri Karşılaştırması
- **Backup & Restore:** En düşük maliyet; RTO/RPO saatler düzeyinde.
- **Pilot Light:** Çekirdek veri (ör. Aurora Global replika) sürekli aktif; uygulama sunucuları kapalı/minimal (RTO ~10–15 dk).
- **Warm Standby:** Küçültülmüş tam çalışma ortamı sürekli ayakta (RTO ~1–5 dk).
- **Multi-Site Active-Active:** İki veya daha fazla bölgede tam kapasite; Route 53 sağlık denetimli yönlendirme (RPO/RTO saniyeler/sıfıra yakın).

```mermaid
flowchart LR
    R53["Route 53\n(Latency + Health Check)"] --> R1["Bölge 1: eu-central-1\nALB -> ECS -> Aurora Primary"]
    R53 --> R2["Bölge 2: eu-west-1\nALB -> ECS -> Aurora Read/Write"]
    R1 <-->|"Global Replication\n(Aurora / DynamoDB Global Tables / S3 CRR)"| R2
```

---

## 3. Mimari Maliyet ve Güvenilirlik Laboratuvarı: Python ile DR Stratejisi ve SLA Modellemesi

Aşağıdaki Python betiği; farklı çoklu-AZ / çoklu-bölge mimarilerinin bileşik kullanılabilirliğini ve yıllık beklenen kesinti süresini (*downtime*) dakika cinsinden hesaplar:

```python
def yillik_kesinti_dakika(erisebilirlik: float) -> float:
    return (1.0 - erisebilirlik) * 365 * 24 * 60

def paralel_sla(tekil_sla: float, kopya_sayisi: int) -> float:
    return 1.0 - (1.0 - tekil_sla) ** kopya_sayisi

tek_az = 0.999          # Tekil AZ bileşen (%99.9)
iki_az = paralel_sla(tek_az, 2)
iki_bolge = paralel_sla(0.9999, 2)

for ad, sla in [
    ("Tek AZ (Standart)", tek_az),
    ("Çift AZ (Aktif-Aktif)", iki_az),
    ("Çift Bölge (Multi-Region)", iki_bolge),
]:
    dk = yillik_kesinti_dakika(sla)
    print(f"{ad:28s}: SLA=%{sla*100:.6f} | Yıllık Kesinti ≈ {dk:.2f} dk")
```

---

## 4. Kanonik Kaynaklar

- **AWS Architecture Center**, *Disaster Recovery of Workloads on AWS* (Whitepaper).
- **Alex DeBrie**, *The DynamoDB Book* — Tek tablo (*Single-Table*) tasarımı ve erişim örüntüleri.
- **Martin Kleppmann**, *Designing Data-Intensive Applications* (O'Reilly).
