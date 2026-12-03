# 🎓 Uyarlanabilir Öğrenme Sistemleri, Bilgi İzleme ve Bilişsel Tanı Modelleri
### *Eğitim Teknolojileri ve Yapay Zeka Destekli Öğretim Araştırması (2026+)*

> **Odak Alanı:** Bayesyen Bilgi İzleme (BKT), Derin Bilgi İzleme (DKT), Madde Tepki Kuramı (IRT), Bilgisayarlı Uyarlamalı Test (CAT)
> *“Etkili bir öğretim sistemi yalnızca öğrencinin neyi yanlış yaptığını ölçmez; zihinsel bilginin zaman içindeki gizli yörüngesini izleyerek bir sonraki en verimli bilişsel adımı öngörür.”*

---

## 📌 1. Giriş ve Kuramsal Temeller

Kitlesel eğitim modellerinin en temel sınırlılığı, farklı ön bilgi düzeylerine ve öğrenme hızlarına sahip bireylere tek tip (one-size-fits-all) öğretim içeriği sunmasıdır. **Uyarlanabilir Öğrenme Sistemleri (Adaptive Learning Systems)** ve **Akıllı Öğretim Sistemleri (Intelligent Tutoring Systems - ITS)**, öğrencinin geçmiş etkileşim dizisinden gizli bilgi durumunu (latent knowledge state) çıkararak içeriği, zorluk derecesini ve pedagojik ipuçlarını dinamik olarak kişiselleştirir.

Bu ekosistemin hesaplamalı kalbini **Bilgi İzleme (Knowledge Tracing - KT)** modelleri oluşturur. 1990'larda Gizli Markov Modelleri (HMM) üzerine kurulan **Bayesyen Bilgi İzleme (BKT)** ve psikometrik **Madde Tepki Kuramı (IRT)** yaklaşımları; günümüzde yinelemeli sinir ağları (**DKT**), Rasch-düzenlileştirmeli Öz-Dikkat mekanizmaları (**AKT/SAKT**) ve kavramsal önkoşul çizgeleri (knowledge graphs) ile birleşerek hem yüksek tahmin doğruluğu hem de pedagojik yorumlanabilirlik sunmaktadır.

---

## 📐 2. Matematiksel ve Biçimsel Modeller

### 2.1. Bayesyen Bilgi İzleme (BKT) Gizli Markov Güncellemesi
Bir beceri (Knowledge Component - KC) için $t$ anındaki gizli ustalık durumu $L_t \in \{0, 1\}$, başlangıç olasılığı $P(L_0)$, öğrenme geçiş olasılığı $P(T)$, kayma (slip) $P(S) = P(O_t = 0 \mid L_t = 1)$ ve tahmin (guess) $P(G) = P(O_t = 1 \mid L_t = 0)$ parametreleriyle modellenir. Gözlem $o_t \in \{0, 1\}$ sonrası sonsal ustalık olasılığı:

$$P(L_t = 1 \mid o_t = 1) = \frac{P(L_t)(1 - P(S))}{P(L_t)(1 - P(S)) + (1 - P(L_t))P(G)}$$

$$P(L_t = 1 \mid o_t = 0) = \frac{P(L_t) P(S)}{P(L_t) P(S) + (1 - P(L_t))(1 - P(G))}$$

Bir sonraki denemeye geçiş güncellemesi:

$$P(L_{t+1} = 1) = P(L_t = 1 \mid o_t) + \left(1 - P(L_t = 1 \mid o_t)\right) P(T)$$

### 2.2. Üç Parametreli Lojistik IRT (3PL-IRT) ve Fisher Bilgisi
Öğrencinin gizli yetenek düzeyi $\theta_i \in \mathbb{R}$ ile $j$ maddesinin ayırt edicilik ($a_j$), güçlük ($b_j$) ve şans başarısı ($c_j$) parametreleri arasındaki ilişki:

$$P_j(\theta_i) = P(X_{ij} = 1 \mid \theta_i) = c_j + \frac{1 - c_j}{1 + \exp\left(-a_j(\theta_i - b_j)\right)}$$

**Bilgisayarlı Uyarlamalı Testlerde (CAT)** bir sonraki en bilgilendirici soru $j^*$, mevcut kestirim $\hat{\theta}$ noktasında **Fisher Bilgi Fonksiyonunu** maksimize ederek seçilir:

$$I_j(\hat{\theta}) = \frac{\left[P'_j(\hat{\theta})\right]^2}{P_j(\hat{\theta})\left(1 - P_j(\hat{\theta})\right)} = \frac{a_j^2 (1 - c_j) \, e^{-a_j(\hat{\theta} - b_j)}}{\left(c_j + e^{-a_j(\hat{\theta} - b_j)}\right) \left(1 + e^{-a_j(\hat{\theta} - b_j)}\right)^2}$$

### 2.3. Dikkat Tabanlı Bilgi İzleme (AKT) ve Unutma Çekirdeği
Modern KT mimarileri, çoklu beceriler arası etkileşimi ve Ebbinghaus unutma eğrisini yakalamak için zaman aralığı $\Delta t_{t,\tau}$ ile üstel azalan monoton dikkat ağırlıkları $\alpha_{t,\tau}$ kullanır:

$$\alpha_{t,\tau} = \text{softmax}\left( \frac{\exp(-\theta \cdot d(t, \tau)) \, \mathbf{q}_t^T \mathbf{k}_\tau}{\sqrt{d_k}} \right), \qquad \hat{y}_{t+1} = \sigma\left( \mathbf{w}^T \text{FFN}\left(\sum_{\tau \le t} \alpha_{t,\tau} \mathbf{v}_\tau\right) + b \right)$$

---

## 🏗️ 3. Sistem Mimarisi

```mermaid
graph TD
    UI["Öğrenci Etkileşim Arayüzü<br/>Soru Çözümü, Kodlama, İpucu Talebi"]
    Log["Telemetri &amp; Olay Akışı<br/>Doğruluk, Yanıt Süresi, İpucu Sayısı"]
    KT["Hibrit Bilgi İzleme Motoru<br/>BKT + 3PL-IRT + Attention KT"]
    KG["Müfredat Önkoşul Çizgesi<br/>(Knowledge Graph)"]
    Select["ZPD &amp; Fisher Bilgi Tabanlı<br/>Sonraki Madde / Görev Seçici"]
    Tutor["LLM Pedagojik İskele Modülü<br/>Sokratik Geri Bildirim"]

    UI --> Log
    Log --> KT
    KG --> KT
    KG --> Select
    KT -->|Güncel Ustalık Vektörü| Select
    Select --> UI
    Select -->|Yanlış Kavram Teşhisi| Tutor
    Tutor --> UI
```

---

## 📊 4. Karşılaştırmalı Analiz Matrisi

| Model Ailesi | Temel Mekanizma | Beceri Çapraz Transferi | Psikometrik Yorumlanabilirlik | Veri İhtiyacı |
| :--- | :--- | :---: | :--- | :---: |
| **BKT (Bayesyen)** | 2-Durumlu Gizli Markov Modeli | Yok (Bağımsız beceriler) | Çok Yüksek ($P(T), P(S), P(G)$) | Düşük |
| **PFA (Performance Factors)** | Lojistik Regresyon + Başarı/Hata Sayacı | Düşük | Yüksek | Düşük-Orta |
| **3PL-IRT / MIRT** | Gizli Yetenek ($\theta$) + Madde Parametresi | Orta (Çok boyutlu $\boldsymbol{\theta}$) | Çok Yüksek (CAT uyumlu) | Orta |
| **DKT (LSTM / GRU)** | Sürekli Gizli Durum Vektörü $\mathbf{h}_t$ | Yüksek | Düşük (Kara kutu gizli uzay) | Yüksek |
| **AKT / SAKT (Transformer)** | Rasch Gömme + Monoton Zaman Dikkati | Çok Yüksek | Orta-Yüksek (Dikkat ağırlıkları) | Yüksek |
| **LLM + Bilişsel Tanı (CD)** | Açık hata sınıflandırma + Sokratik ipucu | Çok Yüksek | Yüksek (Doğal dil açıklaması) | Orta (Fine-tuning) |

---

## 💻 5. Referans Python Uygulaması

Aşağıdaki Python modülü; hem bir beceri için **BKT sonsal olasılık güncellemesini** hem de **3PL-IRT Fisher Bilgisi tabanlı uyarlamalı soru seçimini** ve maksimum olabilirlik (Newton-Raphson / ızgara) $\hat{\theta}$ kestirimini uygular:

```python
"""
Hibrit BKT Ustalık İzleyici ve 3PL-IRT Fisher Bilgi Tabanlı Uyarlamalı Madde Seçici
"""
from dataclasses import dataclass
from typing import Dict, List, Set, Tuple
import math


@dataclass(frozen=True)
class BKTParams:
    p_init: float = 0.25
    p_transit: float = 0.15
    p_slip: float = 0.10
    p_guess: float = 0.20


@dataclass(frozen=True)
class IRTItem:
    item_id: str
    a: float  # Ayırt edicilik (discrimination)
    b: float  # Güçlük (difficulty)
    c: float  # Şans başarısı (pseudo-guessing)


def bkt_update(p_mastery: float, correct: bool, params: BKTParams) -> float:
    """Bayes kuralı ile BKT ustalık olasılığını günceller ve geçişi uygular."""
    if correct:
        num = p_mastery * (1.0 - params.p_slip)
        den = num + (1.0 - p_mastery) * params.p_guess
    else:
        num = p_mastery * params.p_slip
        den = num + (1.0 - p_mastery) * (1.0 - params.p_guess)
    posterior = num / max(den, 1e-12)
    return posterior + (1.0 - posterior) * params.p_transit


def irt_3pl_prob(theta: float, item: IRTItem) -> float:
    z = max(-30.0, min(30.0, item.a * (theta - item.b)))
    return item.c + (1.0 - item.c) / (1.0 + math.exp(-z))


def irt_fisher_information(theta: float, item: IRTItem) -> float:
    """3PL modeli altında theta noktasındaki Fisher bilgisini hesaplar."""
    p = irt_3pl_prob(theta, item)
    q = max(1.0 - p, 1e-12)
    p_star = (p - item.c) / max(1.0 - item.c, 1e-12)
    return (item.a ** 2) * (q / max(p, 1e-12)) * (p_star ** 2)


def estimate_theta_eap(
    responses: List[Tuple[IRTItem, bool]],
    grid_min: float = -4.0,
    grid_max: float = 4.0,
    steps: int = 81,
) -> float:
    """Standart normal önsel ile EAP (Expected A Posteriori) yetenek kestirimi."""
    step_size = (grid_max - grid_min) / (steps - 1)
    num, den = 0.0, 0.0
    for idx in range(steps):
        theta = grid_min + idx * step_size
        log_prior = -0.5 * (theta ** 2)
        log_lik = 0.0
        for item, is_correct in responses:
            p = max(1e-9, min(1.0 - 1e-9, irt_3pl_prob(theta, item)))
            log_lik += math.log(p if is_correct else (1.0 - p))
        weight = math.exp(log_prior + log_lik)
        num += theta * weight
        den += weight
    return num / max(den, 1e-12)


def select_next_adaptive_item(
    theta_hat: float,
    item_bank: List[IRTItem],
    administered: Set[str],
) -> IRTItem:
    """Henüz sorulmamış maddeler arasından maksimum Fisher bilgisi vereni seçer."""
    candidates = [it for it in item_bank if it.item_id not in administered]
    if not candidates:
        raise ValueError("Madde havuzunda uygulanacak soru kalmadı.")
    return max(candidates, key=lambda it: irt_fisher_information(theta_hat, it))
```

---

## 📚 6. Kanonik Bibliyografya ve Temel Eserler

1. **Corbett, A. T., & Anderson, J. R. (1994):** *“Knowledge Tracing: Modeling the Acquisition of Procedural Knowledge”*, User Modeling and User-Adapted Interaction, 4(4), 253–278.
2. **Lord, F. M. (1980):** *“Applications of Item Response Theory to Practical Testing Problems”*, Lawrence Erlbaum Associates.
3. **Pavlik, P. I., Cen, H., & Koedinger, K. R. (2009):** *“Performance Factors Analysis — A New Alternative to Knowledge Tracing”*, AIED 2009, pp. 531–538.
4. **Piech, C., Bassen, J., Huang, J., Ganguli, S., Sahami, M., Guibas, L. J., & Sohl-Dickstein, J. (2015):** *“Deep Knowledge Tracing”*, Advances in Neural Information Processing Systems (NeurIPS 28).
5. **Pandey, S., & Karypis, G. (2019):** *“A Self-Attentive Model for Knowledge Tracing”*, Proceedings of EDM 2019.
6. **Ghosh, A., Heffernan, N., & Lan, A. S. (2020):** *“Context-Aware Attentive Knowledge Tracing”*, Proceedings of ACM SIGKDD 2020.
7. **Vie, J. J., & Kashima, H. (2019):** *“Knowledge Tracing Machines: Factorization Machines for Knowledge Tracing”*, Proceedings of AAAI 2019.

---

## 🔬 7. Açık Araştırma Problemleri (2026+)

- **Çok Modlu ve Açık Uçlu Bilişsel Tanı:** Yalnızca doğru/yanlış ikili yanıtlar yerine, öğrencinin serbest metin, kod veya adım adım matematiksel ispat süreçlerinden kavram yanılgılarını (misconceptions) çıkaran LLM-entegre KT mimarileri.
- **Soğuk Başlangıç (Cold-Start) ve Alanlar Arası Transfer:** Yeni eklenen bir ders veya soru havuzunda etkileşim verisi olmadan içerik semantiği üzerinden başlangıç $b_j$ ve önkoşul ağırlıklarının sıfır-atışlı (zero-shot) kestirimi.
- **Bilgi İzlemede Algoritmik Adalet ve Önyargı Giderme:** Sosyoekonomik veya dilsel farklılıkların yetenek $\theta$ kestiriminde sistematik sapma (Differential Item Functioning - DIF) üretmesinin önlenmesi.
- **Pedagojik Keşif-Sömürü (Exploration-Exploitation) Dengesi:** Uzun vadeli kalıcı öğrenmeyi (retention) anlık doğruluk oranının önüne koyan pekiştirmeli müfredat planlaması.
