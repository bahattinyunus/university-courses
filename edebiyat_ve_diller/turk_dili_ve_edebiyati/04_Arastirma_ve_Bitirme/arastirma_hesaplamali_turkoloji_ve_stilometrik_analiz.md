# 📜 Hesaplamalı Türkoloji, Artzamanlı Derlem Dilbilimi ve Stilometrik Yazarlık Analizi
### *İleri Düzey Dijital Beşeri Bilimler & Biçimsel Metin Bilimi Monografı (2026+)*

> **Odak Alanı:** Hesaplamalı Türkoloji, Burrows Delta Stilometrisi, Jensen-Shannon Iraksaması, Morfolojik Ağırlıklı N-Gram Modelleri
> *“Dil, bir milletin yüzyıllar boyunca ördüğü istatistiksel ve anlamsal hafıza dokusudur; stilometri ise bu dokunun görünmez parmak izini okuma sanatıdır.”*

---

## 📌 1. Giriş ve Kuramsal Temeller

**Hesaplamalı Türkoloji (Computational Turcology)**, Eski Türkçeden (Orhun ve Uygur metinleri) Karahanlı, Çağatay, Osmanlı Türkçesi ve Çağdaş Türkiye Türkçesine uzanan artzamanlı (diachronic) derlemleri nicel dilbilim, istatistiksel öğrenme ve nöral temsil kuramlarıyla inceleyen disiplinlerarası bir araştırma alanıdır. Türkçenin sondan eklemeli (agglutinative) morfolojik yapısı, ünlü uyumu kuralları ve serbest tümce dizilişi (SOV ağırlıklı pragmatik esneklik), Hint-Avrupa dilleri için geliştirilen standart kelime-frekansı (bag-of-words) yaklaşımlarının doğrudan uygulanmasını güçleştirmektedir.

Bu nedenle çağdaş stilometrik yazarlık atfı (authorship attribution) ve metin tarihlendirme çalışmaları; yalnızca yüzey biçim (surface form) sözcüklerine değil, **kök-ek ayrıştırmasına dayalı morfem dağılımlarına**, **fonolojik/ortografik karakter $n$-gramlarına**, **sözdizimsel bağımlılık ağaçlarına (dependency trees)** ve **bağlamsal alt-sözcük gömme (subword embedding)** uzaylarına dayanmaktadır. Özellikle el yazması geleneklerindeki müstensih (kopyalayıcı) katmanlarının yazarın özgün üslubundan ayrıştırılması, bilgi kuramsal metriklerin ve çok değişkenli istatistiksel mesafelerin birlikte kurgulanmasını zorunlu kılar.

---

## 📐 2. Matematiksel ve Biçimsel Modeller

### 2.1. Morfolojik Normalizasyonlu Burrows Delta ve Kosinüs Varyantı
Bir derlemdeki $M$ en sık gözlenen özellik (işlev sözcükleri, çekim ekleri veya karakter $n$-gramları) üzerinden her metin belgesi $D_j$, göreli frekans vektörü $f^{(j)} \in \mathbb{R}^M$ ile temsil edilir. Her özellik $i \in \{1, \dots, M\}$ için derlem ortalaması $\mu_i$ ve standart sapması $\sigma_i$ kullanılarak $z$-skoru dönüşümü yapılır:

$$z_i(D_j) = \frac{f_i(D_j) - \mu_i}{\sigma_i}, \quad \sigma_i = \sqrt{\frac{1}{N-1}\sum_{k=1}^{N} \left(f_i(D_k) - \mu_i\right)^2}$$

Klasik **Burrows Delta** ($L_1$-norm) ve yüksek boyutlu Türkoloji derlemlerinde üstün ayrımcılık gösteren **Kosinüs Delta (Evert Uzaklığı)** iki belge $D_a, D_b$ arasında şu biçimde tanımlanır:

$$\Delta_B(D_a, D_b) = \frac{1}{M} \sum_{i=1}^{M} \left| z_i(D_a) - z_i(D_b) \right|, \quad \Delta_{\cos}(D_a, D_b) = 1 - \frac{\mathbf{z}(D_a) \cdot \mathbf{z}(D_b)}{\|\mathbf{z}(D_a)\|_2 \|\mathbf{z}(D_b)\|_2}$$

