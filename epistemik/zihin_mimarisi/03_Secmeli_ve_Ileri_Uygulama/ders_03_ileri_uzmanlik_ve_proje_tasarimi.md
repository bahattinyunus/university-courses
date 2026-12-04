[← Kademe](./README.md) · [📚 Bölüm](../README.md) · [🌌 UAOS Ana Sayfa](../../../readme.md)

# 🚀 İleri Uzmanlık ve Proje Tasarımı: Yapay Zeka Destekli İkinci Beyin ve Graph-RAG PKM Mimarisi

### *Zihin Mimarisi · Kademe 03 Ders ve Uygulama Modülü*

> *“Araçlarımızı şekillendiririz ve sonrasında araçlarımız bizi şekillendirir.”* — **Marshall McLuhan**

---

## 🎯 İleri Uzmanlaşma Parkurları

Kademe 03, klasik manuel PKM sınırlarını aşarak büyük ölçekli (1.000+ atomik not) kişisel ve kurumsal bilgi kasalarının **yapay zeka, semantik arama, bilgi grafiği (Graph-RAG) ve karar mühendisliği** ile bütünleştirilmesini hedefler.

### Parkur A — Yapay Zeka Destekli İkinci Beyin (Local-First Graph-RAG PKM)
- **Hibrit Geri Getirme (Hybrid Retrieval):** Yoğun vektör gömüleri (dense embeddings) ile BM25 sözcüksel aramanın ve Zettelkasten çizge komşuluğunun (1-hop / 2-hop traversal) birleştirilmesi.
- **Bağlam Penceresi Kürasyonu (Context Engineering):** LLM halüsinasyonlarını önlemek için yalnızca doğrulanmış atomik notlardan alıntı yapan (citation-grounded) yerel modellerin (Ollama / llama.cpp) kurgulanması.
- **Bilişsel Otonomi Koruması:** Yapay zekânın "düşünmenin yerine geçmesi" yerine karşı-argüman üreten (red-teaming) ve gizli bağlantılar öneren bir sentez ortağı olarak konumlandırılması.

### Parkur B — Karar Mühendisliği ve Sistem Dinamikleri
- **Mimari Karar Günlükleri (Decision Journals):** Kritik kararlar alınmadan önce varsayımların, Bayesci olasılık tahminlerinin ve ikinci dereceden etkilerin kayda geçirilmesi.
- **Kalibrasyon Ölçümü (Brier Skoru):** Tahmin doğruluğunun $BS = \frac{1}{N} \sum_{i=1}^{N} (f_i - o_i)^2$ metriğiyle nicel olarak izlenmesi.

---

## ⚖️ Mimari Karşılaştırma ve Ödünleşim (Trade-Off) Matrisi

| Mimari Yaklaşım | Sentez Derinliği | Gizlilik ve Veri Sahipliği | Bakım / İşletme Maliyeti | Halüsinasyon Riski | İdeal Kullanım Senaryosu |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Saf Manuel Zettelkasten** | Çok Yüksek (Aktif insan sentezi) | %100 Yerel (Plain-Text) | Düşük teknik, yüksek bilişsel emek | Sıfır | Çekirdek kavramsal öğrenme, kitap/tez yazımı |
| **Klasik Vektör RAG PKM** | Orta (Yüzeysel benzerlik) | Yerel veya Bulut | Orta (Embedding indeksi) | Orta (Bağlam kopukluğu) | Hızlı belge tarama ve semantik soru-cevap |
| **Hibrit Graph-RAG PKM** | Yüksek (Çok adımlı ilişkisel sentez) | %100 Yerel (Ollama + SQLite/Graph) | Yüksek (Çizge + vektör senkronizasyonu) | Düşük (Kaynak ve yol doğrulamalı) | Polimatik araştırma, çapraz alan hipotez üretimi |
| **Bulut Tabanlı Kapalı AI Notlar** | Düşük–Orta | Düşük (Satıcı bağımlılığı) | Çok Düşük | Orta–Yüksek | Hızlı toplantı özeti ve geçici operasyonel notlar |

---

## 🏗️ Uçtan Uca Bitirme / PoC Proje Planı

**Proje Başlığı:** *Yerel Öncelikli (Local-First) Graph-RAG İkinci Beyin ve Epistemik Kalibrasyon Motoru*

### Sistem Mimarisi Aşamaları
1. **Veri Katmanı:** En az 150 atomik Markdown notu, YAML şeması ve çift yönlü `[[bağlantı]]` grafiği.
2. **İndeksleme Hattı:** Markdown ayrıştırıcı $\rightarrow$ başlık/paragraf tabanlı öbekleme (chunking) $\rightarrow$ yerel embedding modeli + `NetworkX` / SQLite çizge deposu.
3. **Sorgu ve Sentez Katmanı:** Kullanıcı sorgusu için vektör araması + 2-hop çizge genişletmesi $\rightarrow$ yerel LLM'e yalnızca alıntı kimlikli bağlam enjeksiyonu.
4. **Değerlendirme Katmanı:** 20 adet çok adımlı (multi-hop) araştırma sorusu üzerinde **Sadakat (Faithfulness)**, **Bağlam Geri Çağırma (Context Recall)** ve **Alıntı Doğruluğu** ölçümü.

```mermaid
flowchart LR
    Q["Araştırma Sorgusu"] --> V["Vektör Arama (Top-K)"]
    Q --> K["BM25 Sözcüksel Arama"]
    V --> G["Zettelkasten 2-Hop Çizge Genişletme"]
    K --> G
    G --> R["Yeniden Sıralama (Reranker)"]
    R --> LLM["Yerel LLM (Alıntı Zorunlu Sentez)"]
    LLM --> E["Kaynak Doğrulama & Kalibrasyon Raporu"]
```

---

## 📊 Değerlendirme Rubriği (100 Puan)

| Kriter | Ağırlık | Mükemmel Düzey (90–100) | Geliştirilmesi Gereken (<60) |
| :--- | :--- | :--- | :--- |
| **Bilgi Grafiği Hijyeni** | %25 | Atomik ilkeye tam uyum, <%5 yetim not, tutarlı YAML şeması | Uzun kopyala-yapıştır notlar, kırık bağlantılar |
| **Graph-RAG Teknik Tasarımı** | %30 | Tekrarlanabilir yerel kurulum, hibrit arama + çizge genişletmesi çalışıyor | Yalnızca düz metin araması veya tekrarlanamayan prototip |
| **Epistemik Doğruluk ve Alıntı** | %25 | Tüm iddialar kaynak not ID'siyle doğrulanmış, halüsinasyon <%5 | Kaynaksız genellemeler ve doğrulanmamış çıktılar |
| **Karar Kalibrasyonu ve Dokümantasyon** | %20 | Brier skoru hesaplanmış, mimari karar kayıtları (ADR) eksiksiz | Ölçüm metriği veya teknik dokümantasyon eksik |
