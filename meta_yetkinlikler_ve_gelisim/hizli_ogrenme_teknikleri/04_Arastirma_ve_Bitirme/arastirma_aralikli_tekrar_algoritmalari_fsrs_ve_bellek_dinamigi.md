# 🧠 Aralıklı Tekrar Algoritmaları, FSRS ve İnsan Belleği Dinamiği
### *Bilişsel Psikoloji, Stokastik Bellek Optimizasyonu ve Öğrenme Mühendisliği Monografı (2026+)*

> **Odak Alanı:** FSRS-5, DSR Bellek Modeli, Güç Yasası Unutma Eğrisi, Stokastik Optimal Kontrol, Bilişsel Çizelgeleme
> *“Unutma, insan belleğinin bir hatası değil; sınırlı sinaptik kapasite altında gürültüyü süzüp anlamlı örüntüleri koruyan uyarlanabilir bir sıkıştırma mekanizmasıdır.”*

---

## 📌 1. Giriş ve Kuramsal Temeller

İnsan belleğinin zamansal dinamiğini modelleme çabaları, Hermann Ebbinghaus’un 1885’te tanımladığı üstel unutma eğrisinden başlayarak modern nörobilimsel konsolidasyon teorilerine ve stokastik optimal kontrol çerçevelerine evrilmiştir. Geleneksel aralıklı tekrar (Spaced Repetition) sistemleri —özellikle SuperMemo ailesinin **SM-2** algoritması— sabit çarpanlara ve sezgisel kolaylık faktörlerine (ease factor) dayanıyordu. Bu durum, uzun vadede "kolaylık cehennemi" (ease hell) olarak bilinen aşırı tekrar yığılmalarına ve bireysel bellek varyansının ihmal edilmesine yol açmaktaydı.

Modern öğrenme mühendisliğinde paradigma, açık kaynaklı **FSRS (Free Spaced Repetition Scheduler)** ailesiyle birlikte tamamen veri güdümlü ve parametrik bir yapıya kavuşmuştur. Piotr Wozniak’ın iki bileşenli bellek kuramını genişleten **DSR (Difficulty, Stability, Retrievability)** modeli, her bir bilgi parçasının bilişsel durumunu üç boyutlu sürekli bir uzayda temsil eder. Güncel FSRS-5 ve üzeri mimariler, yüz milyonlarca gerçek kullanıcı tekrar kaydı (Anki FSRS Benchmark) üzerinde L-BFGS ve gradyan inişi yöntemleriyle kalibre edilerek üstel yerine **güç yasası (power-law)** tabanlı unutma eğrileri kullanır ve hem kısa dönem pekiştirmeyi hem de yıllara yayılan uzun dönem kalıcılığı tek bir tutarlı matematiksel çatı altında birleştirir.

---

## 📐 2. Matematiksel ve Biçimsel Modeller

