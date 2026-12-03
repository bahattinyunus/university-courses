[← Fakülte Ana Sayfası](../README.md) · [🌌 UAOS Ana Sayfa](../../readme.md) · [🗂️ Müfredat İndeksi](../../SUMMARY.md)

# 🧠 Yapay Zeka ve Veri Mühendisliği

> *“Makineler düşünebilir mi sorusu, denizaltılar yüzebilir mi sorusundan daha anlamlı değildir.”* — **Edsger W. Dijkstra**

**Yapay Zeka ve Veri Mühendisliği**, istatistiksel öğrenme teorisini büyük ölçekli dağıtık veri boru hatları, derin sinir ağı mimarileri ve çıkarım zamanı akıl yürütme sistemleriyle birleştiren ileri mühendislik alanıdır. UAOS bünyesinde bu portal; yüksek boyutlu tensör optimizasyonundan hizalanmış otonom ajan mimarilerine kadar uçtan uca bir zeka mühendisliği müfredatı sunar.

---

## 🏛️ Epistemik Çekirdek ve Tasarım İlkeleri

- **Veri Merkezli Mühendislik:** Model başarımının tavanını belirleyen veri kalitesi, dağıtım kayması (drift) kontrolü ve sentetik/kürasyonlu veri boru hatları tasarlamak.
- **Ölçekleme Yasaları ve Matematiksel Kesinlik:** Gradyan iniş dinamiklerini, bilgi teorik kayıp fonksiyonlarını ve dikkat mekanizmalarının bellek/hesaplama karmaşıklığını birinci ilkelerden türetmek.
- **Güvenilirlik, Hizalama ve Değerlendirme:** Halüsinasyon azaltma, nedensel çıkarım, mekanistik yorumlanabilirlik ve nicel eval ölçütleriyle otonom sistemleri denetlemek.

---

## 📂 7 Katmanlı Çekirdek Müfredat Mimarisi

| Katman | Çekirdek Konular | Hedeflenen Yetkinlik | Çıktı / Teslimat |
| :--- | :--- | :--- | :--- |
| [00 — Akademik Hazırlık ve Dil](00_Akademik_Hazirlik_ve_Dil/) | Bilimsel Python, GPU/CUDA ekosistemi, arXiv makale okuma, deney günlüğü | Tekrarlanabilir ML deney ortamı ve matematiksel notasyon hakimiyeti | Deney şablonu & literatür tarama notu |
| [01 — Temel Bilimler ve Giriş](01_Temel_Bilimler_ve_Giris/) | Çok Değişkenli Analiz, Lineer Cebir (SVD/PCA), Olasılık ve İstatistik, Optimizasyon | Gradyan akışı, Bayesci çıkarım ve yüksek boyutlu vektör uzaylarını modelleme | Sıfırdan NumPy matris & regresyon motoru |
| [02 — Alan Dersleri](02_Alan_Dersleri/) | Makine Öğrenmesi, Derin Öğrenme, Veri Mühendisliği (ETL/Lakehouse), Doğal Dil İşleme | PyTorch ile özel katmanlar yazma, dağıtık veri işleme ve özellik mühendisliği | Uçtan uca veri boru hattı & CNN/Transformer |
| [03 — Seçmeli ve İleri Uygulama](03_Secmeli_ve_Ileri_Uygulama/) | Büyük Dil Modelleri (LLM), Pekiştirmeli Öğrenme (RLHF/DPO), Bilgisayarlı Görü, MLOps | LoRA/QLoRA ince ayar, FlashAttention, RAG ve çok modlu ajan orkestrasyonu | Özelleştirilmiş LLM servisi & eval paketi |
| [04 — Araştırma ve Bitirme](04_Arastirma_ve_Bitirme/) | Ölçekleme yasaları, MoE, Test-Time Compute, otonom ajan hafıza ve araç kullanımı | Çıkarım zamanı akıl yürütme mimarileri tasarlama ve ablasyon çalışması yürütme | Araştırma monografı & ajan değerlendirme raporu |
| [05 — Lisansüstü ve Akademik Kariyer](05_Lisansustu_ve_Akademik_Kariyer/) | Mekanistik Yorumlanabilirlik, Nedensel Öğrenme, NeurIPS/ICLR/ICML Makale Yazımı | Özgün hipotez formülasyonu, istatistiksel anlamlılık ve hakemlik süreci | Makale taslağı & açık kaynak benchmark |
| [06 — Sertifikasyon ve Endüstriyel Standartlar](06_Sertifikasyon_ve_Endustriyel_Standartlar/) | EU AI Act, NIST AI RMF, ISO/IEC 42001, MLflow/Kubeflow, Model Kartları | Risk sınıflandırması, veri yönetişimi, gecikme/maliyet SLO yönetimi | AI yönetişim raporu & üretim izleme panosu |

---

## 🧭 Kademeli Yetkinlik ve Laboratuvar Yol Haritası

