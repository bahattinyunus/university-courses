# 🏺 Çivi Yazısı Epigrafisi, 3B Kil Tablet Taraması ve Derin Öğrenme ile Deşifrasyon
### *İleri Hesaplamalı Sümeroloji & Nöral Filoloji Monografı (2026+)*

> **Odak Alanı:** Çivi Yazısı Epigrafisi, Nöral İşaret Tanıma, Bayesçi Dizi Hizalama, Çizge Tabanlı Kırık Tamamlama
> *“Kil tabletler yalnızca antik Mezopotamya'nın muhasebe defterleri değil; üç boyutlu kama izlerine kazınmış insanlık tarihinin ilk kalıcı veri yapılarıdır.”*

---

## 📌 1. Giriş ve Kuramsal Temeller

**Çivi Yazısı Epigrafisi (Cuneiform Epigraphy)**, MÖ 4. binyıldan MS 1. yüzyıla dek Sümerce, Akadca, Hititçe ve Elamca gibi dilleri kaydetmek için kil tabletler üzerine kamış stilusla basılmış üç boyutlu kama izlerinin (wedges) okunması, sınıflandırılması ve eksik bölümlerinin onarılması bilimidir. Geleneksel epigrafi, yüksek çözünürlüklü el çizimleri ve uzman filologların bilişsel örüntü tanıma becerisine dayanırken; dünya müzelerinde bulunan yüz binlerce yayımlanmamış veya parçalanmış (fragmented) tablet, manuel deşifrasyon kapasitesini katbekat aşmaktadır.

2026+ perspektifinde **Hesaplamalı Sümeroloji**, Fotometrik Stereo (Photometric Stereo) ve yapılandırılmış ışık taramalarından elde edilen $2.5\text{D}/3\text{D}$ yüzey normallerini doğrudan **Çoklu Görevli Transformer Ağları**, **Saklı Markov Modelleri (HMM)** ve **Çizge Sinir Ağları (GNN)** ile birleştirir. Sümer çivi yazısının çok sesli (polyphonic) ve çok anlamlı (polysemous) doğası — tek bir işaretin bağlama göre hem logogram (ör. `DINGIR`), hem belirteç (determinative), hem de farklı hece değerleri taşıyabilmesi — görsel tanıma ile bağlamsal dil modellemesinin ortak olasılıksal çıkarım çerçevesinde çözülmesini gerektirir.

---

## 📐 2. Matematiksel ve Biçimsel Modeller

### 2.1. Fotometrik Stereo ile Kama Yüzeyi Normal Kestirimi
$K$ farklı bilinen ışık doğrultusu $\mathbf{l}_k \in \mathbb{R}^3$ ($k=1,\dots,K$) altında yakalanan piksel yoğunlukları $I_k(u,v)$, Lambertian yansıma modeli altında yüzey albedosu $\rho(u,v)$ ve birim yüzey normali $\mathbf{n}(u,v)$ ile ilişkilidir:

$$I_k(u,v) = \rho(u,v) \, \mathbf{l}_k^\top \mathbf{n}(u,v) \implies \mathbf{g}(u,v) = (\mathbf{L}^\top \mathbf{L})^{-1} \mathbf{L}^\top \mathbf{I}(u,v)$$

Burada $\mathbf{g} = \rho \mathbf{n}$ ve birim normal $\mathbf{n} = \mathbf{g} / \|\mathbf{g}\|_2$ olarak elde edilir; böylece kama başı (wedge head) ve kuyruk açıları gölge bağımlılığından kurtarılarak $3\text{B}$ geometrik gömme uzayına aktarılır.

### 2.2. Bayesçi ve Saklı Markov (HMM) İşaret-Okuma Dizi Hizalaması
Bir kil tablet satırından çıkarılan görsel işaret önerileri dizisi $\mathbf{O} = (o_1, o_2, \dots, o_T)$ verildiğinde, en olası Sümerce/Akadca okuma dizisi $\mathbf{S}^* = (s_1, s_2, \dots, s_T)$ Bayes kuralı ve birinci/ikinci mertebe Markov geçiş varsayımı altında maksimize edilir:

$$\mathbf{S}^* = \arg\max_{\mathbf{S}} P(\mathbf{S} \mid \mathbf{O}) = \arg\max_{\mathbf{S}} \prod_{t=1}^{T} \underbrace{P(o_t \mid s_t)}_{\text{Görsel Emisyon}} \cdot \underbrace{P(s_t \mid s_{t-1}, s_{t-2})}_{\text{Epigrafik Geçiş}}$$

Log-olasılık uzayında Viterbi dinamik programlama özyinelemesi, $t$ adımında durum $i \in \mathcal{S}$ için en iyi yol skorunu verir:

$$V_t(i) = \max_{j \in \mathcal{S}} \left[ V_{t-1}(j) + \log P(s_t = i \mid s_{t-1} = j) \right] + \log P(o_t \mid s_t = i)$$

