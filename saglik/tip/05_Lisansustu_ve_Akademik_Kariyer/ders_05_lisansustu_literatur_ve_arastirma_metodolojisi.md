[← Kademe](./README.md) · [📚 Bölüm](../README.md) · [🌌 UAOS Ana Sayfa](../../../readme.md)

# 🎓 Lisansüstü Tıp Literatürü, Biyoistatistik ve Klinik Araştırma Metodolojisi

### *Tıp · Kademe 05 Ders ve Uygulama Modülü*

> *“Yalnızca otoriteye dayanarak konuşan kişi aklını değil, hafızasını kullanıyordur; kanıt ise doğanın kendisine sorulan düzenli sorulardan doğar.”* — **Leonardo da Vinci**

---

## 🎯 Modülün Amacı

Kademe 05; tıpta uzmanlık (TUS sonrası), doktora (PhD) ve akademik hekimlik yolundaki araştırmacılar için tasarlanmıştır. Çığır açan klinik araştırmaları eleştirel gözle okumayı, randomize kontrollü çalışma (RKÇ) tasarlamayı, biyoistatistiksel modelleme yapmayı ve yüksek etki faktörlü dergilerde (*NEJM, The Lancet, JAMA, BMJ*) yayınlanabilir düzeyde tez üretmeyi öğretir.

---

## 🏛️ Tıp Tarihine Yön Veren Dönüm Noktası (Landmark) Çalışmaları

| Çalışma / Yayın | Dergi ve Yıl | Tasarım | Tıp Pratiğini Değiştiren Temel Bulgu |
| :--- | :--- | :--- | :--- |
| **Framingham Heart Study** | *AJPH* (1948–günümüz) | Prospektif Kohort | Hipertansiyon, sigara ve hiperkolesteroleminin kardiyovasküler risk faktörü olduğunu kanıtladı |
| **ISIS-2 Trial** | *The Lancet* (1988) | Çok Merkezli RKÇ | Akut miyokard enfarktüsünde aspirin + streptokinazın mortaliteyi dramatik biçimde azalttığını gösterdi |
| **4S (Scandinavian Simvastatin)** | *The Lancet* (1994) | Çift Kör RKÇ | Statin tedavisinin koroner kalp hastalığında tüm nedenlere bağlı mortaliteyi düşürdüğünü ispatladı |
| **DCCT / UKPDS** | *NEJM / Lancet* (1993, 1998) | Prospektif RKÇ | Tip 1 ve Tip 2 diyabette yoğun glisemik kontrolün mikrovasküler komplikasyonları azalttığını ortaya koydu |
| **RECOVERY Trial** | *NEJM* (2020) | Uyarlanabilir Platform RKÇ | Oksijen gereksinimi olan COVID-19 hastalarında deksametazonun 28 günlük mortaliteyi azalttığını kanıtladı |

---

## 📊 Kanıt Piramidi, Tasarım ve Uluslararası Raporlama Standartları

Klinik araştırmalarda metodolojik şeffaflık **EQUATOR Network** kılavuzları ile güvence altına alınır:

1. **Randomize Kontrollü Çalışmalar (RKÇ) — CONSORT:** Seçim yanlılığını (*selection bias*) ortadan kaldırmak için gizli tahsis (*allocation concealment*), çift/üçlü körleme ve **Tedavi Niyetine Göre Analiz (*Intention-to-Treat — ITT*)** esastır.
2. **Sistematik Derleme ve Meta-Analiz — PRISMA 2020:** En az iki bağımsız değerlendirici tarafından literatür taraması, heterojenite testi ($I^2$ istatistiği), orman grafiği (*forest plot*) ve yayın yanlılığı için huni grafiği (*funnel plot*) zorunludur.
3. **Gözlemsel Çalışmalar (Kohort, Vaka-Kontrol, Kesitsel) — STROBE:** Karıştırıcı değişkenler (*confounders*) çok değişkenli regresyon veya eğilim skoru eşleştirmesi (*propensity score matching*) ile kontrol edilir.

### Temel Biyoistatistiksel Ölçütler
- **Göreli Risk (RR) ve Odds Oranı (OR):** Kohort ve RKÇ'lerde RR, vaka-kontrol çalışmalarında OR kullanılır.
- **Tedavi Edilmesi Gereken Sayı (NNT):** Mutlak risk azalmasının (ARR) tersidir:
  $$\text{NNT} = \frac{1}{\text{ARR}} = \frac{1}{\text{CER} - \text{EER}}$$
- **Sağkalım Analizi:** Zaman-olay verilerinde **Kaplan-Meier** eğrileri, gruplar arası karşılaştırmada *Log-rank* testi ve çok değişkenli analizde **Cox Orantılı Tehlikeler (Hazard Ratio)** modeli uygulanır.
- **Örneklem Büyüklüğü ve İstatistiksel Güç:** Genellikle Tip I hata $\alpha = 0{,}05$ ve güç $1 - \beta \ge 0{,}80$ hedeflenerek çalışma başlamadan önce *a priori* güç analizi yapılır.

---

## ✅ Uzmanlık / Doktora Tezi Metodolojik Kontrol Listesi

- [ ] Araştırma sorusu **FINER** (*Feasible, Interesting, Novel, Ethical, Relevant*) ve **PICO** ölçütlerine göre tanımlandı.
- [ ] Klinik Araştırmalar Etik Kurulu onayı alındı ve RKÇ ise **ClinicalTrials.gov** kaydı yapıldı.
- [ ] Örneklem büyüklüğü ve istatistiksel analiz planı (SAP) veri toplama öncesinde donduruldu.
- [ ] Verilerin normal dağılım varsayımı (Shapiro-Wilk) test edilerek parametrik/non-parametrik test seçimi gerekçelendirildi.
- [ ] Güven aralıkları (%95 CI) yalnızca $p$-değeri yerine klinik anlamlılık (*minimal clinically important difference*) ile birlikte raporlandı.
- [ ] Makale taslağı hedef derginin EQUATOR kontrol listesine (CONSORT/STROBE/PRISMA) göre denetlendi.
