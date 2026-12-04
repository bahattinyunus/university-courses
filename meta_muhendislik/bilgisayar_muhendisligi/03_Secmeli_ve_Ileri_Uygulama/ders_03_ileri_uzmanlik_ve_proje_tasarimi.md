[← Kademe](./README.md) · [📚 Bölüm](../README.md) · [🌌 UAOS Ana Sayfa](../../../readme.md)

# 🚀 İleri Uzmanlaşma Alanları ve Sistem Proje Tasarımı
### *Bilgisayar Mühendisliği · Kademe 03 Ders ve Uygulama Modülü*

> *“Basitlik, güvenilirliğin önkoşuludur.”* — **Edsger W. Dijkstra**

Bu modül, çekirdek dersleri tamamlayan bilgisayar mühendisliği adaylarını dört yüksek etkili ileri uzmanlaşma kulvarına (specialization tracks) yönlendirir; sistem tasarımındaki mimari ödünleşimleri (trade-offs) nicel olarak analiz etmeyi ve uçtan uca bir bitirme/PoC sistemi inşa etmeyi öğretir.

---

## 1. İleri Uzmanlaşma Kulvarları (Specialization Tracks)

1. **Dağıtık Sistemler ve Depolama Motorları:** Durum makinesi replikasyonu (Raft, Multi-Paxos), parçalanmış (sharded) anahtar-değer depoları, LSM-Tree / B-Tree sıkıştırma (compaction) stratejileri ve doğrusal tutarlılık (linearizability).
2. **Derleyiciler ve Programlama Dilleri:** Statik Tek Atama (SSA) formu, LLVM ara dili (IR) optimizasyon geçişleri, yazmaç tahsisi (graf boyama) ve bellek güvenliği sağlayan sahiplik (ownership) tabanlı tip sistemleri.
3. **Paralel Hesaplama ve GPU Mimarisi:** SIMT yürütme modeli, CUDA/OpenCL çekirdek optimizasyonu, paylaşılan bellek banka çatışmaları, kilit-siz (lock-free) atomik veri yapıları ve bellek bariyerleri.
4. **Çekirdek Programlama ve Donanım-Yazılım Eş Tasarımı:** Linux eBPF ile sıfır ek yüklü gözlemlenebilirlik, `io_uring` asenkron I/O, RISC-V özel hızlandırıcı tasarımı ve Verilator/FPGA doğrulaması.

---

## 2. Mimari Ödünleşim (Trade-Off) Karşılaştırma Matrisi

| Tasarım Boyutu | Yaklaşım A | Yaklaşım B | Mühendislik Ödünleşimi ve Tercih Kriteri |
| :--- | :--- | :--- | :--- |
| **Depolama Yapısı** | **B+ Ağacı** (yerinde güncelleme) | **LSM-Tree** (ekleme-ağırlıklı + compaction) | B+ Ağacı okuma gecikmesinde kararlıdır; LSM-Tree yüksek yazma veriminde (write throughput) üstündür ancak yazma yükseltmesi (write amplification) üretir. |
| **Eşzamanlılık** | **Kilit Tabanlı (Mutex/RWLock)** | **Kilit-siz (CAS / Atomics)** | Kilitler tasarımı sadeleştirir fakat öncelik ters çevrilmesi ve çekişme yaratır; kilit-siz yapılar kuyruk gecikmesini (tail latency) düşürür ama ABA problemi ve bellek geri kazanımı gerektirir. |
| **Tutarlılık (PACELC)** | **CP (Güçlü / Linearizable)** | **AP (Nihai / Causal)** | Bölünme anında CP erişilebilirlikten feragat eder; normal durumda dahi replikasyon koordinasyonu gecikme (latency) maliyeti doğurur. |
| **Kod Yürütme** | **AOT Derleme (C/Rust/LLVM)** | **JIT Derleme (JVM/V8)** | AOT öngörülebilir düşük gecikme ve küçük bellek ayak izi sunar; JIT çalışma zamanı profiline göre spekülatif satır içi açma (inlining) yapabilir. |

---

## 3. Uçtan Uca Bitirme / PoC Proje Mimarisi Blueprint'i

Her aday, seçtiği uzmanlaşma kulvarında ölçülebilir başarım hedeflerine sahip bir **Kavram Kanıtlama (PoC)** sistemi teslim eder. Örnek referans mimari: *Raft Destekli Dağıtık Anahtar-Değer Deposu veya Özel LLVM Optimizasyon Geçişi*.

1. **Problem Tanımı ve Değişmezler (Invariants):** Sistemin sağlaması gereken en az 3 güvenlik (*safety*) ve 2 canlılık (*liveness*) özelliği yazılı olarak tanımlanır.
2. **Arayüz ve Protokol Sözleşmesi:** gRPC/Protobuf şeması, bellek düzeni (memory layout) veya IR dönüşüm sözleşmesi sürüm kontrollü olarak dondurulur.
3. **Hata Enjeksiyonu ve Kıyaslama (Benchmarking):** Ağ paketi kaybı, düğüm çökmesi veya yüksek çekişme altında p50, p95 ve p99 gecikme dağılımları raporlanır.
4. **Tekrarlanabilirlik Paketi:** Tek komutla (`docker compose up` veya `make bench`) tüm birim testleri, stres testleri ve grafik üretimi çalıştırılabilir olmalıdır.

---

## 4. Değerlendirme Rubriği (100 Puan)

| Ölçüt | Ağırlık | Üstün Başarı Standardı |
| :--- | :---: | :--- |
| **Mimari Tutarlılık ve İlk İlkeler** | %25 | Tasarım kararları nicel ödünleşimlerle gerekçelendirilmiş; tek hata noktaları (SPOF) analiz edilmiş. |
| **Doğruluk ve Hata Toleransı** | %30 | Deterministik simülasyon veya stres/fuzz testleri altında sıfır veri bozulması ve bellek sızıntısı (`ASan/TSan` temiz). |
| **Performans ve Profilleme** | %25 | `perf`, `flamegraph` veya benzeri araçlarla darboğaz analizi yapılmış; optimizasyon öncesi/sonrası p99 iyileşmesi kanıtlanmış. |
| **Dokümantasyon ve Tekrarlanabilirlik** | %20 | Mimari diyagramlar, açık kurulum adımları ve bağımsız ortamda tek komutla yeniden üretilebilir kıyaslama sonuçları. |
