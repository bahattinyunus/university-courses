[← Kademe](./README.md) · [📚 Bölüm](../README.md) · [🌌 UAOS Ana Sayfa](../../../readme.md)

# 🚀 İleri Siber Güvenlik Uzmanlığı, Sıfır Güven ve Savunma Mimarisi Tasarımı

### *Siber Güvenlik Mühendisliği · Kademe 03 Ders ve Uygulama Modülü*

> *“İhlali varsay, her erişimi doğrula ve etki yarıçapını tasarım aşamasında sınırla.”* — **NIST SP 800-207 (Zero Trust Architecture)**

---

## 1. İleri Uzmanlık İzlekleri (Specialization Tracks)

Kademe 03 öğrencisi, çağdaş tehdit ortamına yanıt verebilmek için aşağıdaki üç uzmanlık alanından birinde derinlemesine sistem tasarımı gerçekleştirir:

1. **Kırmızı–Mavi–Mor Takım Mühendisliği (Offensive & Detection Engineering):** Saldırı simülasyonu, MITRE ATT&CK tabanlı tespit kuralları (Sigma / YARA), bellek içi tehdit avcılığı (threat hunting) ve otomatik olay müdahalesi (SOAR).
2. **Sıfır Güven Mimarisi (Zero Trust) ve Bulut Güvenliği:** SPIFFE/SPIRE ile iş yükü kimliği, hizmet ağı düzeyinde mTLS, politika-olarak-kod (OPA/Rego), yazılım tedarik zinciri güvenliği (SBOM, SLSA, Sigstore) ve Kubernetes sertleştirme.
3. **Çekirdek Gözlemlenebilirliği ve eBPF Tabanlı Çalışma Zamanı Güvenliği:** Linux çekirdeğinde sistem çağrısı (syscall) izleme, eBPF/LSM ile düşük gecikmeli çalışma zamanı politikaları (Cilium/Tetragon), konteyner kaçış tespiti.

---

## 2. Güvenlik Mimarisi Ödünleşim (Trade-off) Matrisi

| Mimari Yaklaşım | Koruma Derinliği | İşlem / Gecikme Maliyeti | Operasyonel Karmaşıklık | En Uygun Senaryo |
| :--- | :---: | :---: | :---: | :--- |
| **Çevre Güvenliği (Perimeter Firewall)** | Düşük (yanal harekete açık) | Çok Düşük | Düşük | Eski monoli̇tik iç ağlar için temel ilk katman |
| **Sıfır Güven + mTLS (Service Mesh)** | Yüksek | Orta (el sıkışma/proxy) | Yüksek | Mikroservisler, çoklu bulut ve kritik finans sistemleri |
| **eBPF Çalışma Zamanı Koruması** | Çok Yüksek (çekirdek düzeyi) | Çok Düşük (<%2 CPU) | Orta–Yüksek | Kubernetes kümeleri, konteyner kaçış ve rootkit tespiti |
| **Donanım İzolasyonu (MicroVM / Confidential Computing)** | Çok Yüksek | Orta–Yüksek | Yüksek | Çok kiracılı (multi-tenant) güvenilmeyen kod çalıştırma |
| **Uygulama İçi RASP / WAF** | Orta | Düşük–Orta | Düşük–Orta | Hızlı yama öncesi geçici sanal yama (virtual patching) |

---

## 3. Uçtan Uca Bitirme Projesi (Capstone) Mimarisi

Bitirme projesi, gerçekçi bir kurumsal mikroservis ortamını tehdit modelleme, sertleştirme, tespit ve doğrulama döngüsüyle uçtan uca güvence altına alır:

```mermaid
flowchart TD
    TM["1. STRIDE Tehdit Modeli & Varlık Envanteri"] --> ZT["2. Sıfır Güven & mTLS / OPA Politikaları"]
    ZT --> EBPF["3. eBPF Çalışma Zamanı İzleme & Sigma Kuralları"]
    EBPF --> PURPLE["4. Mor Takım Saldırı Simülasyonu (ATT&CK)"]
    PURPLE --> METRIC["5. Tespit Kapsamı (MTTD/MTTR) & Kapanış Raporu"]
```

### Zorunlu Proje Çıktıları
- **Biçimsel Tehdit Modeli:** Veri akış diyagramı (DFD), STRIDE matrisi ve önceliklendirilmiş risk azaltım planı.
- **Kod Olarak Güvenlik (Security-as-Code):** Terraform/Helm/OPA politikaları, CI hattında SAST/SCA/SBOM denetimi.
- **Tespit ve Doğrulama Paketi:** En az 5 MITRE ATT&CK tekniği için tekrarlanabilir mor takım testi, üretilen telemetri kayıtları ve yanlış pozitif oranı analizi.

---

## 4. Bitirme Projesi Değerlendirme Rubriği

| Değerlendirme Ölçütü | Ağırlık | Mükemmel (90–100) | Geliştirilmeli (<60) |
| :--- | :---: | :--- | :--- |
| **Tehdit Modelleme ve Risk Analizi** | %20 | Kapsamlı DFD, gerçekçi saldırgan modeli, önceliklendirme | Yüzeysel veya genel geçer risk listesi |
| **Mimari Sertleştirme ve En Az Yetki** | %25 | Doğrulanmış mTLS/IAM/ağ politikaları, tekrarlanabilir IaC | Manuel ve belgelenmemiş yapılandırma |
| **Tespit Mühendisliği ve Gözlemlenebilirlik** | %25 | Düşük gürültülü kurallar, ATT&CK eşlemesi, kanıtlı alarmlar | Yalnızca varsayılan günlük toplama |
| **Saldırı Simülasyonu ve Doğrulama** | %15 | Kontrollü mor takım testleri, ölçülmüş MTTD/MTTR | Savunma kontrollerinin test edilmemesi |
| **Teknik Rapor ve Olay Playbook'u** | %15 | Uygulanabilir müdahale kılavuzu ve mimari karar kayıtları | Eksik veya belirsiz belgeleme |
