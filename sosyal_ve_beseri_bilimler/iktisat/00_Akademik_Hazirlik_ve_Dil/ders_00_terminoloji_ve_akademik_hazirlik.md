[← Kademe](./README.md) · [📚 Bölüm](../README.md) · [🌌 UAOS Ana Sayfa](../../../readme.md)

# 📊 İktisadi Terminoloji, Matematiksel Notasyon ve Akademik Hazırlık

### *İktisat · Kademe 00 Ders ve Uygulama Modülü*

> *“İktisat, amaçlar ile alternatif kullanımları olan kıt araçlar arasındaki ilişki açısından insan davranışını inceleyen bilimdir.”* — **Lionel Robbins (1932)**

---

## 🎯 Modül Hedefi ve Kapsamı

Bu hazırlık modülü, iktisat biliminin çekirdek kavram dağarcığını (mikroiktisat, makroiktisat ve ekonometri ekseninde), iktisadi modellerde kullanılan standart matematiksel ve istatistiksel notasyonu ve uluslararası akademik atıf kurallarını sistematik biçimde kazandırır. Öğrenci, sözel iktisadi argümanları biçimsel değişkenlere dönüştürebilmeli ve birincil veri kaynaklarını (TÜİK, TCMB EVDS, FRED, World Bank WDI) tanımalıdır.

---

## 📖 Temel İktisat Terminolojisi (TR / EN / Klasik Köken)

| Türkçe Terim | İngilizce Karşılık | Köken / Notasyon | Analitik Tanım ve Kullanım Bağlamı |
| :--- | :--- | :--- | :--- |
| **Fırsat Maliyeti** | Opportunity Cost | Lat. *opportunitas* | Bir tercihte bulunulduğunda vazgeçilen en iyi ikinci alternatifin ekonomik değeri. |
| **Ceteris Paribus** | Ceteris Paribus | Lat. *diğer tüm koşullar sabitken* | İki değişken arasındaki nedensel etkiyi izole etmek için kullanılan varsayım. |
| **Marjinal Fayda** | Marginal Utility | $MU_x = \partial U / \partial x$ | Bir malın tüketimindeki bir birimlik artışın toplam faydada yarattığı ek değişim. |
| **Fiyat Esnekliği** | Price Elasticity of Demand | $\varepsilon_{d} = \frac{\partial Q / Q}{\partial P / P}$ | Fiyatlardaki yüzde değişime karşılık talep edilen miktardaki yüzde tepki ölçüsü. |
| **Pareto Etkinliği** | Pareto Efficiency | Vilfredo Pareto (1906) | Başka bir bireyin refahını azaltmadan kimsenin refahının artırılamadığı kaynak tahsisi. |
| **Dışsallık** | Externality | Piyasa Başarısızlığı | Bir ekonomik faaliyetin fiyat mekanizmasına yansımayan üçüncü taraf maliyet veya faydası. |
| **Gayri Safi Yurt İçi Hasıla** | Gross Domestic Product (GDP) | $Y = C + I + G + (X - M)$ | Belirli bir dönemde ülke sınırları içinde üretilen nihai mal ve hizmetlerin toplam piyasa değeri. |
| **Enflasyon / Deflasyon** | Inflation / Deflation | $\pi_t = (P_t - P_{t-1})/P_{t-1}$ | Fiyatlar genel düzeyindeki sürekli artış (enflasyon) veya sürekli düşüş (deflasyon). |
| **Reel vs. Nominal Değişken** | Real vs. Nominal | Fisher: $r \approx i - \pi^e$ | Enflasyondan arındırılmış satın alma gücü ölçüsü (reel) ile cari fiyatlarla ölçüm (nominal). |
| **İçsellik (Endojenite)** | Endogeneity | $\text{Cov}(X, u) \neq 0$ | Açıklayıcı değişkenin hata terimiyle ilişkili olması sonucu EKK tahmincisinin sapmalı kalması. |
| **Ahlaki Tehlike** | Moral Hazard | Asimetrik Bilgi | Sözleşme sonrası bir tarafın gizli eylem yoluyla karşı tarafın riskini artırması. |
| **Ters Seçim** | Adverse Selection | Akerlof (1970) | Sözleşme öncesi gizli bilgi nedeniyle düşük kaliteli ürün/risklerin piyasada baskın çıkması. |
| **Nash Dengesi** | Nash Equilibrium | John Nash (1950) | Diğer oyuncuların stratejileri sabitken hiçbir oyuncunun tek taraflı saparak kazancını artıramadığı durum. |
| **Toplam Faktör Verimliliği** | Total Factor Productivity (TFP) | Solow Artığı ($A$) | Sermaye ve emek birikimi dışındaki teknolojik ve kurumsal gelişmenin üretime katkısı. |

---

## ✍️ Akademik Atıf, JEL Kodları ve Biçimsel Notasyon

1. **JEL (Journal of Economic Literature) Sınıflandırması:** Her iktisat makalesi konusunu standart JEL kodlarıyla beyan eder (örn. `D11` Tüketici İktisadı, `E52` Para Politikası, `C26` Araç Değişkenler).
2. **Atıf Standardı:** İktisat dergilerinin büyük çoğunluğu *AEA (American Economic Association)* veya *Chicago Author-Date* stilini kullanır (örn. Acemoglu, Johnson ve Robinson, 2001).
3. **Standart İktisadi Notasyon Kuralları:**
   - **Stok vs. Akım:** Sermaye ($K_t$) ve servet ($W_t$) bir anlık *stok* büyüklüğüdür; gelir ($Y_t$), tüketim ($C_t$) ve yatırım ($I_t$) belirli bir döneme ait *akım* büyüklüğüdür.
   - **Üst İşaretler ve Alt İndisler:** Yıldız (`*`) denge değerini ($P^*, Q^*$), şapka (`^`) tahmini değeri ($\hat{\beta}$), nokta ($\dot{k} = dk/dt$) zaman türevini, üst `e` beklenen değeri ($\pi^e$) gösterir.
   - **Doğal Logaritma Yaklaşımı:** Küçük değişimler için $\Delta \ln X_t \approx (X_t - X_{t-1})/X_{t-1}$ (büyüme oranı) olarak kullanılır.

---

## ✅ Kademe 00 Önkoşul ve Hazırlık Kontrol Listesi

- [ ] **Matematik Altyapısı:** Çok değişkenli türev ($\partial f/\partial x$), Lagrange çarpanı ile kısıtlı optimizasyon ve temel matris cebiri ($A^{-1}$, transpoz) tekrar edildi.
- [ ] **Olasılık ve İstatistik:** Beklenen değer ($E[X]$), varyans, kovaryans, koşullu beklenti ($E[Y \mid X]$) ve hipotez testi ($t$-istatistiği, $p$-değeri) kavramları pekiştirildi.
- [ ] **Veri Kaynakları Okuryazarlığı:** TÜİK, TCMB EVDS, FRED (St. Louis Fed), IMF IFS ve World Bank WDI portallarından zaman serisi verisi çekme pratiği yapıldı.
- [ ] **Yazılım Hazırlığı:** Python (`pandas`, `statsmodels`, `numpy`) veya R / Stata ortamlarından en az biri yerel bilgisayarda kuruldu.
- [ ] **Terminoloji Hakimiyeti:** Yukarıdaki 14 çekirdek kavramın reel/nominal, stok/akım ve marjinal/ortalama ayrımları içselleştirildi.
