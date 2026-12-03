# 🕌 İslam Felsefesi, Kelam Epistemolojisi ve Biçimsel Modal Mantık Modelleri
### *İleri İlahiyat, İslam Düşüncesi & Hesaplamalı Felsefe Monografı (2026+)*

> **Odak Alanı:** Kelam Epistemolojisi, Zamansal-Kiplik Mantık, Bayesçi İstidlal, Müteahhirin Mantık Biçimselleştirmesi
> *“Bilgi, yalnızca zihnin dış dünyaya pasif bir aynası değil; nazar, istidlal ve burhanın sıkı aksiyomatik örgüsüyle kurulan bir kesinlik mimarisidir.”*

---

## 📌 1. Giriş ve Kuramsal Temeller

**İslam Felsefesi (Meşşâî ve İşrâkî gelenekler)** ile **Kelâm Epistemolojisi (özellikle Fahreddin er-Râzî, Cüveynî ve Teftâzânî çizgisi)**, bilginin kaynağı (*esbâbü'l-ilm*: havâss-ı selîme, haber-i sâdık, akl-ı selîm), delalet kuramı ve nedensellik (illiyet vs. âdet/vesilecilik) konularında son derece gelişmiş biçimsel yapılar üretmiştir. Klasik İbn Sînâ mantığının zaman-kipli (*cihetli/muveccehe*) önermeleri, zorunluluk (*vücûb*), imkân (*imkân-ı âmm/hâs*) ve imkansızlık (*imtina*) kiplerini zamansal niteleyicilerle birleştirerek çağdaş **Kripke Semantiği** ve **Zamansal Kiplik Mantığın (Temporal Modal Logic)** tarihsel öncülüğünü yapmıştır.

2026+ araştırmalarında hesaplamalı ilahiyat ve biçimsel epistemoloji; klasik kelâm argümanlarını (ör. *Hudûs Delili*, *İmkân Delili*, *Temânu' Delili* ve *Haber-i Mütevâtir*'in kesinlik birikimi) modern **epistemik mantık ($S5$ / $KD45$)**, **Bayesçi nedensellik ağları (Causal DAGs)** ve **etkileşimli teorem ispatlayıcılar (Lean 4 / Coq)** aracılığıyla aksiyomatik olarak doğrulamayı hedeflemektedir. Bu yaklaşım, hem tarihsel metinlerdeki gizli örtük öncülleri (enthymemes) görünür kılmakta hem de klasik kelâmın tutarlılık sınırlarını matematiksel kesinlikle test etmektedir.

---

## 📐 2. Matematiksel ve Biçimsel Modeller

### 2.1. İbn Sînâcı Zamansal-Kiplik Kripke Semantiği
Bir Kripke çerçevesi $\mathcal{F} = \langle W, T, R_W, \prec \rangle$ içinde mümkün dünyalar $w \in W$, zaman anları $t \in T$, erişilebilirlik bağıntısı $R_W \subseteq W \times W$ ve kronolojik sıralama $\prec$ tanımlanır. İbn Sînâ'nın mutlak zorunlu (*zarûriyye-i zâtiyye*) ve vakte bağlı zorunlu (*vaktiyye*) önermeleri şu doğruluk koşullarıyla biçimselleştirilir:

$$\mathcal{M}, (w, t) \models \Box_z \varphi \iff \forall w' \in W \, (w R_W w' \implies \forall t' \in T, \, \mathcal{M}, (w', t') \models \varphi)$$

$$\mathcal{M}, (w, t) \models \Diamond_h \varphi \iff \exists w' \in W \, \left(w R_W w' \land \mathcal{M}, (w', t) \models \varphi \land \mathcal{M}, (w', t) \models \Diamond \neg \varphi\right)$$