### 2.2. Artzamanlı Kayma İçin Jensen-Shannon Iraksaması (JSD)
İki tarihsel döneme ($t_1, t_2$) veya farklı yazara ait olasılıksal dil modelleri $P$ ve $Q$ arasındaki simetrik ve sonlu bilgi kuramsal uzaklık, orta nokta dağılımı $M = \frac{1}{2}(P + Q)$ üzerinden Kullback-Leibler (KL) ıraksaması ile ölçülür:

$$D_{\text{JS}}(P \parallel Q) = \frac{1}{2} D_{\text{KL}}(P \parallel M) + \frac{1}{2} D_{\text{KL}}(Q \parallel M), \quad D_{\text{KL}}(P \parallel M) = \sum_{x \in \mathcal{V}} P(x) \log_2 \frac{P(x)}{M(x)}$$

Burada $0 \le D_{\text{JS}}(P \parallel Q) \le 1$ (taban 2 logaritmada) olup, $\sqrt{D_{\text{JS}}}$ bir gerçek metrik uzay özelliği taşır. Böylece artzamanlı sözcüksel-morfolojik sürüklenme (lexical-morphological drift) tekdüze bir eğri üzerinde izlenebilir.

### 2.3. TF-IDF Ağırlıklı Morfem Uzayı ve Yazarlık Sonsal Olasılığı
Eklemeli dillerde nadir yapım eklerinin ve kalıp bağlaçların ayrım gücünü korumak için belge $d$ içindeki morfem $m$ adına log-ölçekli TF-IDF ağırlığı hesaplanır:

$$w_{m,d} = \left(1 + \log \text{tf}_{m,d}\right) \cdot \log \left( \frac{N}{1 + \text{df}_m} \right)$$

Aday yazarlar kümesi $\mathcal{A} = \{A_1, \dots, A_K\}$ için gözlenen metin $X$'in yazarlık sonsal olasılığı, Dirichlet-Multinomial düzeltmeli Naive Bayes / log-doğrusal modelle kestirilir:

$$P(A_k \mid X) \propto P(A_k) \prod_{m \in X} \left( \frac{c(m, A_k) + \alpha}{\sum_{m' \in \mathcal{V}} c(m', A_k) + \alpha |\mathcal{V}|} \right)^{\text{tf}_{m,X}}$$

---

## 🏗️ 3. Sistem Mimarisi ve İşlem Hattı

Tarihsel el yazması transkripsiyonlarından artzamanlı stilometrik yazarlık atfı ve şecere (stemma) çıkarımı gerçekleştiren uçtan uca hesaplamalı Türkoloji işlem hattı aşağıda modellenmiştir:

```mermaid
flowchart TD
    A["Tarihsel Metin ve Transkripsiyon Derlemi<br/>(Orhun / Uygur / Osmanlıca / Çağdaş Türkçe)"] --> B["Ortografik Normalizasyon ve Transliterasyon<br/>(Arap-Latin / Runik Harf Eşleme)"]
    B --> C["İki Düzeyli Morfolojik Çözümleyici (FST)<br/>(Kök + Ek Dizilimi ve Belirsizlik Giderme)"]
    C --> D["Çok Katmanlı Özellik Çıkarımı<br/>(İşlev Sözcükleri, Morfem N-Gram, Karakter 4-Gram)"]
    D --> E["İstatistiksel Temsil Motoru<br/>(Z-Skoru Delta Vektörleri & TF-IDF & JSD)"]
    E --> F["Yazarlık Atfı ve Müstensih Ayrıştırma<br/>(Kosinüs Delta Kümeleme & SVM / Transformer)"]
    F --> G["Filogenetik Şecere ve Kronoloji Çıktısı<br/>(Güven Aralıkları ve Stilometrik Harita)"]
```

---

## 📊 4. Karşılaştırmalı Analiz Matrisi

Türkoloji metinlerinde yazarlık doğrulama, tarihlendirme ve müstensih tespiti görevlerinde kullanılan temel yöntemlerin kuramsal ve işlemsel karşılaştırması:

