[← Kademe](./README.md) · [📚 Bölüm](../README.md) · [🌌 UAOS Ana Sayfa](../../../readme.md)

# 🎓 Lisansüstü Matematik Literatürü ve Araştırma Metodolojisi

### *Matematik · Kademe 05 Ders ve Uygulama Modülü*

> *“İyi bir araştırma problemi, çözüldüğünde yalnızca bir soruyu kapatmaz; ardında on yeni sorunun kapısını açar.”* — **David Hilbert (parafraz)**

---

## 1. Lisansüstü Çekirdek Okuma Listesi (Seminal Makaleler ve Monografiler)

Yüksek lisans ve doktora düzeyinde araştırma kültürünü kazanmak için yalnızca ders kitapları yetmez; alanın yönünü değiştiren kurucu metinlerin doğrudan okunması gerekir:

1. **B. Riemann (1859)**, *Über die Anzahl der Primzahlen unter einer gegebenen Größe* — Analitik sayılar kuramını ve Riemann Zeta fonksiyonunun karmaşık uzantısını başlatan 8 sayfalık kurucu makale.
2. **A. N. Kolmogorov (1933)**, *Grundbegriffe der Wahrscheinlichkeitsrechnung* — Olasılık kuramını ölçü kuramı (Lebesgue integrali) temeline oturtan aksiyomatik monografi.
3. **S. Eilenberg & S. Mac Lane (1945)**, *General Theory of Natural Equivalences* (*Trans. AMS*) — Kategori kuramı, funktor ve doğal dönüşüm kavramlarını literatüre kazandıran çalışma.
4. **J. Nash (1950)**, *Equilibrium Points in N-Person Games* (*PNAS*) — Kakutani sabit nokta teoreminin oyun kuramına zarif uygulaması.
5. **J.-P. Serre (1955)**, *Faisceaux Algébriques Cohérents (FAC)* (*Annals of Mathematics*) — Demet kohomolojisini cebirsel geometriye yerleştiren dönüm noktası.
6. **A. Wiles (1995)**, *Modular Elliptic Curves and Fermat's Last Theorem* (*Annals of Mathematics*) — Fermat'nın Son Teoremi'nin modülerlik üzerinden modern ispat mimarisi.
7. **M. Atiyah & I. G. Macdonald (1969)**, *Introduction to Commutative Algebra* — Lisansüstü cebir ve geometri için özlü başucu monografisi.

---

## 2. Matematiksel Araştırma ve İspat Metodolojisi

Özgün bir teorem keşfetmek ve yayımlamak şu sistematik döngüyü izler:

- **Problem İndirgeme ve Özel Durum Analizi:** Genel bir varsayımı ($n$ boyutlu manifold veya keyfi $G$ grubu) önce en küçük önemsiz olmayan durumlara ($n=2$, abelyen/nilpotent gruplar) indirgeyin.
- **Heuristik ve Bilgisayar Destekli Deney:** Örüntü yakalamak için `SageMath`, `PARI/GP` veya `GAP` ile küçük örnekleri tarayın; ancak sayısal gözlemi asla ispat yerine koymayın.
- **Literatür Taraması ve Ön-Baskı Takibi:** Yeni sonuçları günlük olarak `arXiv.org` (`math.AG`, `math.AP`, `math.NT`, `math.PR`) üzerinden, tarihsel ve hakemli atıf ağlarını ise **MathSciNet (AMS)** ve **zbMATH Open** üzerinden doğrulayın.
- **Hakemlik ve Revizyon Etiği:** Bir ispatta en ufak bir "açıktır ki" (*clearly / trivially*) ifadesi, gizli bir mantık hatasının en sık saklandığı yerdir; her adımı bağımsız bir meslektaş gözüyle sorgulayın.

---

## 3. Zirve Matematik Dergileri (Top-Tier Journals)

| Dergi Adı | Yayıncı / Kurum | Kapsam ve Profil |
| :--- | :--- | :--- |
| **Annals of Mathematics** | Princeton University & IAS | Tüm saf matematik alanlarında en yüksek seçicilikteki genel dergi |
| **Inventiones Mathematicae** | Springer | Çığır açıcı yeni teknikler sunan lider uluslararası araştırma dergisi |
| **Journal of the AMS (JAMS)** | American Mathematical Society | Saf ve uygulamalı matematiğin en prestijli seçkin çalışmaları |
| **Acta Mathematica** | Institut Mittag-Leffler | Uzun, derinlikli ve kapsamlı araştırma makaleleri |
| **Publications Mathématiques de l'IHÉS** | IHÉS (Fransa) | Cebirsel geometri, sayılar kuramı, dinamik sistemler ve matematiksel fizik |
| **Communications on Pure and Applied Mathematics** | Courant Institute (NYU) | Kısmi türevli denklemler, analiz ve uygulamalı matematikte zirve |

---

## 4. Lisansüstü Tez ve Makale Kontrol Listesi

- [ ] Araştırma problemi literatürdeki güncel açık sorularla (`arXiv` & `MathSciNet`) ilişkilendirildi.
- [ ] Ana teoremlerin tüm hipotezleri minimal ve kesin biçimde ifade edildi; sınır durumları test edildi.
- [ ] Kullanılan tüm yardımcı lemmaların kaynakları tam atıf (`BibTeX` / `amsrefs`) ile doğrulandı.
- [ ] Tez/makale metni `amsart` veya üniversite $\LaTeX$ şablonu ile sıfır uyarı verecek şekilde derlendi.
- [ ] İspat adımları en az bir seminer sunumunda (veya çalışma grubunda) bağımsız eleştiriye açıldı.
- [ ] Varsa eşlik eden `SageMath` / `Lean 4` doğrulama kodları açık arşiv (Zenodo / GitHub) DOI'si ile eklendi.