Burada $\Diamond_h$ (*imkân-ı hâs* — iki taraflı olumsallık), zorunlu varlık (*Vâcibü'l-Vücûd*) ile mümkün varlıklar (*mümkinât*) arasındaki ontolojik ayrımı keskinleştirir: $\neg \Box \varphi \land \neg \Box \neg \varphi$.

### 2.2. Haber-i Mütevâtir İçin Bayesçi Epistemik Yakınsama Modeli
Klasik kelâmda birbirinden bağımsız $n$ ravinin ($E_1, E_2, \dots, E_n$) yalan üzere birleşmesinin imkansızlığı (*tevâtür*), koşullu bağımsızlık altında Bayesçi olabilirlik oranı (likelihood ratio) çarpımıyla modellenir. Hadise doğruysa ($H=1$) ravilerin bildirme olasılığı $p_i = P(E_i=1 \mid H=1)$, hata/yalan oranı $q_i = P(E_i=1 \mid H=0)$ (burada $p_i > q_i$) olmak üzere:

$$\frac{P(H=1 \mid E_1, \dots, E_n)}{P(H=0 \mid E_1, \dots, E_n)} = \frac{P(H=1)}{P(H=0)} \prod_{i=1}^{n} \frac{p_i}{q_i} \implies \text{LogOdds}(H \mid \mathbf{E}) = \text{LogOdds}(H) + \sum_{i=1}^{n} \log \frac{p_i}{q_i}$$

$n \to N_{\text{tevâtür}}$ büyüdükçe $\sum_{i=1}^n \log(p_i/q_i)$ üstel biçimde artar ve $P(H=1 \mid \mathbf{E}) \to 1$ (*ilm-i zarûrî* eşiğine) yakınsar.

### 2.3. Eş'arî Âdet Kuramı ve Nedensel Müdahale Operatörü
Gazzâlî'nin sebep ($C$) ile sonuç ($E$) arasındaki zorunlu bağ eleştirisi, Pearl'ün *do-kalkülüsü* ile ifade edildiğinde; gözlenen korelasyon $P(E \mid C)$'nin ilahi tercih/irade gizli değişkeni $U_{\text{irâde}}$ üzerinden koşullandığı görülür:

$$P(E \mid do(C = c)) = \sum_{u} P(E \mid C = c, U_{\text{irâde}} = u) \, P(U_{\text{irâde}} = u)$$

Burada doğa yasalarının düzenli akışı (*sünnetullah / âdet*), $P(U_{\text{irâde}} = u_{\text{âdet}}) \approx 1 - \epsilon$ olasılık yoğunluğu ile tanımlanır; olağanüstü durum (*hârikulâde*) ise $\epsilon$ ağırlıklı rejim değişimi olarak tutarlı kalır.

---

## 🏗️ 3. Sistem Mimarisi ve İşlem Hattı

Klasik Arapça kelâm ve mantık metinlerinden biçimsel sembolik çıkarım ve model denetleme (model checking) gerçekleştiren sistem mimarisi:

```mermaid
flowchart TD
    A["Klasik Metin Derlemi<br/>(el-Mevâkıf / İşârât / Tehâfüt)"] --> B["Önerme ve Kıyas Ayrıştırıcısı<br/>(İbn Sînâcı Kip ve Zaman Etiketleme)"]
    B --> C["Biçimsel Mantık Çevirmeni<br/>(Modal S5 / Zamansal Kip / Epistemik KD45)"]
    C --> D["Tutarlılık ve Kripke Model Denetleyicisi<br/>(Olası Dünyalar Çizgesi Üzerinde Doğrulama)"]
    B --> E["Rivayet ve Delil Ağı Çıkarımı<br/>(İsnad Çizgesi ve Bağımsızlık Testi)"]
    E --> F["Bayesçi Tevâtür & Nedensellik Motoru<br/>(Log-Odds Güncelleme ve do-Kalkülüs)"]
    D --> G["Biçimsel İspat Raporu<br/>(Geçerlilik, Örtük Öncül ve Karşı-Model)"]
    F --> G
```

---

## 📊 4. Karşılaştırmalı Analiz Matrisi

İslam felsefesi ve kelâmındaki temel epistemolojik ve mantıksal yaklaşımların biçimsel sistemlerdeki karşılıkları:

| Gelenek / Kuram | Biçimsel Mantık / Model | Karmaşıklık | Epistemik Güç ve Sınırlar |
| :--- | :--- | :---: | :--- |
| **Aristotelesçi-Meşşâî Kıyas** | Birinci Derece Yüklem + Zorunluluk ($\Box$) | $\mathcal{O}(|\mathcal{V}|^3)$ (Kararlı) | Tümdengelimli kesinlik (*burhan*) sağlar; olumsal ve dereceli kanıta kapalıdır. |
| **İbn Sînâcı Zaman-Kipli Mantık** | $\langle W, T, R_W, \prec \rangle$ Kripke Çerçevesi | $\text{PSPACE-Tam}$ | Zaman ve kip etkileşimini (*dâime, vaktiyye*) çözer; model uzayı hızla büyür. |
| **Eş'arî Atomizm & Âdet** | Olasılıksal Nedensel Çizge ($do(C)$) | $\mathcal{O}(2^{|\text{Pa}|})$ | Fiziksel determinizmi reddetmeden bilimsel düzenliliği olasılıkla açıklar. |
| **Mütevâtir Bilgi Kuramı** | Bayesçi Bağımsız Tanık Birikimi | $\mathcal{O}(n)$ | Tarihsel ve naklî bilgide öznel önseli hızla yakınsatır; gizli ortak kaynak (*tedlîs*) varsa bozulur. |

---

## 💻 5. Referans Python Uygulaması

Aşağıdaki Python uygulaması, Kripke mümkün dünyalar semantiği üzerinde İbn Sînâcı **İmkân-ı Hâs (İki Taraflı Olumsallık)** ile **Zorunlu Varlık** ayrımını doğrulayan modal model denetleyiciyi ve **Haber-i Mütevâtir Bayesçi Yakınsama** motorunu bir arada sunmaktadır:

```python
"""
Kelam Epistemolojisi ve İbn Sînâcı Modal Mantık İçin Biçimsel Doğrulama Motoru:
1) Kripke Mümkün Dünyalar Model Denetleyicisi (Zorunluluk ve İmkân-ı Hâs)
2) Haber-i Mütevâtir Bayesçi Log-Odds Güncelleyici
"""
from dataclasses import dataclass
import math
from typing import Dict, Iterable, List, Set, Tuple


@dataclass(frozen=True)
class KripkeModel:
    worlds: Set[str]
    accessibility: Dict[str, Set[str]]
    valuation: Dict[str, Set[str]]  # önerme -> doğru olduğu dünyalar

    def holds(self, world: str, atom: str) -> bool:
        return world in self.valuation.get(atom, set())

    def necessary(self, world: str, atom: str) -> bool:
        """Zorunluluk (Vücûb): Erişilen tüm mümkün dünyalarda doğru."""
        return all(self.holds(w_p, atom) for w_p in self.accessibility.get(world, set()))

    def possible(self, world: str, atom: str) -> bool:
        """Genel İmkân (İmkân-ı Âmm): En az bir erişilen dünyada doğru."""
        return any(self.holds(w_p, atom) for w_p in self.accessibility.get(world, set()))

    def strictly_contingent(self, world: str, atom: str) -> bool:
        """İbn Sînâcı İmkân-ı Hâs: Ne zorunlu ne imkansız."""
        return self.possible(world, atom) and self.possible(world, f"not_{atom}")


def compute_mutawatir_posterior(
    prior_prob: float,
    witnesses: Iterable[Tuple[float, float]],
    certainty_threshold: float = 0.9999,
) -> Dict[str, float]:
    """
    Bağımsız ravilerin (p_i = doğruysa bildirme, q_i = yanlışsa bildirme)
    olasılıklarıyla Bayesçi sonsal kesinlik hesabı.
    """
    if not (0.0 < prior_prob < 1.0):
        raise ValueError("Önsel olasılık (0, 1) açık aralığında olmalıdır.")

    log_odds = math.log(prior_prob / (1.0 - prior_prob))
    witness_count = 0
    for p_true, q_false in witnesses:
        if not (0.0 < q_false < p_true <= 1.0):
            raise ValueError("Her ravi için 0 < q_false < p_true <= 1.0 sağlanmalıdır.")
        log_odds += math.log(p_true / q_false)
        witness_count += 1

    # Sayısal taşmayı önleyen sigmoid dönüşümü
    posterior = 1.0 / (1.0 + math.exp(-min(log_odds, 500.0)))
    return {
        "raviler": float(witness_count),
        "log_odds": log_odds,
        "sonsal_olasilik": posterior,
        "ilm_i_zaruri_mi": float(posterior >= certainty_threshold),
    }
```

---

## 📚 6. Kanonik Bibliyografya ve Temel Eserler

1. **İbn Sînâ (Avicenna):** *“el-İşârât ve't-Tenbîhât (Mantık Bölümü)”* ve *“eş-Şifâ: el-Kıyâs”* (Zaman-kipli önermeler kuramı).
2. **el-Gazzâlî, Ebû Hâmid:** *“Tehâfütü'l-Felâsife”* (17. Mesele: Nedensellik ve Âdet Eleştirisi) & *“Mi'yârü'l-İlm”*.
3. **er-Râzî, Fahreddin:** *“el-Metâlibü'l-Âliye”* ve *“Mantıku'l-Mülahhas”* (Müteahhirîn kelâm epistemolojisi).
4. **Rescher, N. (1963):** *“Studies in the History of Arabic Logic”*, University of Pittsburgh Press.
5. **Street, T. (2004):** *“Arabic Logic”*, Handbook of the History of Logic, Vol. 1: Greek, Indian and Arabic Logic, Elsevier.
6. **Hodges, W. (2013):** *“Ibn Sīnā on Analysis: 1. Proof Search”*, Lecture Notes in Computer Science / Logic and Philosophy.
7. **Pearl, J. (2009):** *“Causality: Models, Reasoning, and Inference”*, 2nd Edition, Cambridge University Press.

---

## 🔬 7. Açık Araştırma Problemleri (2026+)

- **Lean 4 / Isabelle Üzerinde Klasik Kelâm Aksiyomatiği:** *Hudûs* ve *İmkân* delillerinin gizli mereolojik varsayımlarının (sonsuz teselsülün imkansızlığı gibi) makinece denetlenebilir (machine-checked) ispat kütüphanelerine dönüştürülmesi.
- **İsnad Çizgelerinde Korelasyonlu Ravi Etkisi:** Birbirinden tamamen bağımsız olmayan (aynı hocadan veya aynı şehir ekolünden beslenen) ravilerin oluşturduğu yönlü döngüsüz çizgelerde (DAG) Bayesçi şişirilmiş kesinliğin (echo-chamber bias) düzeltilmesi.
- **Klasik Arapça Çok Anlamlılık İçin Nöro-Sembolik Çevirmen:** *Lafzî* ve *ma'nevî* müşterek kavramların bağlama göre otomatik olarak Kripke veya birinci derece mantık formüllerine dönüştürülmesi.