| Yöntem | Biçimsel Metrik / Model | Karmaşıklık | Türkçedeki Avantaj ve Kısıtlar |
| :--- | :--- | :---: | :--- |
| **Klasik Burrows Delta** | $L_1(\mathbf{z}_a, \mathbf{z}_b) / M$ | $\mathcal{O}(N \cdot M)$ | Kısa metinlerde yüksek kararlılık; eklemeli yapıda seyrek köklerden etkilenir. |
| **Kosinüs (Evert) Delta** | $1 - \cos(\mathbf{z}_a, \mathbf{z}_b)$ | $\mathcal{O}(N \cdot M)$ | Uzunluk farklarına karşı ölçek değişmezliği sağlar; $M \in [200, 1000]$ bandında en yüksek F1. |
| **Karakter $n$-Gram JSD** | $\frac{1}{2}[D_{\text{KL}}(P\|M)+D_{\text{KL}}(Q\|M)]$ | $\mathcal{O}(|\mathcal{V}_n|)$ | Ortografik gürültüye ve OCR/transkripsiyon hatalarına dayanıklıdır; bağlamsal anlamı ihmal eder. |
| **Morfem TF-IDF + SVM** | $\arg\max_k \mathbf{w}_k^\top \boldsymbol{\phi}(d) + b_k$ | $\mathcal{O}(d_{\text{nz}} \cdot K)$ | Ek dizilimindeki (morpheme chaining) yazar alışkanlıklarını yakalar; FST çözümleyici bağımlılığı vardır. |
| **Artzamanlı BERTurk / LLM** | Bağlamsal gizli katman ortalaması | $\mathcal{O}(L \cdot T^2 \cdot d)$ | Anlamsal ve sözdizimsel nüansları yakalar; tarihsel lehçelerde alan kayması (domain shift) riski taşır. |

---

## 💻 5. Referans Python Uygulaması

Aşağıdaki referans Python modülü, normalleştirilmiş metin örneklemleri üzerinde **Burrows Delta**, **Kosinüs Delta** ve **Jensen-Shannon Iraksaması (JSD)** hesaplamalarını eşzamanlı yürüten bir stilometrik analiz motorunu gerçekleştirmektedir:

```python
"""
Hesaplamalı Türkoloji İçin Stilometrik Analiz Motoru:
Burrows Delta, Kosinüs Delta ve Jensen-Shannon Iraksaması (JSD)
"""
from collections import Counter
from dataclasses import dataclass
import math
from typing import Dict, List, Sequence, Tuple


@dataclass(frozen=True)
class StylometricScore:
    candidate_author: str
    burrows_delta: float
    cosine_delta: float
    js_divergence: float


class TurkicStylometryAnalyzer:
    def __init__(self, max_features: int = 150, smoothing_eps: float = 1e-9) -> None:
        self.max_features = max_features
        self.eps = smoothing_eps
        self.vocab: List[str] = []
        self.means: Dict[str, float] = {}
        self.stds: Dict[str, float] = {}

    @staticmethod
    def _tokenize(text: str) -> List[str]:
        cleaned = "".join(ch.lower() if ch.isalnum() or ch.isspace() else " " for ch in text)
        return [tok for tok in cleaned.split() if tok]

    def _rel_freq(self, tokens: Sequence[str]) -> Dict[str, float]:
        total = max(len(tokens), 1)
        counts = Counter(tokens)
        return {feat: counts.get(feat, 0) / total for feat in self.vocab}

    def fit(self, reference_corpus: Dict[str, str]) -> None:
        tokenized = {author: self._tokenize(txt) for author, txt in reference_corpus.items()}
        global_counts = Counter(tok for toks in tokenized.values() for tok in toks)
        self.vocab = [w for w, _ in global_counts.most_common(self.max_features)]

        doc_freqs = {author: self._rel_freq(toks) for author, toks in tokenized.items()}
        n_docs = len(doc_freqs)
        for feat in self.vocab:
            vals = [doc_freqs[a][feat] for a in doc_freqs]
            mean = sum(vals) / n_docs
            var = sum((v - mean) ** 2 for v in vals) / max(n_docs - 1, 1)
            self.means[feat] = mean
            self.stds[feat] = math.sqrt(var) if var > 0.0 else 1.0

    def _z_vector(self, tokens: Sequence[str]) -> List[float]:
        rf = self._rel_freq(tokens)
        return [(rf[f] - self.means[f]) / self.stds[f] for f in self.vocab]

    def _prob_vector(self, tokens: Sequence[str]) -> List[float]:
        counts = Counter(tokens)
        raw = [counts.get(f, 0) + self.eps for f in self.vocab]
        total = sum(raw)
        return [v / total for v in raw]

    @staticmethod
    def _kl(p: Sequence[float], m: Sequence[float]) -> float:
        return sum(pi * math.log2(pi / mi) for pi, mi in zip(p, m) if pi > 0.0)

    def compare(self, unknown_text: str, reference_corpus: Dict[str, str]) -> List[StylometricScore]:
        unk_toks = self._tokenize(unknown_text)
        z_unk = self._z_vector(unk_toks)
        p_unk = self._prob_vector(unk_toks)
        results: List[StylometricScore] = []

        for author, text in reference_corpus.items():
            ref_toks = self._tokenize(text)
            z_ref = self._z_vector(ref_toks)
            p_ref = self._prob_vector(ref_toks)

            b_delta = sum(abs(a - b) for a, b in zip(z_unk, z_ref)) / len(self.vocab)
            dot = sum(a * b for a, b in zip(z_unk, z_ref))
            norm_u = math.sqrt(sum(a * a for a in z_unk)) or 1.0
            norm_r = math.sqrt(sum(b * b for b in z_ref)) or 1.0
            c_delta = 1.0 - (dot / (norm_u * norm_r))

            midpoint = [0.5 * (pu + pr) for pu, pr in zip(p_unk, p_ref)]
            jsd = 0.5 * self._kl(p_unk, midpoint) + 0.5 * self._kl(p_ref, midpoint)

            results.append(StylometricScore(author, b_delta, c_delta, jsd))

        return sorted(results, key=lambda s: s.cosine_delta)
```