### 2.3. Kırık Tablet Tamamlama İçin Çizge Epigrafisi ve Transformer Dikkat Ağı
Kama uçları düğüm ($v \in \mathcal{V}$), kesişim ve yönelimsel komşuluklar kenar ($e \in \mathcal{E}$) olarak modellendiğinde, kırık (lacuna) bölgedeki gizli işaret $s_{\text{mask}}$ için çapraz-modlu Transformer kodlayıcısı hem geometrik çizge gömmesini ($\mathbf{h}_v^{(G)}$) hem de iki yönlü bağlamsal metin penceresini ($\mathbf{c}_{\text{ctx}}$) koşullandırır:

$$P(s_{\text{mask}} = w \mid \mathcal{G}, \mathbf{c}_{\text{ctx}}) = \text{softmax}\left( \mathbf{W}_{\text{out}} \, \text{CrossAttn}\left(\mathbf{q}_{\text{lacuna}}, \left[\mathbf{H}^{(G)}; \mathbf{C}_{\text{ctx}}\right]\right) \right)_w$$

---

## 🏗️ 3. Sistem Mimarisi ve İşlem Hattı

Fiziksel kil tabletten çok modlu derin öğrenme deşifrasyonuna ve kırık metin onarımına uzanan epigrafik işlem hattı:

```mermaid
flowchart LR
    A["3B Kil Tablet Taraması<br/>(Fotometrik Stereo / RTI)"] --> B["Yüzey Normali ve Eğrilik Haritası<br/>(Kama Başı ve Kuyruk Geometrisi)"]
    B --> C["Kama Çizge Oluşturucu<br/>(Yönlü Kama Vektörleri G=(V,E))"]
    B --> D["Çok Ölçekli Görsel Kodlayıcı<br/>(ViT / ConvNeXt İşaret Önerisi)"]
    C --> E["Çizge Sinir Ağı (GATv2)<br/>(Dönem ve Yazıcı Üslup Gömümü)"]
    D --> F["Bayesçi HMM + Transformer Dekoder<br/>(Çok Sesli İşaret Belirsizlik Giderimi)"]
    E --> F
    F --> G["Transliterasyon, Normalizasyon ve Lacuna Önerisi<br/>(ATF Biçimi + Top-K Güven Skoru)"]
```

---

## 📊 4. Karşılaştırmalı Analiz Matrisi

Çivi yazısı işaret tanıma, transliterasyon ve kırık tamamlama yöntemlerinin epigrafik doğruluk ve hesaplama maliyeti açısından analizi:

| Yaklaşım | Çekirdek Formülasyon | Karmaşıklık | Epigrafik Güç ve Sınırlılıklar |
| :--- | :--- | :---: | :--- |
| **2B CNN İşaret Sınıflandırıcı** | $\text{softmax}(W \phi_{\text{CNN}}(I))$ | $\mathcal{O}(H \cdot W \cdot C)$ | Aydınlatma açısı değişimlerine duyarlı; aşınmış tabletlerde yüksek hata oranı. |
| **3B Kama Çizge Eşleme (GNN)** | $\mathbf{h}_v^{(l+1)} = \sigma\left(\sum_{u \in \mathcal{N}(v)} \alpha_{vu} W \mathbf{h}_u^{(l)}\right)$ | $\mathcal{O}(|\mathcal{V}| + |\mathcal{E}|)$ | Ölçek ve yazıcı el yazısı varyasyonlarına dirençli; ön kama bölümleme hatası yayılabilir. |
| **Viterbi HMM Dizileme** | $\arg\max_{\mathbf{S}} \prod_t P(o_t\|s_t) P(s_t\|s_{t-1})$ | $\mathcal{O}(T \cdot |\mathcal{S}|^2)$ | Dar bağlamda yorumlanabilir ve veri-verimli; uzun erimli sözdizimsel bağımlılıkları kaçırır. |
| **Çok Modlu Epigrafik Transformer** | $\text{CrossAttn}(Q_{\text{text}}, K_{\text{3D}}, V_{\text{3D}})$ | $\mathcal{O}(T^2 d + T N_p d)$ | Kırık tamamlama (lacuna) ve çok sesli okumalarda SOTA başarım; yüksek etiketli veri gereksinimi. |

---

## 💻 5. Referans Python Uygulaması

Aşağıdaki Python modülü, görsel işaret olasılıkları (emisyon) ile Sümerce/Akadca epigrafik geçiş matrisini birleştirerek çok sesli çivi yazısı işaret dizilerinin en olası okuma yolunu çözen **Log-Uzayı Viterbi Deşifrasyon Motorunu** uygulamaktadır:

