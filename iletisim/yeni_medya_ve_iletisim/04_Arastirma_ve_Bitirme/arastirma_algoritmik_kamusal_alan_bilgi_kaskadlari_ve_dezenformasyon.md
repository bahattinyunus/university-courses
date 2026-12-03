# 🌐 Algoritmik Kamusal Alan, Bilgi Kaskadları ve Dezenformasyon Dinamikleri
### *İleri Hesaplamalı İletişim Bilimi & Ağ Sosyofiziği Monografı (2026+)*

> **Odak Alanı:** Bilgi Kaskadları, Hawkes Nokta Süreçleri, SIR Salgın Ağları, Algoritmik Kutuplaşma
> *“Modern kamusal alan artık yalnızca fikirlerin çarpıştığı bir meydan değil; öneri algoritmalarının beslediği çok katmanlı bir dinamik çizgedir.”*

---

## 📌 1. Giriş ve Kuramsal Temeller

Habermas'ın rasyonel-eleştirel müzakereye dayalı klasik kamusal alan kuramı, günümüzde **Algoritmik Kamusal Alan (Algorithmic Public Sphere)** gerçekliğine evrilmiştir. Büyük ölçekli sosyal ağ platformları, içerik akışlarını kronolojik veya salt editoryal ölçütlerle değil; etkileşim maksimizasyonuna (engagement-maximizing reinforcement learning) dayalı sıralama algoritmalarıyla düzenlemektedir. Bu durum, yanlış veya manipülatif bilginin (**dezenformasyon** ve **yanlış bilgilendirme**) organik haberlerden istatistiksel olarak daha yüksek hız ve derinlikle yayıldığı **Bilgi Kaskadlarını (Information Cascades)** tetiklemektedir.

Bu araştırma monografı; yeni medya ekosistemindeki viral yayılımı, yankı odalarının (echo chambers) topolojik oluşumunu ve koordine sahte ağların (coordinated inauthentic behavior) tespitini **epidemiolojik bölmeli modeller (SIR/SEIZ)**, **kendi kendini uyaran Hawkes nokta süreçleri (self-exciting point processes)** ve **spektral çizge merkeziliği** kuramları üzerinden matematiksel olarak modellemektedir.

---

## 📐 2. Matematiksel ve Biçimsel Modeller

### 2.1. Ağ Üzerinde Genelleştirilmiş SIR Dezenformasyon Yayılımı ve Çoğalma Sayısı
Bir sosyal çizge $G = (V, E)$ üzerinde kullanıcılar Duyarlı ($S$), Yayıcı/Enfekte ($I$) ve Doğrulanmış/Düzeltilmiş ($R$) durumlarında bulunur. Yayılma hızı $\beta$ ve olgu doğrulama (fact-checking) kaynaklı iyileşme hızı $\gamma$ iken, heterojen derece dağılımlı ağda ($P(k)$) salgın eşiği ve temel çoğalma sayısı $R_0$:

$$\frac{dI_k}{dt} = \beta k S_k(t) \Theta(t) - \gamma I_k(t), \quad R_0 = \frac{\beta}{\gamma} \frac{\langle k^2 \rangle}{\langle k \rangle}$$

Burada $\langle k \rangle$ ortalama arkadaş/takipçi sayısı, $\langle k^2 \rangle$ ise derece dağılımının ikinci momentidir. Ölçekten bağımsız (scale-free) sosyal ağlarda $\langle k^2 \rangle \to \infty$ yakınsadığı için $R_0 \gg 1$ olur ve dezenformasyon küçük bir bulaşma oranıyla bile kalıcı endemik hale geçer.

### 2.2. Kendi Kendini Uyaran Hawkes Süreci (Viral Kaskad Dinamiği)
Bir paylaşım kaskadındaki yeniden paylaşım (retweet/repost) olay zamanları $\{t_1, t_2, \dots, t_n\}$ bir **Hawkes Nokta Süreci** ile modellenir. $t$ anındaki koşullu olay yoğunluğu $\lambda(t)$, dışsal taban hızı $\mu(t)$ ile geçmiş olayların üstel çekirdek $\phi(\cdot)$ üzerinden tetiklediği etkinin toplamıdır:

$$\lambda(t) = \mu(t) + \sum_{t_i < t} \alpha \, m_i \, e^{-\beta (t - t_i)}, \quad n^* = \int_0^\infty \alpha \, \mathbb{E}[m] \, e^{-\beta \tau} \, d\tau = \frac{\alpha \, \mathbb{E}[m]}{\beta}$$

Burada $m_i$, paylaşımı yapan düğümün takipçi etkisi; $n^*$ ise **dallanma oranı (branching ratio)** değeridir. $n^* < 1$ alt-kritik (sönen) kaskadı, $n^* \ge 1$ ise üst-kritik (patlayıcı viral) veya bot destekli yapay yükseltme rejimini işaret eder.