1. **Aşama 1 — Matematiksel ve Sayısal Zemin (`00–01`):** Tensör kalkülüsü, matris ayrıştırmaları (SVD, QR), en çok olabilirlik / Bayesci kestirim ve otomatik türevleme (autograd) mantığının sıfırdan kodlanması.
2. **Aşama 2 — Veri Mühendisliği ve Çekirdek Modeller (`02`):** Lakehouse veri hatları, akış işleme, klasik ML algoritmaları ve sıfırdan çok başlı dikkat (MHA) tabanlı Transformer eğitimi.
3. **Aşama 3 — Büyük Ölçek, Hizalama ve Ajanlar (`03–04`):** FlashAttention, MoE yönlendirmesi, DPO/RLAIF tercih optimizasyonu, hibrit RAG indeksleri ve araç çağıran otonom ajan döngüleri.
4. **Aşama 4 — Yorumlanabilirlik ve Yönetişim (`05–06`):** Seyrek otokodlayıcılarla (SAE) özellik çıkarımı, kırmızı takım (red-teaming) eval paketleri ve düzenleyici uyumluluk denetimi.

---

## 🔬 Öne Çıkan Araştırma Monografı

> [!IMPORTANT]
> **Ana Araştırma Raporu:** [🧠 Modern Büyük Dil Modelleri (LLM), Akıl Yürütme Mimarileri ve Otonom Ajan Sistemleri](./04_Arastirma_ve_Bitirme/arastirma_modern_llm_mimarileri_ve_akil_yurutme.md)
>
> Çok başlı dikkat (MHA/GQA) matematiğini, FlashAttention I/O optimizasyonunu, Chinchilla ölçekleme yasalarını, Mixture-of-Experts (MoE) yönlendirmesini, RLHF/DPO hizalamasını ve ReAct/Tree-of-Thoughts ajan döngülerini inceler.

---

## 📚 Kanonik Kaynaklar ve Açık Kaynak Araç Seti

### Temel Ders Kitapları ve Başvuru Eserleri
- **Ian Goodfellow, Yoshua Bengio, Aaron Courville** — *Deep Learning*: Derin öğrenmenin matematiksel ve algoritmik temel eseri.
- **Christopher M. Bishop** — *Pattern Recognition and Machine Learning*: Olasılıksal grafiksel modeller ve Bayesci öğrenme.
- **Richard S. Sutton & Andrew G. Barto** — *Reinforcement Learning: An Introduction*: MDP, TD-öğrenme ve politika gradyanları.
- **Trevor Hastie, Robert Tibshirani, Jerome Friedman** — *The Elements of Statistical Learning*: İstatistiksel öğrenme ve düzenlileştirme kuramı.
- **Chip Huyen** — *Designing Machine Learning Systems* & *AI Engineering*: Üretim ölçeğinde ML/LLM sistem tasarımı.
- **Judea Pearl** — *Causality: Models, Reasoning, and Inference*: Nedensel çizgeler ve müdahale kalkülüsü.

### Açık Kaynak Laboratuvar ve Araç Yığını
- **Derin Öğrenme & Çıkarım:** `PyTorch`, `JAX`, `Triton`, `vLLM`, `Hugging Face Transformers`
- **Veri & Vektör Altyapısı:** `Apache Spark`, `Polars`, `DuckDB`, `Apache Iceberg`, `Qdrant / pgvector`
- **Deney Takibi & Değerlendirme:** `MLflow`, `Weights & Biases`, `LangSmith / OpenTelemetry`, `Ray`

---

## 🎯 İleri Uzmanlaşma Odakları (Specialization Tracks)

| Odak Alanı | Çekirdek Problem Uzayı | Hedeflenen Başyapıt Çıktısı |
| :--- | :--- | :--- |
| **Temel Modeller & Sistemler** | Dağıtık FSDP/Megatron eğitimi, KV-cache ve kuantizasyon | Özel Triton çekirdeği ile hızlandırılmış çıkarım sunucusu |
| **Akıl Yürütme & Ajanlar** | Planlama döngüleri, araç kullanımı, bellek grafikleri | Otomatik eval süitine sahip çok-ajanlı araştırma orkestratörü |
| **Büyük Ölçekli Veri Mimarisi** | Lakehouse, akış işleme, özellik depoları ve veri kalitesi | Iceberg + DuckDB tabanlı gerçek zamanlı ML veri hattı |
| **Hizalama & Yorumlanabilirlik** | RLHF/DPO, mekanistik devre analizi, nedensel kestirim | Seyrek otokodlayıcı (SAE) ile özellik yönlendirme analizi |

---

## 🌉 Disiplinlerarası UAOS Köprüleri

- [📊 İstatistik](../../temel_bilimler/istatistik/README.md) — Çıkarımsal istatistik, hipotez testleri ve stokastik süreçler
- [🏛️ Felsefe](../../sosyal_ve_beseri_bilimler/felsefe/README.md) — Bilinç felsefesi, epistemoloji ve yapay genel zeka ontolojisi
- [⚖️ Hukuk](../../hukuk_bilimi/hukuk/README.md) — Algoritmik sorumluluk, veri mahremiyeti ve AI regülasyonu

---

> [!TIP]
> Bu bölüm altına yeni bir ders veya çalışma notu eklerken kök dizindeki [templates/COURSE_TEMPLATE.md](../../templates/COURSE_TEMPLATE.md) şablonunu kopyalayıp ilgili katman klasörüne yerleştirin.
