# 🏛️ Stoik Bilişsel Mimari, Otonom Düzenleme ve Stres Altında Karar Alma
### *Bilişsel Dayanıklılık, Karar Kuramı ve Psikofizyoloji Monografı (2026+)*

> **Odak Alanı:** Kontrol Dikotomisi (Prohairesis), Sınırlı Rasyonellik MDP, CVaR Risk Yönetimi, Kalp Hızı Değişkenliği (HRV) Biyo-Geribildirimi
> *“İnsanları sarsan olayların kendisi değil, o olaylar hakkında ürettikleri yargılardır; bilgelik, kontrol edilemeyen gürültüyü süzüp yalnızca iradi eylem uzayını optimize etmektir.”*

---

## 📌 1. Giriş ve Kuramsal Temeller

Antik Stoacılık (Epiktetos, Marcus Aurelius, Seneca), yalnızca ahlaki bir felsefe okulu değil; akut belirsizlik ve yüksek stres altında bilişsel çöküşü önleyen biçimsel bir **zihinsel işletim sistemi** olarak okunabilir. Modern Bilişsel Davranışçı Terapi (BDT/CBT), **Sınırlı Rasyonellik (Bounded Rationality)**, **Nöroviseral Bütünleşme Modeli (Neurovisceral Integration)** ve **Risk-Duyarlı Markov Karar Süreçleri (Risk-Sensitive MDP)** bu kadim ilkelerin hesaplamalı ve psikofizyolojik karşılıklarını ortaya koymaktadır.

Bu monograf; Stoik *Phantasia* (ilk izlenim / uyarıcı), *Synkatathesis* (yargı onayı) ve *Prohairesis* (iradi seçim alanı) süreçlerini kontrol kuramsal bir filtre olarak biçimselleştirir. Ayrıca, yüksek allostatik yük altında prefrontal yürütücü işlevlerin bozulmasını **entropi-düzenlileştirmeli karar politikaları** ve **0.1 Hz solunumsal sinüs aritmisi (RSA) / HRV biyogeribildirimi** üzerinden nicel olarak modeller.

---

## 📐 2. Matematiksel ve Biçimsel Modeller

### 2.1. Kontrol Dikotomisi İzdüşümü ve Bilişsel Değerlendirme Filtresi
Bir $e_t \in \mathcal{E}$ olay uzayı bileşeni, bireyin doğrudan nedensel etki uygulayabildiği **iradi eylem alt uzayı** $\mathcal{C}$ (Prohairesis) ve dışsal kontrol dışı alt uzay $\mathcal{C}^{\perp}$ olarak dikey ayrıştırılır:

$$e_t = \Pi_{\mathcal{C}}(e_t) \oplus \Pi_{\mathcal{C}^{\perp}}(e_t), \qquad \mathcal{A}_{\text{eff}}(s_t) = \left\{ a \in \mathcal{A} \;\middle|\; \text{supp}(\partial a) \subseteq \mathcal{C} \right\}$$

Stoik bilişsel yeniden çerçeveleme (*Synkatathesis*), kontrol dışı $\Pi_{\mathcal{C}^{\perp}}(e_t)$ bileşeninin öznel stres kazancını bastırarak amaç fonksiyonunu yalnızca $\mathcal{C}$ üzerindeki erdem/görev kaybına $\ell_{\text{virtue}}$ odaklar.

### 2.2. Stres Altında Sınırlı Rasyonellik Politikası ve Allostatik Yük
Akut stres ve allostatik yük $\text{AL}_t \ge 0$, prefrontal bilişsel kesinliği ($\beta(\sigma_t)$) üstel olarak düşürür. Bireyin tepkisel otomatik alışkanlık önseli $\pi_0$ ile rasyonel karar politikası $\pi$ arasındaki ödünleşim, Kullback-Leibler (KL) bilgi maliyeti kısıtlı değer fonksiyonuyla ifade edilir:

$$V^*(s_t) = \max_{\pi} \; \mathbb{E}_{\pi}\left[ \sum_{\tau=0}^{\infty} \gamma^\tau \left( R(s_{t+\tau}, a_{t+\tau}) - \frac{1}{\beta(\text{AL}_{t+\tau})} \, D_{\text{KL}}\left(\pi(\cdot \mid s_{t+\tau}) \,\|\, \pi_0(\cdot \mid s_{t+\tau})\right) \right) \right]$$

Burada $\beta(\text{AL}_t) = \beta_0 \exp(-\kappa \, \text{AL}_t) + \eta \, \text{HRV}_{\text{norm}}$ şeklindedir: allostatik yük arttıkça politika dürtüsel $\pi_0$'a çökerken, yüksek vagal ton ($\text{HRV}_{\text{norm}}$) rasyonel $\beta$ kapasitesini korur.

### 2.3. Premeditatio Malorum (Kötü Senaryo Simülasyonu) ve HRV Düzenleme
Seneca'nın *Premeditatio Malorum* tekniği, beklenen değer yerine en kötü $(1-\alpha)$ kuyruk senaryolarına karşı gürbüzlük sağlayan **Koşullu Riske Maruz Değer ($\text{CVaR}_{\alpha}$)** optimizasyonuna denktir. Eşzamanlı otonom düzenleme için R-R aralıklarından hesaplanan parasempatik indeks **RMSSD**:

