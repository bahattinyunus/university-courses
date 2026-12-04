[← Kademe](./README.md) · [📚 Bölüm](../README.md) · [🌌 UAOS Ana Sayfa](../../../readme.md)

# 🧠 Yapay Zeka ve Veri Mühendisliği Terminolojisi ve Akademik Hazırlık

### *Yapay Zeka ve Veri Mühendisliği · Kademe 00 Ders ve Uygulama Modülü*

> *“Bir disiplinin dilini doğru kurmadan onun matematiğini de mühendisliğini de inşa edemezsiniz.”* — **Claude E. Shannon**

---

## 1. Modülün Amacı ve Kapsamı

Bu hazırlık modülü, Yapay Zeka ve Veri Mühendisliği müfredatına başlamadan önce uluslararası literatürle (İngilizce) Türkçe akademik kavramsal çerçeve arasında tam eşleşme kurmayı amaçlar. Öğrencinin istatistiksel öğrenme, doğrusal cebir, veri boru hatları ve derin öğrenme makalelerini birincil kaynaklardan okuyabilmesi için temel sözlükçeyi, matematiksel notasyon standartlarını ve bilimsel okuma stratejilerini sistemli biçimde kazandırır.

---

## 2. Çekirdek Terminoloji Sözlüğü (TR / EN)

| Türkçe Terim | İngilizce Karşılığı | Teknik Tanım ve Kullanım Bağlamı |
| :--- | :--- | :--- |
| **Gözetimli Öğrenme** | Supervised Learning | Etiketli $(x_i, y_i)$ çiftlerinden girdi-çıktı eşlemesi öğrenen istatistiksel paradigma. |
| **Gözetimsiz Öğrenme** | Unsupervised Learning | Etiket olmaksızın veri dağılımının gizli yapısını (kümeleme, boyut indirgeme) keşfetme. |
| **Aşırı Uyum** | Overfitting | Modelin eğitim verisindeki gürültüyü ezberleyip genelleme yeteneğini kaybetmesi. |
| **Yetersiz Uyum** | Underfitting | Model kapasitesinin verideki temel örüntüyü yakalamakta yetersiz kalması. |
| **Yanlılık–Varyans Dengesi** | Bias–Variance Trade-off | Yaklaşım hatası ile tahmin duyarlılığı arasındaki temel istatistiksel ödünleşim. |
| **Düzenlileştirme** | Regularization | Ağırlık normlarına ceza terimi ekleyerek ($L_1, L_2$) model karmaşıklığını sınırlama. |
| **Gradyan İnişi** | Gradient Descent | Amaç fonksiyonunu türev yönünün tersinde yinelemeli olarak minimize eden optimizasyon. |
| **Geri Yayılım** | Backpropagation | Zincir kuralı ile kayıp fonksiyonunun tüm ağ parametrelerine göre türevini hesaplama. |
| **Öznitelik Mühendisliği** | Feature Engineering | Ham veriden modelin ayırt edici gücünü artıran anlamlı temsiller üretme süreci. |
| **Gömme Uzayı** | Embedding Space | Ayrık nesnelerin (kelime, çizge, kullanıcı) sürekli ve yoğun vektörlere izdüşümü. |
| **Dikkat Mekanizması** | Attention Mechanism | Girdi dizisindeki öğelere bağlamsal ağırlıklar atayan dinamik bilgi toplama katmanı. |
| **Veri Sızıntısı** | Data Leakage | Eğitim aşamasına test veya gelecek bilgilerinin istemeden sızarak ölçümü bozması. |
| **Veri Kayması** | Data / Concept Drift | Üretim ortamındaki veri dağılımının eğitim dağılımından zamanla sapması. |
| **Çıkarım Gecikmesi** | Inference Latency | Eğitilmiş modelin tek bir sorguya yanıt üretmesi için geçen uçtan uca süre. |
| **Çapraz Doğrulama** | Cross-Validation | Veriyi $k$ katmana bölerek modelin genelleme performansını yansız biçimde kestirme. |

---

## 3. Matematiksel Notasyon ve Uluslararası Standartlar

Akademik makalelerde (Goodfellow et al., Bishop, Murphy) yaygın olarak benimsenen evrensel notasyon kuralları:

- **Skalerler, Vektörler ve Matrisler:** Skalerler eğik küçük harf ($x, \lambda$), sütun vektörleri kalın küçük harf ($\mathbf{x}, \boldsymbol{\theta}$), matrisler kalın büyük harf ($\mathbf{W}, \mathbf{X}$), tensörler sans-serif kalın harf ($\mathsf{T}$) ile gösterilir.
- **Olasılık ve Beklenti:** Rastgele değişkenler büyük harf ($X$), gerçekleşmeler küçük harf ($x$), beklenti $\mathbb{E}_{x \sim p}[\cdot]$, koşullu dağılım $p(y \mid \mathbf{x}; \boldsymbol{\theta})$ biçiminde yazılır.
- **Kayıp ve Risk:** Ampirik risk $\hat{\mathcal{R}}(\theta) = \frac{1}{N}\sum_{i=1}^{N} \mathcal{L}(f_\theta(\mathbf{x}_i), y_i)$ standardı kullanılır.
- **Standart Referanslar:** Sayısal hesaplama için **IEEE 754** kayan nokta standardı (FP32, FP16, BF16), veri şemaları için **Apache Arrow / Parquet** ve model değişimi için **ONNX** referans alınır.

---

## 4. Akademik Okuma ve Literatür Stratejisi

Yapay zeka literatürü çok hızlı ilerlediği için Keshav'ın **Üç Geçişli Makale Okuma Yöntemi** uygulanır:

1. **Birinci Geçiş (5–10 dk — Kuşbakışı):** Başlık, özet, giriş ve sonuç bölümleri ile şekil/tablo başlıkları okunur. Amaç: *Hangi problem çözülüyor, temel varsayım nedir?*
2. **İkinci Geçiş (45–60 dk — Kavramsal Derinlik):** Yöntem bölümü, kayıp fonksiyonları, mimari diyagramlar ve deneysel ablasyon tabloları incelenir; bilinmeyen terimler kişisel sözlüğe işlenir.
3. **Üçüncü Geçiş (2–4 saat — Yeniden İnşa):** Yazarın matematiksel türetmeleri elle doğrulanır, kısıtlar sorgulanır ve referans kod deposu (GitHub) üzerinden küçük bir prototip yeniden çalıştırılır.

---

## 5. Ön Koşul Hazırlık Kontrol Listesi

- [ ] **Matematik:** Tek ve çok değişkenli kalkülüs (kısmi türev, zincir kuralı), temel matris çarpımı ve özdeğer kavramları tekrar edildi.
- [ ] **Programlama:** Python 3.11+ sözdizimi, sanal ortam yönetimi (`venv` / `conda` / `uv`), NumPy vektörizasyonu ve Git temel iş akışı kuruldu.
- [ ] **Akademik İngilizce:** En az 15 çekirdek yapay zeka terimi bağlam içinde tanımlanabiliyor ve bir arXiv özetinin ana iddiası 3 cümlede özetlenebiliyor.
- [ ] **Hesaplama Ortamı:** JupyterLab / VS Code çalışma ortamı, Markdown + LaTeX not alma düzeni ve temel Linux kabuk komutları doğrulandı.
- [ ] **Bilimsel Etik:** Atıf standartları (IEEE / BibTeX), tekrarlanabilirlik (random seed sabitleme) ve veri gizliliği ilkeleri benimsendi.
