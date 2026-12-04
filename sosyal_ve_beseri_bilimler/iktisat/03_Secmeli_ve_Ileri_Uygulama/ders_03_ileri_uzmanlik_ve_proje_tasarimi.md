[← Kademe](./README.md) · [📚 Bölüm](../README.md) · [🌌 UAOS Ana Sayfa](../../../readme.md)

# 🚀 İleri İktisat Uzmanlıkları: Davranışsal İktisat, Para Politikası ve Mekanizma Tasarımı

### *İktisat · Kademe 03 Ders ve Uygulama Modülü*

> *“İktisatçılar yalnızca piyasaları analiz eden gözlemciler değil; bazen o piyasaları baştan tasarlayan mühendislerdir.”* — **Alvin E. Roth (Nobel İktisat Ödülü, 2012)**

---

## 🎯 Modül Hedefi

Bu ileri düzey seçmeli ve proje modülü, öğrencileri iktisadın çağdaş sınır alanlarında uzmanlaştırmayı ve gerçek veriyle ampirik bir politika modeli veya kurumsal mekanizma tasarımı geliştirmeyi amaçlar. Öğrenciler; **Davranışsal İktisat**, **Merkez Bankacılığı ve Para Politikası**, **Mekanizma Tasarımı ve Piyasa Mühendisliği** veya **Kalkınma ve Kurumsal İktisat** hatlarından birinde bitirme projesi yürütür.

---

## 🧭 İleri Uzmanlık Hatları ve Karşılaştırmalı Matris

| Uzmanlık Hattı | Çekirdek Kuramlar ve Problemler | Biçimsel / Ampirik Araçlar | Gerçek Dünya Uygulaması |
| :--- | :--- | :--- | :--- |
| **Davranışsal İktisat** | Beklenti Kuramı (*Prospect Theory*), kayıptan kaçınma, hiperbolik iskonto, sınırlı rasyonalite, dürtme (*nudge*). | Laboratuvar/saha deneyleri (RCT), yapısal parametre tahmini ($\lambda, \beta, \delta$). | Emeklilik otomatik katılımı, vergi uyumu, tüketici finansı tasarımı. |
| **Para Politikası & Makrofinans** | Taylor Kuralı, enflasyon hedeflemesi, zaman tutarsızlığı (Kydland-Prescott), finansal istikrar ve kur geçişkenliği. | DSGE modelleri, SVAR (Yapısal VAR), yerel projeksiyonlar (Jordà LP). | Merkez bankası faiz kararları, makro-ihtiyati regülasyonlar. |
| **Mekanizma Tasarımı & İhale** | Teşvik uyumluluğu (*Incentive Compatibility*), VCG mekanizması, Vickrey ihalesi, Gale-Shapley eşleştirme. | Bayesçi Nash Dengesi, Açıklama İlkesi (*Revelation Principle*). | Spektrum ihaleleri, dijital reklam açık artırmaları, okul/organ eşleştirme. |
| **Kalkınma & Kurumsal İktisat** | Kapsayıcı vs. sömürücü kurumlar, yoksulluk tuzakları, beşeri sermaye ve kamu hizmeti sunumu. | Farkların Farkı (DiD), Araç Değişken (IV), Süreksizlik Tasarımı (RDD). | Mikro-kredi programları, eğitim ve sağlık sübvansiyon değerlendirmesi. |

---

## 🧮 Seçilmiş İleri Biçimsel Çerçeveler

### 1. Para Politikasında Taylor Kuralı
Merkez bankasının kısa vadeli politika faiz oranı ($i_t$) tepki fonksiyonu:
$$i_t = r^* + \pi_t + \phi_\pi (\pi_t - \pi^*) + \phi_y (y_t - \bar{y}_t)$$
**Taylor İlkesi:** Enflasyon beklentilerini çıpalamak için merkez bankasının nominal faizi enflasyondaki artıştan daha fazla artırması gerekir ($\phi_\pi > 0 \implies \partial i_t / \partial \pi_t = 1 + \phi_\pi > 1$).

### 2. Davranışsal İktisatta Yarı-Hiperbolik İskonto ($\beta$-$\delta$ Modeli)
$$U_t = u(c_t) + \beta \sum_{k=1}^{T-t} \delta^k u(c_{t+k}), \qquad 0 < \beta < 1,\; 0 < \delta \le 1$$
$\beta < 1$ parametresi "şimdi yanlılığını" (*present bias*) ve dinamik tutarsızlığı (erteleme ve düşük tasarruf davranışını) yakalar.

---

## 🏗️ Bitirme Projesi: Ampirik Politika Modeli Tasarımı ve Rubriği

Öğrenciler, gerçek makroekonomik veya mikro düzeyde panel/kesit verisi kullanarak **tekrarlanabilir (reproducible)** bir ampirik araştırma ve politika raporu (Kod + Veri Defteri + 4.000 kelimelik makale) teslim eder.

### Proje Bileşenleri
1. **Politika Sorusu ve Kuramsal Mekanizma:** Net tanımlanmış nedensel soru (ör. *"Asgari ücret artışının kayıt dışı istihdam üzerindeki etkisi"* veya *"Faiz koridoru değişikliklerinin kredi büyümesine aktarımı"*).
2. **Tanımlama Stratejisi (Identification):** Korelasyondan nedenselliğe geçiş için seçilen yöntem (DiD, IV, SVAR veya RDD) ve temel varsayımların (paralel trend, dışlama kısıtı) savunulması.
3. **Ampirik Analiz ve Dayanıklılık (Robustness):** Ana tahmin sonuçları, alt-örneklem testleri, plasebo kontrolleri ve görselleştirmeler.
4. **Politika Önerisi ve Refah Analizi:** Bulguların kamu/merkez bankası/piyasa tasarımı açısından maliyet-fayda değerlendirmesi.

### Değerlendirme Rubriği

| Değerlendirme Ölçütü | Ağırlık | Üstün Başarı (90–100) Göstergesi |
| :--- | :---: | :--- |
| **Kuramsal Çerçeve ve Politika Önemi** | %20 | Soru iktisadi kuramla güçlü biçimde bağlanır; mekanizma açıktır. |
| **Tanımlama Stratejisi ve Ekonometrik Titizlik** | %35 | İçsellik tehditleri dürüstçe ele alınır; güçlü dayanıklılık testleri sunulur. |
| **Kod Kalitesi ve Tekrarlanabilirlik** | %25 | Temiz, belgelenmiş Python/R/Stata akışı; tek komutla tabloları üretir. |
| **Yorumlama ve Akademik Sunum** | %20 | İstatistiksel anlamlılık ile *iktisadi büyüklük* ayrılır; akıcı raporlama. |