$$\text{RMSSD} = \sqrt{\frac{1}{N - 1} \sum_{i=1}^{N - 1} (RR_{i+1} - RR_i)^2}, \qquad \dot{x}_{\text{arousal}} = -\alpha_{\text{damp}}\left(x_{\text{arousal}} - x_{\text{eq}}\right) - \eta \, u_{\text{RSA}}(t) + \xi(t)$$

---

## 🏗️ 3. Sistem Mimarisi

```mermaid
graph TD
    Stimulus["Dışsal Stresör / Phantasia<br/>Yüksek Belirsizlikli Olay"]
    Bio["Otonom Telemetri<br/>HRV (RMSSD) &amp; EDA İzleme"]
    Reg["Vagal Ton / RSA Düzenleyici<br/>0.1 Hz Rezonans Nefes Döngüsü"]
    Dichotomy["Kontrol Dikotomisi Filtresi<br/>C (İrade İçi) vs C-Dik (Dışsal)"]
    Premed["Premeditatio Malorum Motoru<br/>CVaR En Kötü Senaryo Simülasyonu"]
    Policy["Risk-Duyarlı Karar Politikası<br/>KL-Düzenlileştirmeli Eylem Seçimi"]

    Stimulus --> Dichotomy
    Bio --> Reg
    Reg -->|Prefrontal Beta Kapasitesi| Policy
    Dichotomy -->|İrade Dışı Gürültü Atımı| Premed
    Dichotomy -->|Kontrol Edilebilir Eylemler| Policy
    Premed --> Policy
```

---

## 📊 4. Karşılaştırmalı Analiz Matrisi

| Karar &amp; Düzenleme Çerçevesi | Stresör İşleme Mekanizması | Bilişsel Kısım (Prefrontal Yük) | Kuyruk Riski Dayanıklılığı | Fizyolojik Geri Besleme |
| :--- | :--- | :---: | :--- | :---: |
| **Sistem-1 Dürtüsel Tepki ($\pi_0$)** | Anlık tehdit genellemesi / kaç-savaş | Çok Düşük | Çok Zayıf (Panik yanlılığı) | Yok (Sempatik baskın) |
| **Klasik BDT Yeniden Çerçeveleme** | Bilişsel çarpıtma kanıt testi | Orta-Yüksek | Orta (Post-hoc analiz) | Dolaylı |
| **Stoik *Prohairesis* Filtresi** | Kontrol dikotomisi dikey izdüşümü | Düşük-Orta (Önceden eğitilmiş) | Yüksek (*Premeditatio Malorum*) | İçsel duraklama (*Synkatathesis*) |
| **Risk-Duyarlı KL-MDP** | Bilgi maliyeti kısıtlı politika optimizasyonu | Sayısal $\beta(\text{AL}_t)$ bağımlı | Çok Yüksek ($\text{CVaR}_{\alpha}$ uyumlu) | Parametrik $\beta$ üzerinden |
| **HRV-Kapılı Kapalı Döngü (Biofeedback)** | 0.1 Hz barorefleks vagal aktivasyon | Düşük (Otomatik somatik) | Yüksek (Biyolojik tamponlama) | Gerçek zamanlı RMSSD |

---

## 💻 5. Referans Python Uygulaması

Aşağıdaki Python modülü; RR kardiyak aralıklarından **RMSSD parasempatik tonunu** çıkarır, stresi allostatik yük üzerinden bilişsel kesinliğe ($\beta$) dönüştürür, olayları **kontrol dikotomisine** göre filtreler ve **KL-düzenlileştirmeli + CVaR duyarlı Stoik eylem seçimini** hesaplar:

```python
"""
Stoik Bilişsel Değerlendirme, HRV RMSSD Tamponlama ve Risk-Duyarlı Karar Motoru
"""
from dataclasses import dataclass
from typing import Dict, List, Tuple
import math


@dataclass(frozen=True)
class ActionOption:
    name: str
    in_control: bool
    scenario_outcomes: List[float]  # Fayda/Erdem skorları (senaryo kümesi)
    habit_prior: float


def compute_rmssd_ms(rr_intervals_ms: List[float]) -> float:
    """Ardışık RR aralıklarından vagal ton göstergesi RMSSD (ms) hesaplar."""
    if len(rr_intervals_ms) < 2:
        raise ValueError("RMSSD hesabı için en az 2 RR aralığı gerekir.")
    diffs_sq = [
        (rr_intervals_ms[i + 1] - rr_intervals_ms[i]) ** 2
        for i in range(len(rr_intervals_ms) - 1)
    ]
    return math.sqrt(sum(diffs_sq) / len(diffs_sq))


def compute_cognitive_precision(
    allostatic_load: float,
    rmssd_ms: float,
    beta_base: float = 4.0,
    kappa: float = 0.6,
    vagal_gain: float = 0.04,
) -> float:
    """Allostatik yük ve HRV vagal tamponuna bağlı karar kesinliği (beta) hesabı."""
    return max(0.25, beta_base * math.exp(-kappa * allostatic_load) + vagal_gain * rmssd_ms)


def cvar_utility(outcomes: List[float], alpha: float = 0.80) -> float:
    """Premeditatio Malorum: en kötü (1 - alpha) senaryo diliminin ortalaması."""
    ordered = sorted(outcomes)
    tail_count = max(1, int(math.ceil((1.0 - alpha) * len(ordered))))
    return sum(ordered[:tail_count]) / tail_count


def stoic_decision_policy(
    options: List[ActionOption],
    allostatic_load: float,
    rr_intervals_ms: List[float],
    cvar_weight: float = 0.5,
) -> Dict[str, object]:
    """
    1. Kontrol Dikotomisi ile kontrol dışı (in_control=False) eylemleri eler.
    2. Premeditatio Malorum (CVaR) + beklenen fayda skorunu hesaplar.
    3. Sınırlı rasyonellik softmax politikası: P(a) ~ pi_0(a) * exp(beta * J(a)).
    """
    rmssd = compute_rmssd_ms(rr_intervals_ms)
    beta = compute_cognitive_precision(allostatic_load, rmssd)

    controllable = [opt for opt in options if opt.in_control]
    if not controllable:
        raise ValueError("Kontrol edilebilir (Prohairesis) eylem alanı boş.")

    scores: Dict[str, float] = {}
    for opt in controllable:
        mean_u = sum(opt.scenario_outcomes) / len(opt.scenario_outcomes)
        tail_u = cvar_utility(opt.scenario_outcomes, alpha=0.80)
        robust_u = (1.0 - cvar_weight) * mean_u + cvar_weight * tail_u
        scores[opt.name] = math.log(max(opt.habit_prior, 1e-9)) + beta * robust_u

    max_s = max(scores.values())
    exp_s = {name: math.exp(val - max_s) for name, val in scores.items()}
    total = sum(exp_s.values())
    policy_probs = {name: val / total for name, val in exp_s.items()}
    chosen = max(policy_probs, key=policy_probs.get)

    return {
        "rmssd_ms": rmssd,
        "cognitive_precision_beta": beta,
        "selected_action": chosen,
        "policy_distribution": policy_probs,
    }
```

---

## 📚 6. Kanonik Bibliyografya ve Temel Eserler

1. **Epiktetos (MS 108 / 2008):** *“Enchiridion ve Söylevler (Discourses)”*, Çev. Dobbin, R., Penguin Classics.
2. **Marcus Aurelius (MS 170–180 / 2002):** *“Kendime Düşünceler (Meditations)”*, Çev. Hays, G., Modern Library.
3. **Beck, A. T. (1976):** *“Cognitive Therapy and the Emotional Disorders”*, International Universities Press.
4. **Kahneman, D. (2011):** *“Thinking, Fast and Slow”*, Farrar, Straus and Giroux.
5. **McEwen, B. S. (1998):** *“Protective and Damaging Effects of Stress Mediators”*, New England Journal of Medicine, 338(3), 171–179.
6. **Thayer, J. F., & Lane, R. D. (2000):** *“A Model of Neurovisceral Integration in Emotion Regulation and Dysregulation”*, Journal of Affective Disorders, 61(3), 201–216.
7. **Lehrer, P. M., & Gevirtz, R. (2014):** *“Heart Rate Variability Biofeedback: How and Why Does It Work?”*, Frontiers in Psychology, 5, 756.
8. **Ortega, P. A., & Braun, D. A. (2013):** *“Thermodynamics as a Theory of Decision-Making with Information-Processing Costs”*, Proceedings of the Royal Society A, 469.

---

## 🔬 7. Açık Araştırma Problemleri (2026+)

- **Giyilebilir Biyometriklerden Anlık *Phantasia-Synkatathesis* Gecikmesi Ölçümü:** Akıllı saat PPG ve EEG verileriyle uyaranın gelişi ile prefrontal değerlendirme penceresi arasındaki milisaniyelik tepki eşiğinin gerçek zamanlı tespiti.
- **Çoklu Ajan Toplumsal Dayanıklılık (Cosmopolitanism) Dengesi:** Kriz anlarında bireysel riskten kaçınma ($\text{CVaR}$) ile Stoik toplumsal sorumluluk (*Oikeiosis*) arasındaki oyun kuramsal denge noktalarının modellenmesi.
- **Kişiselleştirilmiş Stres Aşılaması (Stress Inoculation) Müfredatı:** Sanal gerçeklik (VR) simülasyonlarında allostatik yükü aşırı taşmaya uğratmadan $\beta$ kesinliğini artıran adaptif *Premeditatio Malorum* senaryolarının sentezi.
- **Biyolojik ve Yapay Ajanlarda Etik Kısıtlı Karar Verme:** Otonom sistemlerin yüksek belirsizlik altında Stoik kontrol ayrımı ilkeleriyle hizalanması (value alignment).
