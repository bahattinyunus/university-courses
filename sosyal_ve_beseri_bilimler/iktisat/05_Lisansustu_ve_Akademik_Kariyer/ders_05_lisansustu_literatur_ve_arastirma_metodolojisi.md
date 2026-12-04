[← Kademe](./README.md) · [📚 Bölüm](../README.md) · [🌌 UAOS Ana Sayfa](../../../readme.md)

# 🎓 Lisansüstü İktisat Literatürü, Nedensel Çıkarım ve Araştırma Metodolojisi

### *İktisat · Kademe 05 Ders ve Uygulama Modülü*

> *“İktisatta ampirik devrim (‘Credibility Revolution’), araştırma tasarımını ekonometrik karmaşıklığın önüne koyarak nedensel sorulara inandırıcı yanıtlar vermeyi mümkün kıldı.”* — **Joshua Angrist & Jörn-Steffen Pischke (2010)**

---

## 🎯 Modül Hedefi

Bu lisansüstü modül, yüksek lisans ve doktora öğrencilerini modern iktisat araştırmasının kuramsal ve ampirik zirvesine hazırlar. Öğrenci; 20. ve 21. yüzyıl iktisadına yön veren kurucu makaleleri eleştirel olarak sentezleyebilmeli, **Potansiyel Sonuçlar (Rubin Nedensel Modeli)** çerçevesinde **DiD, IV ve RDD** stratejilerini tasarlayabilmeli ve "Top 5" uluslararası iktisat dergilerinin yayın standartlarını kavrayabilmelidir.

---

## 📚 Lisansüstü Çekirdek Okuma Listesi (Seminal Makaleler)

| Yazar ve Yıl | Makale / Eser Adı | İktisat Bilimine Kurucu Katkısı |
| :--- | :--- | :--- |
| **Kenneth J. Arrow & Gérard Debreu (1954)** | *"Existence of an Equilibrium for a Competitive Economy"* (*Econometrica*) | Sabit nokta teoremleriyle rekabetçi genel dengenin varlığını aksiyomatik olarak kanıtladı. |
| **George A. Akerlof (1970)** | *"The Market for 'Lemons'"* (*QJE*) | Asimetrik bilgi ve ters seçimin piyasaları nasıl çökerttiğini gösterdi; bilgi iktisadını kurdu. |
| **Robert E. Lucas Jr. (1976)** | *"Econometric Policy Evaluation: A Critique"* | **Lucas Eleştirisi:** Politika değişikliklerinin beklentileri değiştirdiğini göstererek mikro-temelli makroyu başlattı. |
| **Daniel Kahneman & Amos Tversky (1979)** | *"Prospect Theory: An Analysis of Decision under Risk"* (*Econometrica*) | Beklenen fayda kuramına alternatif olarak referans bağımlılığı ve kayıptan kaçınmayı modelledi. |
| **David Card & Alan B. Krueger (1994)** | *"Minimum Wages and Employment"* (*AER*) | Doğal deney ve Farkların Farkı (DiD) yöntemiyle uygulamalı mikroekonometride devrim yarattı. |
| **Daron Acemoglu, Simon Johnson & James Robinson (2001)** | *"The Colonial Origins of Comparative Development"* (*AER*) | Araç değişken (IV) stratejisiyle kurumsal kalitenin uzun dönem gelir üzerindeki nedensel etkisini tahmin etti. |
| **Joshua D. Angrist & Jörn-Steffen Pischke (2009)** | *Mostly Harmless Econometrics* | Modern nedensel çıkarım (IV, DiD, RDD, LATE) metodolojisinin lisansüstü rehberi. |

---

## 🔬 Modern Nedensel Çıkarım (Causal Inference) Metodolojisi

Potansiyel sonuçlar çerçevesinde $Y_i(1)$ müdahale altındaki, $Y_i(0)$ kontrol altındaki sonucu göstermek üzere bireysel nedensel etki $\tau_i = Y_i(1) - Y_i(0)$ doğrudan gözlemlenemez (*Temel Nedensel Çıkarım Sorunu*). Seçim yanlılığını (*selection bias*) ortadan kaldırmak için dört yarı-deneysel strateji kullanılır:

1. **Farkların Farkı (Difference-in-Differences — DiD):** Müdahale ve kontrol gruplarının zaman içindeki değişimlerini karşılaştırır. Kritik varsayım: **Paralel Trendler** (müdahale olmasaydı iki grubun eğilimi aynı kalırdı). Çok dönemli/kademeli tasarımlarda Callaway-Sant'Anna veya Sun-Abraham tahmincileri kullanılır.
2. **Araç Değişkenler (Instrumental Variables — IV / 2SLS):** Dışsal bir $Z$ aracı; **İlgililik** ($\text{Cov}(Z, D) \neq 0$) ve **Dışlama Kısıtı** ($\text{Cov}(Z, u) = 0$) koşullarını sağladığında yerel ortalama müdahale etkisini (**LATE**) tutarlı tahmin eder:
   $$\hat{\beta}_{\text{IV}} = \frac{\text{Cov}(Y, Z)}{\text{Cov}(D, Z)}$$
3. **Regresyon Süreksizliği Tasarımı (Regression Discontinuity Design — RDD):** Bir eşik değer $c$ (ör. burs notu, seçim barajı) etrafında atamanın keskin veya bulanık olarak değişmesinden yararlanır:
   $$\tau_{\text{RDD}} = \lim_{x \downarrow c} E[Y \mid X=x] - \lim_{x \uparrow c} E[Y \mid X=x]$$
4. **Yapısal Modelleme (Structural Estimation):** Politika dışı (*counterfactual*) refah analizleri için derin tercih/teknoloji parametrelerinin GMM veya MLE ile doğrudan tahmini.

---

## 🏛️ Uluslararası Zirve İktisat Dergileri ("Top 5" ve Alan Liderleri)

- **Top 5 Genel İktisat Dergileri:** *American Economic Review (AER)*, *Econometrica*, *Quarterly Journal of Economics (QJE)*, *Journal of Political Economy (JPE)*, *Review of Economic Studies (REStud)*.
- **Önde Gelen Alan Dergileri:** *Journal of Monetary Economics (JME)*, *Journal of Econometrics*, *Journal of Finance (JF)*, *Journal of Development Economics*, *Journal of Public Economics*, *AEJ: Applied Economics*.

---

## ✅ Lisansüstü Tez ve Yayın Hazırlık Kontrol Listesi

- [ ] **Nedensel Tanımlama (Identification):** Tezin ana regresyonunda içsellik (atlanmış değişken, eşanlılık, ölçüm hatası) tehditleri resmen haritalandı ve geçerli bir tanımlama stratejisi kuruldu.
- [ ] **Ön-Kayıt ve Replikasyon Paketi:** Deneysel/saha çalışmaları *AEA RCT Registry* sistemine kaydedildi; tüm veri temizleme ve tahmin kodları *AEA Data and Code Availability Policy* uyumlu hale getirildi.
- [ ] **NBER / CEPR Working Paper Takibi:** Tez konusundaki son 3 yılın çalışma tebliğleri taranarak özgün katkı (*marginal contribution*) netleştirildi.
- [ ] **Seminer ve Konferans Sunumu:** Çalışma en az bir hakemli kongrede (örn. EEA, Econometric Society, TEK veya İktisat Araştırmaları Sempozyumu) sunuldu.
- [ ] **Hakem Yanıt Dosyası (Referee Report):** Düzeltme taleplerine (*Revise & Resubmit*) yönelik madde madde yanıt stratejisi ve ek dayanıklılık tabloları hazırlandı.
