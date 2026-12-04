[← Kademe](./README.md) · [📚 Bölüm](../README.md) · [🌌 UAOS Ana Sayfa](../../../readme.md)

# 📐 Matematiksel Terminoloji, Mantık Dili ve Akademik Hazırlık

### *Matematik · Kademe 00 Ders ve Uygulama Modülü*

> *“Matematik, doğanın yazıldığı dildir; ancak bu dili konuşabilmek için önce onun sözdizimini, niceleyicilerini ve ispat kurallarını kusursuzca kavramak gerekir.”* — **Galileo Galilei (uyarlama)**

---

## 1. Modülün Amacı ve Kapsamı

Bu hazırlık modülü, lisans düzeyindeki soyut matematik derslerine (Gerçel Analiz, Soyut Cebir, Topoloji) geçiş yapmadan önce öğrencinin **biçimsel mantık dilini**, **küme kuramsal notasyonu** ve **uluslararası İngilizce–Türkçe matematik literatürünü** akıcı biçimde okuyup yazabilmesini hedefler. Lise düzeyindeki işlemsel (hesaplamalı) matematik alışkanlığından, üniversite düzeyindeki **aksiyomatik ve ispat temelli** düşünme disiplinine geçişin temel köprüsüdür.

---

## 2. Çekirdek Matematik Terminolojisi (TR / EN Sözlük)

Aşağıdaki tablo, uluslararası ders kitaplarında (Rudin, Abbott, Tao, Dummit & Foote) ve Türkçe lisans müfredatında en sık karşılaşılan temel kavramların birebir karşılıklarını sunar:

| Türkçe Terim | İngilizce Karşılık | Biçimsel Sembol / Örnek | Kavramsal Açıklama |
| :--- | :--- | :--- | :--- |
| **Aksiyom (Belit)** | Axiom / Postulate | $\text{ZFC}, \text{PA}$ | İspatsız doğru kabul edilen kurucu önerme |
| **Teorem** | Theorem | $P \implies Q$ | Aksiyomlardan mantıksal çıkarımla ispatlanan ana sonuç |
| **Önsav (Lemma)** | Lemma | $\text{Zorn Lemması}$ | Daha büyük bir teoremi ispatlamak için kullanılan ara sonuç |
| **Sonuç (Koroler)** | Corollary | $\text{Teorem 1.2} \to \text{Sonuç}$ | Bir teoremden doğrudan ve kısa adımda elde edilen çıkarım |
| **Varsayım (Konjektür)** | Conjecture | $\text{Riemann Hipotezi}$ | Doğru olduğu öngörülen ancak henüz ispatlanmamış önerme |
| **Ancak ve Ancak** | If and only if (iff) | $P \iff Q$ | Çift yönlü mantıksal gereklilik ve yeterlilik koşulu |
| **Evrensel Niceleyici** | Universal Quantifier | $\forall x \in X$ | Kümedeki her eleman için önermenin sağlandığını belirtir |
| **Varoluşsal Niceleyici** | Existential Quantifier | $\exists! \, x \in X$ | En az bir (veya ünlem ile tek) elemanın varlığını bildirir |
| **Birebir (İnjektif)** | Injective (One-to-one) | $f(a)=f(b) \Rightarrow a=b$ | Farklı girdileri farklı çıktılara eşleyen fonksiyon |
| **Örten (Sürjektif)** | Surjective (Onto) | $f(X) = Y$ | Değer kümesindeki her elemanın en az bir ön görüntüsü vardır |
| **Eşleme (Bijeksiyon)** | Bijection | $f: X \xrightarrow{\sim} Y$ | Hem birebir hem örten; tersi tanımlı fonksiyon |
| **Denklik Bağıntısı** | Equivalence Relation | $x \sim y$ | Yansıyan, simetrik ve geçişli bağıntı; kümeyi sınıflara böler |
| **İyi Sıralama** | Well-Ordering | $(\mathbb{N}, \le)$ | Boş olmayan her alt kümenin en küçük elemana sahip olması |
| **Tümevarım** | Mathematical Induction | $P(0) \land (P(n)\Rightarrow P(n+1))$ | Doğal sayılar üzerinde sonsuz önerme ailesini ispat yöntemi |
| **Çelişkiyle İspat** | Proof by Contradiction | $\neg Q \implies \bot$ | Hükmün değillemesinden mantıksal çelişki türetme tekniği |