### 2.1. DSR Bellek Durum Uzayı ve Güç Yasası Geri Çağrılabilirlik (Retrievability)
DSR modelinde bir öğenin $t$ gün sonraki durumu üç temel değişkenle tanımlanır: Zorluk $D \in [1, 10]$, Kararlılık $S \in \mathbb{R}^+$ (geri çağrılabilirliğin $\%90$'a düşmesi için gereken gün sayısı) ve Geri Çağrılabilirlik $R(t, S) \in (0, 1]$. Klasik üstel azalımın aksine FSRS, nöral sinaptik izlerin zamansal sönümlenmesini güç yasası çekirdeğiyle modeller:

$$R(t, S) = \left( 1 + F \cdot \frac{t}{S} \right)^{C}, \quad C = -\frac{1}{2}, \quad F = \frac{19}{81}$$

Burada $F$ ve $C$ sabitleri sınır koşulu olan $R(S, S) = 0.90$ eşitliğini tam olarak sağlayacak biçimde seçilir: $\left(1 + \frac{19}{81}\right)^{-1/2} = \left(\frac{100}{81}\right)^{-1/2} = 0.9$. Bu formülasyon, bellek izinin yaşlandıkça daha yavaş bozunduğu Jost Yasası’nı (Jost's Law) doğal olarak garanti eder.

### 2.2. Başarılı Hatırlama Sonrası Kararlılık Güncellemesi ve Aralık Optimizasyonu
Öğrenci $t$ gün sonra öğeyi başarıyla hatırladığında (derecelendirme $G \in \{2:\text{Zor}, 3:\text{İyi}, 4:\text{Kolay}\}$), yeni kararlılık $S'$ mevcut kararlılık $S$, zorluk $D$ ve hatırlama anındaki bellek zayıflaması $(1 - R)$ ile orantılı olarak **aralık etkisi (spacing effect)** faktörü $S_{\text{inc}}$ üzerinden güncellenir:

$$S'(D, S, R, G) = S \cdot \left( e^{w_8} \cdot (11 - D) \cdot S^{-w_9} \cdot \left(e^{w_{10}(1 - R)} - 1\right) \cdot \psi(G) + 1 \right)$$

Burada $w_8, w_9, w_{10} > 0$ öğrenilmiş model ağırlıklarıdır; $\psi(G)$ ise $G=2$ için ceza çarpanı $w_{15} < 1$, $G=4$ için ödül çarpanı $w_{16} > 1$ ve $G=3$ için $1$ değerini alır. Başarısızlık ($G=1:\text{Tekrar}$) durumunda kararlılık sıfırlanmaz, mevcut $D$ ve $R$ değerlerine bağlı olarak kısmi sönümlenmeye uğrar: $S'_{\text{fail}} = w_{11} \cdot D^{-w_{12}} \cdot ((S+1)^{w_{13}} - 1) \cdot e^{w_{14}(1-R)}$. Hedef kalıcılık eşiği $R_{\text{req}} \in (0.70, 0.97)$ için bir sonraki optimal tekrar aralığı $I(S, R_{\text{req}})$ analitik olarak tersinir:

$$I(S, R_{\text{req}}) = \frac{S}{F} \left( R_{\text{req}}^{1/C} - 1 \right)$$

### 2.3. Stokastik Dinamik Programlama ile Çizelgeleme Maliyet Fonksiyonu
Optimal tekrar zamanlaması, beklenen uzun dönem hatırlama kaybı ile toplam inceleme maliyetini dengeleyen Markov Karar Süreci (MDP) olarak formüle edilir:

$$J^*(\mathbf{x}_k) = \min_{\tau_k \ge 1} \left\{ c_{\text{rev}} + \mathbb{E}_{G_k \sim P(\cdot \mid R(\tau_k, S_k))} \left[ \lambda \cdot \mathbb{I}(G_k = 1) + \gamma^{\tau_k} J^*(\mathbf{x}_{k+1}) \right] \right\}$$

Burada $\mathbf{x}_k = (D_k, S_k)$ durum vektörü, $c_{\text{rev}}$ inceleme zaman maliyeti, $\lambda$ unutma cezası ve $\gamma \in (0, 1)$ zamansal iskonto katsayısıdır.

---

## 🏗️ 3. Sistem Mimarisi

FSRS tabanlı bir uyarlanabilir öğrenme motoru; telemetri toplama, çevrimdışı parametre kalibrasyonu (L-BFGS / PyTorch) ve çevrimiçi çizelgeleme katmanlarından oluşur:

```mermaid
flowchart TD
    Log["Tekrar Geçmişi Telemetrisi<br/>(Δt, Derece G ∈ {1,2,3,4}, Yanıt Süresi)"]
    Opt["Çevrimdışı Parametre Kalibratörü<br/>(19-Parametre FSRS-5 L-BFGS / Log-Loss Min.)"]
    State["DSR Bellek Durum Motoru<br/>(D: Zorluk, S: Kararlılık, R: Geri Çağrılabilirlik)"]
    Policy["Optimal Aralık Hesaplayıcı<br/>(Hedef Kalıcılık R_req & Günlük Yük Kısıtı)"]
    LoadBal["Yük Dengeleyici (Fuzzing & Kuyruk Yönetimi)<br/>(Kardeş Kart Dağıtımı + Gecikme Telafisi)"]

    Log -->|Tarihsel Eğitim Seti| Opt
    Opt -->|Kişiselleştirilmiş Ağırlıklar w_0..w_18| State
    Log -->|Anlık İnceleme Olayı| State
    State -->|Güncel S', D'| Policy
    Policy -->|Ham Optimal Aralık I*| LoadBal
    LoadBal -->|Sonraki İnceleme Tarihi| Log
```

---

## 📊 4. Karşılaştırmalı Analiz Matrisi

| Algoritma / Paradigma | Bellek Bozunma Fonksiyonu | Parametrizasyon ve Uyarlama | Tahmin Hatası (Log-Loss / RMSE) | Temel Sınırlılık / Darboğaz |
| :--- | :--- | :--- | :---: | :--- |
| **Leitner Kutuları (1972)** | Ayrık kademeli sabit aralık | Statik geometrik ($2^k$ gün) | Yüksek / Kalibresiz | Bireysel ve kart bazlı zorluk körlüğü |
| **SuperMemo SM-2 (1987)** | Parçalı sabit çarpan | Sezgisel Ease Factor ($EF \ge 1.3$) | Orta-Yüksek | "Ease Hell" sıkışması ve gecikme duyarsızlığı |
| **Half-Life Regression (Duolingo, 2016)** | Üstel $2^{-\Delta / h}$ | Özellik vektörü üzerinde log-lineer | Orta | Uzun vadeli güç yasası kuyruğunu hafife alma |
| **FSRS-5 (Ye et al., 2024)** | Güç yasası $(1 + \frac{19}{81}\frac{t}{S})^{-0.5}$ | 19 parametreli DSR + aynı gün tekrar terimi | Çok Düşük (Benchmark Lideri) | Kartlar arası anlamsal girişim (interference) eksikliği |
| **SSP-MMC (Stokastik Optimal Kontrol)** | Güç yasası / Karma | MDP Değer İterasyonu (Value Iteration) | En Düşük Teorik Maliyet | Yüksek durum-uzayı hesaplama maliyeti |

---

## 💻 5. Referans Python Uygulaması

Aşağıdaki Python modülü, FSRS güç yasası unutma eğrisi, DSR durum geçişleri ve ikili log-kayıp (binary cross-entropy) üzerinden çevrimdışı kalibrasyon doğrulaması sağlayan referans çekirdeği uygular:

```python
"""
FSRS-5 DSR Bellek Dinamiği ve Optimal Aralık Hesaplama Motoru
"""
from dataclasses import dataclass
from math import exp, log
from typing import List, Tuple

DECAY: float = -0.5
FACTOR: float = 19.0 / 81.0


@dataclass
class MemoryState:
    difficulty: float
    stability: float


class FSRSScheduler:
    """DSR (Difficulty, Stability, Retrievability) tabanlı zamanlayıcı."""

    def __init__(self, weights: List[float], request_retention: float = 0.90) -> None:
        if len(weights) < 17:
            raise ValueError("FSRS çekirdeği en az 17 kalibre edilmiş ağırlık gerektirir.")
        self.w = weights
        self.request_retention = request_retention

    @staticmethod
    def retrievability(elapsed_days: float, stability: float) -> float:
        if stability <= 0.0:
            return 0.0
        return (1.0 + FACTOR * (elapsed_days / stability)) ** DECAY

    def next_interval(self, stability: float) -> int:
        raw_interval = (stability / FACTOR) * (self.request_retention ** (1.0 / DECAY) - 1.0)
        return max(1, round(raw_interval))

    def init_state(self, grade: int) -> MemoryState:
        s0 = max(0.1, self.w[grade - 1])
        d0 = min(10.0, max(1.0, self.w[4] - exp(self.w[5] * (grade - 1)) + 1.0))
        return MemoryState(difficulty=d0, stability=s0)

    def step(self, state: MemoryState, elapsed_days: float, grade: int) -> Tuple[MemoryState, int]:
        r = self.retrievability(elapsed_days, state.stability)
        # Ortalama geri dönüşlü (mean-reverting) zorluk güncellemesi
        delta_d = -self.w[6] * (grade - 3)
        d_raw = state.difficulty + delta_d * ((10.0 - state.difficulty) / 9.0)
        d_init_easy = self.w[4] - exp(self.w[5] * 3.0) + 1.0
        new_d = min(10.0, max(1.0, self.w[7] * d_init_easy + (1.0 - self.w[7]) * d_raw))

        if grade == 1:
            new_s = (
                self.w[11]
                * (new_d ** (-self.w[12]))
                * (((state.stability + 1.0) ** self.w[13]) - 1.0)
                * exp(self.w[14] * (1.0 - r))
            )
        else:
            hard_penalty = self.w[15] if grade == 2 else 1.0
            easy_bonus = self.w[16] if grade == 4 else 1.0
            s_inc = (
                exp(self.w[8])
                * (11.0 - new_d)
                * (state.stability ** (-self.w[9]))
                * (exp(self.w[10] * (1.0 - r)) - 1.0)
                * hard_penalty
                * easy_bonus
            )
            new_s = state.stability * (1.0 + s_inc)

        new_state = MemoryState(difficulty=round(new_d, 4), stability=max(0.1, round(new_s, 4)))
        return new_state, self.next_interval(new_state.stability)


def evaluate_log_loss(predictions: List[float], outcomes: List[int]) -> float:
    eps = 1e-7
    total = 0.0
    for p, y in zip(predictions, outcomes):
        p_clamped = min(1.0 - eps, max(eps, p))
        total -= y * log(p_clamped) + (1 - y) * log(1.0 - p_clamped)
    return total / max(1, len(outcomes))
```

---

## 📚 6. Kanonik Bibliyografya ve Temel Eserler

1. **Ebbinghaus, H. (1885):** *“Über das Gedächtnis: Untersuchungen zur experimentellen Psychologie”* (Memory: A Contribution to Experimental Psychology), Duncker & Humblot.
2. **Wixted, J. T., & Ebbesen, E. B. (1991):** *“On the Form of Forgetting”*, Psychological Science, 2(6), 409–415.
3. **Settles, B., & Meeder, B. (2016):** *“A Trainable Spaced Repetition Model for Language Learning”*, Proceedings of ACL 2016 (Half-Life Regression).
4. **Tabibian, B., Upadhyay, U., De, A., Zarezade, A., Schölkopf, B., & Gomez-Rodriguez, M. (2019):** *“Enhancing Human Learning via Spaced Repetition Optimization”*, PNAS, 116(10), 3988–3993.
5. **Ye, J., Su, J., & Cao, Y. (2022):** *“A Stochastic Shortest Path Algorithm for Optimizing Spaced Repetition Scheduling”*, Proceedings of ACM SIGKDD 2022 (SSP-MMC).
6. **Ye, J. et al. (2024):** *“FSRS-5 & Anki Spaced Repetition Benchmark: Optimizing Power-Law Memory Dynamics at Scale”*, Open-Source Technical Specification & Benchmark Suite.

---

## 🔬 7. Açık Araştırma Problemleri (2026+)

- **Anlamsal Çizge Tabanlı Girişim (Semantic Interference Modeling):** Mevcut FSRS kartları birbirinden bağımsız (i.i.d.) varsayar; oysa aynı kavram kümesindeki kartların birbirini ketleme (retroactive/proactive interference) veya dolaylı pekiştirme (implicit priming) etkilerinin Grafik Sinir Ağları (GNN) ile DSR modeline gömülmesi açık bir problemdir.
- **Yanıt Gecikmesi ve Bilişsel Akıcılık Füzyonu:** Yalnızca 4 seviyeli öznel derecelendirme yerine, milisaniye ölçeğindeki yanıt süresi (response latency), göz izleme ve LLM destekli serbest hatırlama (free-recall) anlamsal benzerlik skorlarının gizli kararlılık kestirimine entegrasyonu.
- **Sınav Son Tarihli Kısıtlı Stokastik Kontrol:** Sonsuz ufuklu ($t \to \infty$) kalıcılık optimizasyonunun, belirli bir $T_{\text{exam}}$ son tarihine ve günlük katı $B_{\max}$ zaman bütçesine tabi sonlu-ufuklu çoklu-ajan çizelgelemeye uyarlanması.
