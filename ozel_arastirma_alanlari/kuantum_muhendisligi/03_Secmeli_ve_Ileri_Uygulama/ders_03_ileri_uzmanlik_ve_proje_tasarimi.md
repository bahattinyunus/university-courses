[← Kademe](./README.md) · [📚 Bölüm](../README.md) · [🌌 UAOS Ana Sayfa](../../../readme.md)

# 🚀 İleri Uzmanlık ve Proje Tasarımı: Yüzey Kodları (QEC), Varyasyonel Algoritmalar ve Kriyojenik Kontrol

### *Kuantum Mühendisliği · Kademe 03 Ders ve Uygulama Modülü*

> *“Kuantum hata düzeltme olmadan kuantum bilgisayarlar yalnızca kırılgan fizik deneyleridir; hata düzeltme ile ölçeklenebilir bir hesaplama mimarisine dönüşürler.”* — **Austin G. Fowler**

---

## 🎯 İleri Uzmanlaşma Parkurları

Kademe 03, ideal gürültüsüz devrelerden çıkıp **gerçekçi gürültü kanalları, topolojik hata düzeltme, hibrit NISQ algoritmaları ve kriyojenik donanım kontrolü** üzerine yoğunlaşır.

### Parkur A — Kuantum Hata Düzeltme (Surface Codes & Stabilizer Formalism)
- **Stabilizatör Kodları:** Veri kübitlerinin doğrudan ölçülmeden $X$ ve $Z$ tipi yardımcı (ancilla) kübitler aracılığıyla hata sendromlarının çıkarılması.
- **Yüzey Kodu (Surface Code):** 2D en yakın komşu (nearest-neighbor) ızgarada $\sim\%1$ gibi yüksek fiziksel hata eşiğine ($p_{\text{th}}$) sahip topolojik kod. Kod uzaklığı $d$ arttıkça mantıksal hata oranı üstel olarak düşer:
  $$p_L \propto \left(\frac{p}{p_{\text{th}}}\right)^{(d+1)/2}$$
- **Kod Çözme (Decoding):** Minimum Ağırlıklı Mükemmel Eşleme (**MWPM**, `PyMatching`) ve Union-Find dekoderlerinin gerçek zamanlı gecikme (latency $< 1\,\mu\text{s}$) altında analizi.

### Parkur B — NISQ Hibrit Algoritmalar (VQE & QAOA) ve Hata Azaltma
- **VQE (Variational Quantum Eigensolver):** Moleküler Hamiltonyen $H$'nin temel durum enerjisinin $E(\theta) = \langle \psi(\theta) \rvert H \lvert \psi(\theta) \rangle \ge E_0$ varyasyonel ilkesiyle klasik optimizatör döngüsünde bulunması.
- **QAOA:** Max-Cut gibi kombinatoryal optimizasyon problemlerinin parametrik devrelerle çözümü ve Sıfır-Gürültü Ekstrapolasyonu (ZNE) ile hata azaltma (Error Mitigation).

### Parkur C — Kriyojenik Mikrodalga Kontrol Yığını
- **10 mK Seyreltme Buzdolabı:** 300 K oda sıcaklığından 4 K, 800 mK ve 10 mK karıştırma odasına inen zayıflatıcı (attenuator) ve izolatör zinciri; DRAG darbeleriyle $\lvert 1 \rangle \to \lvert 2 \rangle$ sızıntı bastırması.

---

## ⚖️ Donanım Platformu ve Yaklaşım Ödünleşim Matrisi