---

## 3. Notasyon, Sayı Kümeleri ve İspat Konvansiyonları

Matematiksel metinlerde belirsizliği ortadan kaldırmak için standart tipografik kurallar uygulanır:

- **Sayı Kümeleri (Blackboard Bold):** Doğal sayılar $\mathbb{N} = \{0, 1, 2, \dots\}$ (bazı metinlerde $0 \notin \mathbb{N}$ olarak belirtilir), tam sayılar $\mathbb{Z}$, rasyonel sayılar $\mathbb{Q}$, gerçel sayılar $\mathbb{R}$ ve karmaşık sayılar $\mathbb{C}$.
- **İspat Sonu İşaretleri:** Klasik Latince *Quod Erat Demonstrandum* (`Q.E.D.`) veya Halmos kutusu ($\blacksquare$ / $\square$).
- **Değilleme Kuralları (De Morgan ve Niceleyici Değillemesi):**

$$\neg(\forall x \in X, \; P(x)) \iff \exists x \in X, \; \neg P(x)$$

$$\neg(P \implies Q) \iff P \land (\neg Q)$$

- **Biçimsel Yazım Aracı:** Akademik ödevler, tezler ve makaleler için $\LaTeX$ (`amsmath`, `amsthm`, `amssymb`) kullanımı uluslararası standarttır.

---

## 4. Matematik Literatürü Okuma Stratejisi

Bir matematik ders kitabını veya makalesini roman gibi baştan sona pasif biçimde okumak verimsizdir. Önerilen **Üç Geçişli Aktif Okuma Protokolü**:

1. **Yapısal Tarama (1. Geçiş):** Yalnızca tanımları (*Definition*), teoremleri (*Theorem*) ve örnekleri okuyun. İspatları atlayın; teoremin hangi hipotezleri neden istediğini sorgulayın.
2. **İspat Yeniden İnşası (2. Geçiş):** Kitabı kapatın ve ana teoremin ispatını boş bir kağıda kendiniz kurmaya çalışın. Tıkandığınız noktada kitabın ispatından yalnızca *bir satır* ipucu alıp devam edin.
3. **Karşıt-Örnek Testi (3. Geçiş):** Teoremin hipotezlerinden birini kaldırın (örneğin *süreklilik* veya *tıkızlık* koşulunu silin) ve sonucun neden çöktüğünü gösteren bir karşıt-örnek (*counterexample*) üretin.

---

## 5. Kademe 01'e Geçiş Önkoşul Kontrol Listesi

- [ ] Doğruluk tabloları ile $P \implies Q$ ve karşıt tersi ($\neg Q \implies \neg P$) arasındaki eşdeğerliği gösterebiliyorum.
- [ ] Doğrudan ispat, karşıt tersle ispat, çelişkiyle ispat ve güçlü tümevarım yöntemleriyle özgün ispatlar yazabiliyorum.
- [ ] Küme işlemleri ($\cup, \cap, \setminus, \mathcal{P}(A), A \times B$) ve fonksiyonların ters görüntü ($f^{-1}(B)$) özelliklerini kanıtlayabiliyorum.
- [ ] Temel $\LaTeX$ belgesinde `theorem`, `proof` ve `align` ortamlarını kullanarak temiz bir ispat metni derleyebiliyorum.
- [ ] İngilizce bir matematik tanımını (örneğin $\varepsilon$–$\delta$ süreklilik tanımı) sözlük desteği olmadan çözümleyebiliyorum.

---

## 6. Önerilen Hazırlık Kaynakları

- **Daniel J. Velleman**, *How to Prove It: A Structured Approach* (Cambridge University Press) — Biçimsel mantık ve ispat mimarisi için başucu kitabı.
- **Richard Hammack**, *Book of Proof* (Açık erişimli) — Küme kuramı, bağıntılar, kardinalite ve sayılabilirlik için berrak giriş.
- **Ali Nesin**, *Sezgisel Kümeler Kuramı* & *Önermeler Mantığı* (Nesin Yayınevi) — Türkçe matematik dilini yetkinleştirmek için temel kaynaklar.