---

## 📚 6. Kanonik Bibliyografya ve Temel Eserler

1. **Burrows, J. (2002):** *“‘Delta’: A Measure of Stylistic Difference and a Guide to Likely Authorship”*, Literary and Linguistic Computing, 17(3), 267–287.
2. **Evert, S. et al. (2017):** *“Understanding and Explaining Delta Measures for Authorship Attribution”*, Digital Scholarship in the Humanities, 32(suppl_2), ii4–ii16.
3. **Oflazer, K. (1994):** *“Two-level Description of Turkish Morphology”*, Literary and Linguistic Computing, 9(2), 137–148.
4. **Lin, J. (1991):** *“Divergence Measures Based on the Shannon Entropy”*, IEEE Transactions on Information Theory, 37(1), 145–151.
5. **Stamatatos, E. (2009):** *“A Survey of Modern Authorship Attribution Methods”*, Journal of the American Society for Information Science and Technology, 60(3), 538–556.
6. **Koppel, M., Schler, J., & Argamon, S. (2009):** *“Computational Methods in Authorship Attribution”*, JASIST, 60(1), 9–26.
7. **Erdal, M. (2004):** *“A Grammar of Old Turkic”*, Brill Academic Publishers, Leiden.

---

## 🔬 7. Açık Araştırma Problemleri (2026+)

- **Çapraz-Alfabe Stilometrik Değişmezlik:** Göktürk, Uygur, Arap ve Latin harfli Türkoloji derlemlerinde ortografik dönüşümlerden bağımsız, salt morfosintaktik ve fonotaktik gömme uzaylarının inşa edilmesi.
- **Müstensih-Yazar Ayrıştırma (Scribal Stratification):** Aynı el yazmasının farklı varaklarında birden çok müstensihin yol açtığı imla ve bağlaç kaymalarının hiyerarşik Bayesçi gizli değişim noktası (changepoint) modelleriyle ayrıştırılması.
- **Büyük Dil Modellerinde Tarihsel Lehçe Halüsinasyonu:** Çağatayca ve Eski Anadolu Türkçesi gibi düşük kaynaklı (low-resource) dönemlerde üretken modellerin çağdaş Türkiye Türkçesi morfolojisine sızmasının (anachronistic leakage) ölçülmesi ve engellenmesi.