```python
"""
Çivi Yazısı Epigrafisi İçin Log-Uzayı Viterbi İşaret-Okuma Hizalama Motoru
Çok sesli (polyphonic) işaretlerin bağlamsal transliterasyonunu çözer.
"""
import math
from typing import Dict, List, Sequence, Tuple


class CuneiformViterbiDecoder:
    def __init__(
        self,
        states: Sequence[str],
        initial_probs: Dict[str, float],
        transition_probs: Dict[str, Dict[str, float]],
        floor_prob: float = 1e-8,
    ) -> None:
        self.states = list(states)
        self.floor = floor_prob
        self.log_init = {s: math.log(max(initial_probs.get(s, floor_prob), floor_prob)) for s in self.states}
        self.log_trans: Dict[str, Dict[str, float]] = {}
        for prev_s in self.states:
            row = transition_probs.get(prev_s, {})
            self.log_trans[prev_s] = {
                curr_s: math.log(max(row.get(curr_s, floor_prob), floor_prob))
                for curr_s in self.states
            }

    def decode(self, visual_emissions: List[Dict[str, float]]) -> Tuple[List[str], float]:
        if not visual_emissions:
            return [], 0.0

        n_steps = len(visual_emissions)
        v_table: List[Dict[str, float]] = [{} for _ in range(n_steps)]
        backpointer: List[Dict[str, str]] = [{} for _ in range(n_steps)]

        # Başlangıç adımı (t = 0)
        for s in self.states:
            emit = math.log(max(visual_emissions[0].get(s, self.floor), self.floor))
            v_table[0][s] = self.log_init[s] + emit
            backpointer[0][s] = ""

        # Dinamik programlama özyinelemesi (t >= 1)
        for t in range(1, n_steps):
            obs = visual_emissions[t]
            for curr_s in self.states:
                emit = math.log(max(obs.get(curr_s, self.floor), self.floor))
                best_prev = max(
                    self.states,
                    key=lambda prev_s: v_table[t - 1][prev_s] + self.log_trans[prev_s][curr_s],
                )
                best_score = v_table[t - 1][best_prev] + self.log_trans[best_prev][curr_s] + emit
                v_table[t][curr_s] = best_score
                backpointer[t][curr_s] = best_prev

        # Geri izleme (Backtracking)
        last_state = max(self.states, key=lambda s: v_table[-1][s])
        best_total_log_prob = v_table[-1][last_state]
        path = [last_state]
        for t in range(n_steps - 1, 0, -1):
            last_state = backpointer[t][last_state]
            path.append(last_state)
        path.reverse()
        return path, best_total_log_prob
```

---

## 📚 6. Kanonik Bibliyografya ve Temel Eserler

1. **Mara, H., Krömker, S., Jakob, S., & Breuckmann, B. (2010):** *“GigaMesh and Gilgamesh — 3D Multiscale Integral Invariant Cuneiform Character Extraction”*, VAST International Symposium on Virtual Reality, Archaeology and Cultural Heritage.
2. **Bogacz, B., & Mara, H. (2020):** *“Period Classification of 3D Cuneiform Tablets with Geometric Neural Networks”*, International Conference on Frontiers in Handwriting Recognition (ICFHR).
3. **Lazar, K., Sarel, B., & Gordin, S. (2021):** *“Filling the Gaps in Ancient Akkadian Texts: A Masked Language Modelling Approach”*, EMNLP Findings.
4. **Fetaya, E., Lifshitz, Y., Aaron, E., & Gordin, S. (2020):** *“Restoration of Fragmentary Babylonian Texts Using Recurrent Neural Networks”*, Proceedings of the National Academy of Sciences (PNAS), 117(37), 22743–22751.
5. **Dencker, T., Klinkisch, P., Maul, S. M., & Ommer, B. (2020):** *“Deep Learning of Cuneiform Sign Detection with Weak Supervision Using Transliteration Alignment”*, PLOS ONE, 15(12).
6. **Jagersand, M., et al. / CDLI Consortium (2018):** *“Cuneiform Digital Library Initiative (CDLI) Annotation and ATF Standards”*, UCLA & Max Planck Institute for the History of Science.

---

## 🔬 7. Açık Araştırma Problemleri (2026+)

- **Çapraz-Dönem Yazıcı El Yazısı Uyarlaması (Zero-Shot Paleography):** Erken Hanedanlık (ED III) piktografik işaretlerinden Yeni Asur döneminin standartlaşmış kama dizilimlerine tekil bir sürekli temsille geçiş yapılabilmesi.
- **Fiziksel Parça Birleştirme (3D Fragment Join Prediction):** Müze koleksiyonlarına dağılmış binlerce kil tablet kırığının yüzey eğriliği, kil dokusu ve satır devamlılığı kısıtları altında otomatik birleştirilmesi.
- **Düşük Kaynaklı Sümerce Lehçe Farklılıkları:** Emesal ve Eme-gir biçemleri arasındaki fonolojik-sözcüksel dönüşümlerin az sayıda paralel metinle nöral makine çevirisine ve deşifrasyon modellerine aktarılması.
