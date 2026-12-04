[← Kademe](./README.md) · [📚 Bölüm](../README.md) · [🌌 UAOS Ana Sayfa](../../../readme.md)

# 🚀 İleri Uzmanlık Alanları, MLOps ve Uçtan Uca Proje Tasarımı

### *Yapay Zeka ve Veri Mühendisliği · Kademe 03 Ders ve Uygulama Modülü*

> *“Modeli laboratuvarda eğitmek işin yüzde yirmisidir; onu üretimde güvenilir, izlenebilir ve ölçeklenebilir kılmak ise gerçek mühendisliktir.”* — **Chip Huyen**

---

## 1. İleri Uzmanlık İzlekleri (Specialization Tracks)

Kademe 03 öğrencisi, çekirdek yeterliliklerin üzerine aşağıdaki üç yüksek etkili uzmanlık izleğinden en az birinde derinleşir:

1. **Üretim Ölçeğinde MLOps ve Dağıtık Sistemler:** Veri/model sürümleme (DVC, MLflow), öznitelik depoları, dağıtık eğitim (DDP, FSDP), nicemleme (INT8/FP4), vLLM/TensorRT-LLM çıkarım optimizasyonu, sürekli eğitim (CT) ve veri kayması alarmları.
2. **Pekiştirmeli Öğrenme (RL) ve Hizalama Sistemleri:** Markov Karar Süreçleri (MDP), politika gradyanları (PPO, GRPO), insan geri bildirimiyle pekiştirmeli öğrenme (RLHF / DPO) ve güvenli keşif stratejileri.
3. **Çok Kipli (Multimodal) ve Üretken Sistemler (GenAI & RAG):** Görsel-dil modelleri (VLM), difüzyon modelleri, hibrit erişim destekli üretim (BM25 + yoğun vektör + yeniden sıralama), bağlam yönetimi ve halüsinasyon azaltma.

---

## 2. Mimari Ödünleşim (Trade-off) Matrisi

| Mimari Seçenek | Gecikme (p95) | Maliyet / Ölçek | Güncellenebilirlik | En Uygun Kullanım Senaryosu |
| :--- | :---: | :---: | :---: | :--- |
| **RAG (Erişim Destekli Üretim)** | Orta (300–900 ms) | Düşük–Orta | Çok Yüksek (anlık indeks) | Kurumsal bilgi tabanları, sık değişen mevzuat |
| **Parametre-Verimli İnce Ayar (LoRA / QLoRA)** | Düşük (100–300 ms) | Orta (GPU eğitimi) | Düşük (yeniden eğitim) | Alan-özel üslup, yapısal çıktı ve özel terminoloji |
| **Tam İnce Ayar (Full Fine-Tuning)** | Düşük | Çok Yüksek | Çok Düşük | Yeni dil/modalite kazandırma, kritik Ar-Ge modelleri |
| **Damıtılmış Küçük Model (Distillation)** | Çok Düşük (<50 ms) | Çok Düşük | Düşük | Uç cihazlar (edge), yüksek trafikli sınıflandırma |
| **Çoklu Ajan Orkestrasyonu** | Yüksek (2–15 sn) | Yüksek (çoklu çağrı) | Yüksek | Çok adımlı kodlama, araştırma ve araç kullanımı |

---

## 3. Uçtan Uca Bitirme Projesi (Capstone) Mimarisi

Öğrencinin mezuniyet öncesi tamamlaması gereken sistem tasarımı, tek bir Jupyter defteri değil, üretime hazır bir servis olmalıdır:

```mermaid
flowchart TD
    U["Kullanıcı / API İstemcisi"] --> GW["API Geçidi + Hız Sınırlama"]
    GW --> PIPE["Hibrit Çıkarım / RAG Motoru"]
    PIPE --> VDB["Vektör + Anahtar Kelime İndeksi"]
    PIPE --> LLM["Nicemlenmiş Model Sunucusu"]
    LLM --> GUARD["Güvenlik ve Halüsinasyon Denetçisi"]
    GUARD --> U
    PIPE --> OBS["Gözlemlenebilirlik (Prometheus / OpenTelemetry)"]
    OBS --> DRIFT["Veri Kayması & Yeniden Eğitim Tetikleyici"]
```

### Zorunlu Proje Çıktıları
- **Veri Sözleşmesi ve Tekrarlanabilirlik:** Sabitlenmiş tohumlar, şema doğrulaması ve otomatik veri kalitesi testleri.
- **Kapsamlı Değerlendirme Paketi:** Altın veri seti (golden dataset) üzerinde çevrimdışı metrikler (doğruluk, F1, MRR/NDCG) ve yük testi raporu (p50/p95 gecikme, throughput).
- **CI/CD ve Konteynerizasyon:** Dockerfile, birim/entegrasyon testleri ve geri alma (rollback) stratejisi.

---

## 4. Bitirme Projesi Değerlendirme Rubriği

| Değerlendirme Ölçütü | Ağırlık | Mükemmel (90–100) | Geliştirilmeli (<60) |
| :--- | :---: | :--- | :--- |
| **Problem Tanımı ve Veri Mühendisliği** | %20 | Sızıntısız veri bölme, belgelenmiş veri sözleşmesi | Ham ve doğrulanmamış veri kullanımı |
| **Modelleme ve Ablasyon Analizi** | %25 | Güçlü taban (baseline) + sistematik ablasyon kanıtı | Karşılaştırmasız tek model denemesi |
| **Sistem Mimarisi ve MLOps** | %25 | Konteynerize servis, izleme, gecikme bütçesi | Yalnızca yerel defter (notebook) kodu |
| **Güvenlik, Etik ve Sağlamlık** | %15 | Yanlılık analizi, uç durum (edge-case) testleri | Risk ve hata analizi yapılmamış |
| **Teknik Belgeleme ve Sunum** | %15 | Mimari karar kaydı (ADR), açık metrik raporu | Eksik veya tekrarlanamayan dokümantasyon |
