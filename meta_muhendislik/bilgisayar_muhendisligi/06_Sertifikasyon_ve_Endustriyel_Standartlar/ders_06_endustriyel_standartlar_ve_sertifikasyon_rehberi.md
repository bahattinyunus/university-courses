[← Kademe](./README.md) · [📚 Bölüm](../README.md) · [🌌 UAOS Ana Sayfa](../../../readme.md)

# 🏆 Endüstriyel Standartlar, Sertifikasyonlar ve Üretim Mühendisliği
### *Bilgisayar Mühendisliği · Kademe 06 Ders ve Uygulama Modülü*

> *“Standartların harika yanı, aralarından seçim yapabileceğiniz pek çok standart olmasıdır.”* — **Andrew S. Tanenbaum**

Bu modül, akademik bilgisayar mühendisliği birikimini küresel ölçekte geçerli endüstri standartlarına (POSIX, IEEE, IETF, ISO/IEC), tanınmış profesyonel sertifikasyonlara ve üretim ortamı (production-grade) sistem güvenilirliği pratiklerine dönüştürmek için yapılandırılmıştır.

---

## 1. Küresel Standartlar ve Sertifikasyon Matrisi

| Kategori | Standart / Sertifikasyon | Kurum | Kapsam ve Endüstriyel Değer |
| :--- | :--- | :--- | :--- |
| **İşletim Sistemi Arayüzü** | **POSIX (IEEE Std 1003.1)** | IEEE / The Open Group | Unix/Linux taşınabilir sistem çağrıları, iş parçacıkları (`pthreads`) ve kabuk uyumluluğu. |
| **Kayan Nokta Aritmetiği** | **IEEE 754** | IEEE | Kayan nokta sayı temsili, yuvarlama modları, `NaN`/`Inf` ve sayısal kararlılık standardı. |
| **Ağ Protokolleri** | **IETF RFC (TCP/IP, TLS 1.3, QUIC)** | IETF | İnternet aktarım, yönlendirme ve şifreleme protokollerinin bağlayıcı teknik spesifikasyonları. |
| **Bulut Yerel Orkestrasyon** | **CKA / CKAD / CKS** | Linux Foundation / CNCF | Kubernetes küme yönetimi, ağ politikaları, RBAC, etcd yedekleme ve kapsayıcı güvenliği. |
| **Linux Sistem Yönetimi** | **LFCS / RHCSA** | Linux Foundation / Red Hat | Çekirdek parametreleri (`sysctl`), `systemd`, depolama, güvenlik duvarı ve arıza giderme. |
| **Bulut Mimarisi** | **AWS Solutions Architect (SAA/SAP)** | Amazon Web Services | Çok bölgeli yüksek erişilebilirlik, ağ izolasyonu (VPC), felaket kurtarma ve maliyet optimizasyonu. |
| **Bulut & Veri Altyapısı** | **Google Professional Cloud Architect** | Google Cloud | Küresel yük dengeleme, SRE tabanlı operasyonel tasarım ve hibrit bulut mimarisi. |
| **Kalite ve Güvenlik** | **ISO/IEC 25010 & ISO/IEC 27001** | ISO / IEC | Sistem kalite nitelikleri (performans, güvenilirlik, bakım) ve bilgi güvenliği yönetim sistemi. |

---

## 2. Örnek Sertifikasyon Sınav Planı (CKA + AWS SAA Odaklı)

1. **Çekirdek Altyapı ve Ağ (%30):** VPC/alt ağ tasarımı, DNS çözümlemesi, CNI eklentileri, Ingress/Gateway API ve TLS sonlandırma pratikleri.
2. **İş Yükü ve Durum Yönetimi (%25):** Konteyner zamanlama, kaynak kotaları (`requests`/`limits`), kalıcı depolama birimleri (CSI/PV) ve otomatik ölçekleme (HPA/Karpenter).
3. **Güvenilirlik ve Felaket Kurtarma (%25):** `etcd` anlık görüntü (snapshot) alma/geri yükleme, çoklu erişilebilirlik bölgesi (Multi-AZ) mimarisi, RTO/RPO hesaplamaları.
4. **Sorun Giderme ve Gözlemlenebilirlik (%20):** `journalctl`, `strace`, `tcpdump`, Prometheus metrikleri ve dağıtık izleme (OpenTelemetry) ile kök neden analizi (RCA).

---

## 3. Üretim Ortamı (Production-Ready) Portföy Kontrol Listesi

- [ ] **Kod Olarak Altyapı (IaC):** Terraform veya OpenTofu ile tekrarlanabilir, durum kilitli (remote state locking) bulut altyapısı kurulumu.
- [ ] **Gözlemlenebilirlik Yığını:** Bir mikroservis veya çekirdek bileşeni için *RED* (Rate, Errors, Duration) ve *USE* (Utilization, Saturation, Errors) metrik panolarının oluşturulması.
- [ ] **Olay Müdahale Kitabı (SRE Runbook):** Yüksek gecikme, disk doluluğu ve bölünmüş beyin (split-brain) senaryoları için adım adım kurtarma prosedürü ve *postmortem* şablonu.
- [ ] **Performans ve Yük Testi Raporu:** `k6` veya `wrk2` ile koordine edilmiş ihmal (coordinated omission) hatasından arındırılmış kapasite planlama raporu.
- [ ] **Güvenlik Sertleştirme:** En az yetki ilkesi (least privilege), imzalı konteyner imajları (Cosign) ve yazılım malzeme listesi (SBOM) üretimi.

---

## 4. Bilgisayar Mühendisliği Kariyer Merdiveni

| Seviye | Unvan Örnekleri | Temel Sorumluluk ve Etki Alanı |
| :--- | :--- | :--- |
| **L3–L4 (Giriş / Orta)** | Sistem / Backend / Gömülü Mühendisi | İyi tanımlanmış bileşenlerin uygulanması, birim/entegrasyon testi, hata ayıklama ve kod inceleme. |
| **L5 (Kıdemli — Senior)** | Senior Systems Engineer / SRE | Alt sistem mimarisi sahipliği, üretim olay liderliği, performans optimizasyonu ve teknik mentorluk. |
| **L6 (Staff)** | Staff Engineer / Systems Architect | Çoklu takımları kesen mimari kararlar, standart belirleme, uzun vadeli teknik borç ve ölçekleme stratejisi. |
| **L7+ (Principal / Fellow)** | Principal Engineer / Distinguished | Kurum çapında teknik vizyon, donanım-yazılım ortak yol haritası ve endüstri standartlarına katkı. |