| Platform / Yaklaşım | Kapı Hızı | Koherens ($T_2$) | Bağlantı Topolojisi | Ölçekleme Darboğazı | Öne Çıkan Kullanım |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Süperiletken Transmon** | Çok Hızlı ($20\text{–}50\text{ ns}$) | Orta ($100\text{–}500\,\mu\text{s}$) | 2D En Yakın Komşu | 10 mK kriyojenik kablolama & ısı yükü | Yüzey kodu QEC, hızlı döngülü devreler |
| **Tuzak İyon (Trapped Ion)** | Yavaş ($10\text{–}200\,\mu\text{s}$) | Çok Uzun ($1\text{–}60\text{ s}$) | Tam Bağlı (All-to-All) | Lazer adresleme ve iyon taşıma (shuttling) | Yüksek sadakatli derin devreler, qLDPC |
| **Nötral Atom (Rydberg)** | Orta ($\sim 1\,\mu\text{s}$) | Uzun ($0.1\text{–}1\text{ s}$) | Yeniden Yapılandırılabilir | Atom kaybı ve yeniden doldurma süresi | Analog simülasyon, transversel mantıksal kapılar |
| **Fotonik (Lineer Optik)** | Işık Hızı | Oda Sıcaklığı (Kayıp odaklı) | Ağ / Fiber Tabanlı | Foton kaybı ve deterministik kapı zorluğu | Kuantum iletişim, füzyon tabanlı hesaplama |

---

## 🏗️ Uçtan Uca Bitirme / PoC Proje Planı

**Proje Başlığı:** *Stim ve PyMatching ile Döndürülmüş Yüzey Kodu (Rotated Surface Code) Hata Eşiği Analizi ve Gürültü Bütçesi Raporu*

### Sistem Mimarisi Aşamaları
1. **Devre ve Gürültü Modeli:** `Stim` kullanarak $d \in \{3, 5, 7\}$ uzaklıklı döndürülmüş yüzey kodu bellek deneylerinin (memory experiment) depolarizasyon ve ölçüm gürültüsü $p \in [10^{-3}, 2\times 10^{-2}]$ altında oluşturulması.
2. **Sendrom Örnekleme ve Kod Çözme:** Her $(d, p)$ çifti için en az $10^5$ atışta (shot) dedektör sendromlarının örneklenmesi ve `PyMatching` MWPM dekoderiyle mantıksal hata oranı $p_L$'nin hesaplanması.
3. **Eşik Tespiti ve Ölçekleme:** $p_L(p)$ eğrilerinin kesişim noktasından $p_{\text{th}}$ eşik değerinin çıkarılması ve $\Lambda = p_L(d) / p_L(d+2)$ hata bastırma faktörünün raporlanması.

```mermaid
flowchart LR
    A["Yüzey Kodu Devresi (d = 3, 5, 7)"] --> B["Devre-Düzeyi Gürültü Enjeksiyonu (p)"]
    B --> C["Stim Hızlı Stabilizatör Örnekleme"]
    C --> D["Sendrom Grafiği & PyMatching (MWPM)"]
    D --> E["Mantıksal Hata Oranı p_L ve Eşik p_th"]
```

---

## 📊 Değerlendirme Rubriği (100 Puan)

| Kriter | Ağırlık | Mükemmel Düzey (90–100) | Geliştirilmesi Gereken (<60) |
| :--- | :--- | :--- | :--- |
| **Fiziksel Gürültü Modeli Doğruluğu** | %25 | Tek/çift kübit kapı, sıfırlama ve ölçüm gürültüleri gerçekçi biçimde modellenmiş | Yalnızca ideal veya tek parametreli eksik model |
| **İstatistiksel Güvenirlik** | %25 | $p_L$ için Wilson/Binomial güven aralıkları çizilmiş, yeterli örneklem ($10^5+$) | Düşük örneklem, hata çubuğu eksikliği |
| **Eşik ve Ölçekleme Analizi** | %30 | $p_{\text{th}}$ ve $\Lambda$ faktörü nicel olarak doğrulanmış, kaynak tahmini yapılmış | Kesişim noktası veya fiziksel yorum eksik |
| **Kod Kalitesi ve Tekrarlanabilirlik** | %20 | Temiz Python paketi, sabit rastgele tohum (seed), eksiksiz dokümantasyon | Tekrarlanamayan betik veya eksik bağımlılıklar |