### 2.3. Özvektör Merkeziliği ve Yankı Odası Kutuplaşma İndeksi
Bilgi kaskadında kritik köprü düğümler (gatekeepers) komşuluk matrisi $A$ üzerinden $\mathbf{A}\mathbf{x} = \lambda_{\max}\mathbf{x}$ özvektör merkeziliği ile saptanırken; iki ideolojik küme ($C_1, C_2$) arasındaki yapısal kutuplaşma, sınır kenarları ile iç kenarların modülerlik farkı $Q$ ve rastgele yürüyüş tartışma (Random Walk Controversy - RWC) skoruyla ölçülür:

$$Q = \frac{1}{2|E|} \sum_{u,v} \left( A_{uv} - \frac{k_u k_v}{2|E|} \right) \delta(c_u, c_v), \quad \text{RWC} = P_{C_1 C_1} P_{C_2 C_2} - P_{C_1 C_2} P_{C_2 C_1}$$

---

## 🏗️ 3. Sistem Mimarisi ve İşlem Hattı

Gerçek zamanlı sosyal medya akışlarından bilgi kaskadlarını izleyen, Hawkes dallanma oranını kestiren ve erken dezenformasyon müdahalesi üreten mimari:

```mermaid
flowchart TD
    A["Gerçek Zamanlı Sosyal Akış<br/>(Gönderi, Repost, Yanıt, Zaman Damgası)"] --> B["Kaskad Ağacı Oluşturucu<br/>(Köken-Tetikleyici DAG Çıkarımı)"]
    B --> C["Hawkes Nokta Süreci Kestiricisi<br/>(MLE ile α, β ve Dallanma Oranı n*)"]
    B --> D["Çok Katmanlı Çizge Analizörü<br/>(Özvektör Merkeziliği & Modülerlik Q)"]
    C --> E["Anomali ve Bot Eşzamanlılık Dedektörü<br/>(Koordine Davranış İmzası)"]
    D --> E
    E --> F["İçerik Doğrulama ve Sıralama Katmanı<br/>(Duyarlılık / Önceliklendirme Skoru)"]
    F --> G["Algoritmik Müdahale Paneli<br/>(Erken Uyarı, Sürtünme Ekleme, Ön-Çürütme)"]
```

---

## 📊 4. Karşılaştırmalı Analiz Matrisi

Bilgi kaskadı ve dezenformasyon yayılım modellerinin analitik yetenekleri ve hesaplama takasları (trade-offs):

| Model / Yaklaşım | Çekirdek Denklem | Karmaşıklık | Güçlü Yönler ve Kısıtlamalar |
| :--- | :--- | :---: | :--- |
| **Klasik Homojen SIR** | $\frac{dI}{dt} = \beta S I - \gamma I$ | $\mathcal{O}(T)$ | Makro düzeyde hızlı kestirim; ağ topolojisini ve yüksek dereceli düğümleri (hub) yok sayar. |
| **Derece Tabanlı Ağ SIR** | $R_0 = \frac{\beta}{\gamma}\frac{\langle k^2 \rangle}{\langle k \rangle}$ | $\mathcal{O}(\|V\| + \|E\|)$ | Süper-yayıcıları (super-spreaders) yakalar; zaman içindeki zamansal patlamalara (burstiness) duyarsızdır. |
| **Marked Hawkes Süreci** | $\lambda(t) = \mu + \sum_{t_i<t} \alpha m_i e^{-\beta(t-t_i)}$ | $\mathcal{O}(n^2)$ veya $\mathcal{O}(n)$ (Üstel) | Olaylar arası zamansal nedenselliği ve viral patlama eşiğini ($n^*$) erken safhada tahmin eder. |
| **Zamansal GNN (TGN)** | $\mathbf{s}_i(t) = \text{RNN}(\mathbf{s}_i(t^-), \mathbf{m}_i(t))$ | $\mathcal{O}(\|E_t\| \cdot d^2)$ | Metin içeriği ile ağ yapısını birleştirir; eğitim maliyeti ve kavram kayması (concept drift) yönetimi zordur. |

---

## 💻 5. Referans Python Uygulaması

Aşağıdaki Python modülü, bir bilgi kaskadındaki olay zaman damgaları ve kullanıcı etki katsayıları ($m_i$) üzerinden **Üstel Çekirdekli Marked Hawkes Süreci** log-olabilirliğini ($\log \mathcal{L}$) $\mathcal{O}(n)$ özyinelemeli algoritma ile hesaplayarak **dallanma oranı ($n^*$)** ve anlık viral tehdit endeksini çıkarmaktadır:

```python
"""
Bilgi Kaskadları İçin O(n) Özyinelemeli Marked Hawkes Süreci Analizörü
Viral dezenformasyon kaskadlarında dallanma oranını (n*) ve log-olabilirliği hesaplar.
"""
import math
from typing import Dict, List, Sequence, Tuple


class MarkedHawkesCascadeAnalyzer:
    def __init__(self, mu: float, alpha: float, beta: float) -> None:
        if mu <= 0.0 or alpha < 0.0 or beta <= 0.0:
            raise ValueError("Parametreler mu > 0, alpha >= 0, beta > 0 koşulunu sağlamalıdır.")
        self.mu = mu
        self.alpha = alpha
        self.beta = beta

    def branching_ratio(self, marks: Sequence[float]) -> float:
        """Kritik eşik n* = (alpha / beta) * E[m]. n* >= 1 üst-kritik kaskaddır."""
        mean_mark = sum(marks) / len(marks) if marks else 1.0
        return (self.alpha / self.beta) * mean_mark

    def evaluate_cascade(
        self, events: Sequence[Tuple[float, float]], horizon: float
    ) -> Dict[str, float]:
        """
        events: (zaman_damgası, etki_katsayısı_m_i) sıralı çiftleri listesi.
        O(n) özyinelemeli toplam R(i) kullanarak log-olabilirlik hesaplar.
        """
        if not events:
            return {"log_likelihood": -self.mu * horizon, "branching_ratio": 0.0, "peak_intensity": self.mu}

        sorted_events = sorted(events, key=lambda x: x[0])
        if horizon < sorted_events[-1][0]:
            raise ValueError("Gözlem ufku (horizon) son olay zamanından küçük olamaz.")

        log_sum_intensities = 0.0
        recursive_r = 0.0
        prev_t = 0.0
        peak_lambda = self.mu
        integral_exc = 0.0

        for idx, (t_i, m_i) in enumerate(sorted_events):
            dt = max(t_i - prev_t, 0.0)
            if idx > 0:
                recursive_r = math.exp(-self.beta * dt) * (recursive_r + sorted_events[idx - 1][1])
            lam_i = self.mu + self.alpha * recursive_r
            peak_lambda = max(peak_lambda, lam_i)
            log_sum_intensities += math.log(max(lam_i, 1e-12))
            integral_exc += (self.alpha / self.beta) * m_i * (1.0 - math.exp(-self.beta * (horizon - t_i)))
            prev_t = t_i

        log_likelihood = log_sum_intensities - (self.mu * horizon + integral_exc)
        marks = [m for _, m in sorted_events]
        n_star = self.branching_ratio(marks)

        return {
            "log_likelihood": log_likelihood,
            "branching_ratio": n_star,
            "peak_intensity": peak_lambda,
            "is_supercritical": float(n_star >= 1.0),
        }
```

---

## 📚 6. Kanonik Bibliyografya ve Temel Eserler

1. **Vosoughi, S., Roy, D., & Aral, S. (2018):** *“The Spread of True and False News Online”*, Science, 359(6380), 1146–1151.
2. **Hawkes, A. G. (1971):** *“Spectra of Some Self-Exciting and Mutually Exciting Point Processes”*, Biometrika, 58(1), 83–90.
3. **Pastor-Satorras, R., & Vespignani, A. (2001):** *“Epidemic Spreading in Scale-Free Networks”*, Physical Review Letters, 86(14), 3200.
4. **Garimella, K., De Francisci Morales, G., Gionis, A., & Mathioudakis, M. (2018):** *“Quantifying Controversy on Social Media”*, ACM Transactions on Social Computing, 1(1), 1–27.
5. **Zhao, Q., Erdogdu, M. A., He, H. Y., Rajaraman, A., & Leskovec, J. (2015):** *“SEISMIC: A Self-Exciting Point Process Model for Predicting Tweet Popularity”*, ACM SIGKDD.
6. **Bakshy, E., Messing, S., & Adamic, L. A. (2015):** *“Exposure to Ideologically Diverse News and Opinion on Facebook”*, Science, 348(6239), 1130–1132.

---

## 🔬 7. Açık Araştırma Problemleri (2026+)

- **Sentetik Ajan Sürüleri ve LLM Tabanlı Kişiselleştirilmiş İkna:** Büyük dil modelleriyle yönetilen otonom bot ağlarının her kullanıcı profiline özel mikro-hedefli dezenformasyon ürettiği senaryolarda, geleneksel imza tabanlı (signature-based) kaskad tespitinin yerini nedensel davranış analizine bırakması.
- **Çok Platformlu Göç ve Karanlık Sosyal (Dark Social) Kaskadlar:** Şifreli mesajlaşma gruplarından (Telegram/WhatsApp) açık kamusal platformlara sıçrayan kaskadların gözlenemeyen başlangıç koşullarının (*missing initial triggers*) kısmi gözlemli nokta süreçleriyle kestirilmesi.
- **Algoritmik Sürtünme vs. İfade Özgürlüğü Optimizasyonu:** Yanlış bilgi yayılımını baskılamak için akışlara eklenen doğrulama etiketlerinin ve paylaşım geciktirmelerinin (*nudging/friction*) ters tepme etkisini (backfire effect) en aza indiren çok amaçlı optimizasyon.
