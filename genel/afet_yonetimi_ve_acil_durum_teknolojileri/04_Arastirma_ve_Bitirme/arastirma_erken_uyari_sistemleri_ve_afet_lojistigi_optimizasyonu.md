# 🚨 Erken Uyarı Sistemleri ve Stokastik Afet Lojistiği Optimizasyonu
### *Afet Teknolojileri ve İnsani Harekat Araştırması Monografı (2026+)*

> **Odak Alanı:** Deprem Erken Uyarı (EEW), İki Aşamalı Stokastik Programlama, İnsani Yardım Rotalama (VRP), CVaR Adalet Kısıtları
> *“Afet anında kazanılan her saniye fiziksel bir dalga hızına karşı verilen yarıştır; lojistik ise belirsizliğin ortasında hayat kurtaran en kısa yolu matematiksel olarak inşa etme sanatıdır.”*

---

## 📌 1. Giriş ve Kuramsal Temeller

Büyük ölçekli doğal afetlerde (deprem, taşkın, orman yangını) müdahale performansı iki kritik eksenin senkronizasyonuna dayanır: (1) yıkıcı enerji ulaşmadan önce milisaniye/saniye mertebesinde bildirim üreten **Gerçek Zamanlı Erken Uyarı Sistemleri (EWS)** ve (2) hasar görmüş, kısmen erişilemez ulaşım ağları üzerinde kısıtlı kaynakları dağıtan **Afet Lojistiği ve İnsani Yardım Optimizasyonu**.

Klasik deterministik lojistik modeller, afet sonrası talep sıçramalarını, yol yıkılmalarını ve ikincil tehlikeleri (artçı sarsıntı, heyelan) yakalamakta yetersiz kalır. Çağdaş afet mühendisliği; P-dalgası/S-dalgası kinematiğini Bayesian merkez üssü kestirimiyle birleştiren fizik tabanlı uyarı motorlarını, **İki Aşamalı Stokastik Programlama (Two-Stage Stochastic Programming)** ve **Dağılımsal Olarak Gürbüz Optimizasyon (DRO)** çerçevelerine bağlayarak uçtan uca kapalı döngü karar destek mimarileri kurmaktadır.

---

## 📐 2. Matematiksel ve Biçimsel Modeller

### 2.1. Sismik P/S Dalgası Öncü Süre (Lead-Time) ve Şiddet Kestirimi
Deprem odağı $\mathbf{x}_0 \in \mathbb{R}^3$, istasyon kümesi $\mathcal{S} = \{\mathbf{s}_k\}$ ve hedef yerleşim noktası $\mathbf{x}$ için yıkıcı S-dalgası (veya yüzey dalgaları) ulaşmadan önceki net uyarı süresi $T_{\text{lead}}(\mathbf{x})$, ilk algılayan $m$ istasyonun tetikleme gecikmesi $\Delta t_{\text{det}}(m)$ ve telemetri/hesaplama süresi $\Delta t_{\text{proc}}$ üzerinden hesaplanır:

$$T_{\text{lead}}(\mathbf{x}) = \frac{\|\mathbf{x} - \mathbf{x}_0\|_2}{v_S} - \left( \max_{k \in \mathcal{S}_m} \frac{\|\mathbf{s}_k - \mathbf{x}_0\|_2}{v_P} + \Delta t_{\text{proc}} \right)$$

Burada $v_P \approx 6.0\text{ km/s}$ ve $v_S \approx 3.5\text{ km/s}$ kabuk hızlarıdır. İlk $3\text{ sn}$'lik P-dalgası penceresinden çıkarılan baskın periyot $\tau_c$ ve pik yerdeğiştirme $P_d$ ile anlık moment büyüklüğü $\hat{M}_w$ kestirilir ve Yer Hareketi Tahmin Denklemi (GMPE) üzerinden pik yer ivmesinin (PGA) kritik eşik $a_{\text{crit}}$ değerini aşma olasılığı değerlendirilir:

$$\mathbb{P}(\text{PGA}(\mathbf{x}) \ge a_{\text{crit}} \mid \hat{M}_w, R_{\text{rup}}) = 1 - \Phi\left( \frac{\ln a_{\text{crit}} - \mu_{\ln \text{PGA}}(\hat{M}_w, R_{\text{rup}})}{\sigma_{\text{total}}} \right)$$

### 2.2. İki Aşamalı Stokastik Afet Lojistiği ve Araç Rotalama (2S-VRP)
Birinci aşamada afet öncesi depo konumlandırma ve stok kararı $\mathbf{x} \in \mathcal{X}$ alınırken; ikinci aşamada afet senaryosu $\xi \in \Xi$ (talep $d_i(\xi)$, yol kapasitesi $\tilde{u}_{ij}(\xi)$ ve geçiş süresi $\tilde{t}_{ij}(\xi)$) gerçekleştiğinde telafi (recourse) rotalama kararı $\mathbf{y}(\xi)$ verilir:

$$\min_{\mathbf{x} \in \mathcal{X}} \; \mathbf{c}^T \mathbf{x} + (1 - \lambda)\,\mathbb{E}_{\xi}[Q(\mathbf{x}, \xi)] + \lambda\,\text{CVaR}_{\alpha}[Q(\mathbf{x}, \xi)]$$

İkinci aşama telafi maliyeti $Q(\mathbf{x}, \xi)$, karşılanamayan talep cezası $\pi_i$, ulaşım süresi ve araç kapasitesi kısıtları altında tanımlanır:

$$Q(\mathbf{x}, \xi) = \min_{\mathbf{y}, \mathbf{z}, \mathbf{u} \ge 0} \left\{ \sum_{i \in \mathcal{V}_d} \pi_i u_i(\xi) + \sum_{k \in \mathcal{K}} \sum_{(i,j) \in \mathcal{A}} \tilde{t}_{ij}(\xi) y_{ijk}(\xi) \;\middle|\; \sum_{k} z_{ik}(\xi) + u_i(\xi) \ge d_i(\xi), \; \mathbf{y}(\xi) \in \mathcal{F}(\mathbf{x}, \xi) \right\}$$

Buradaki $\text{CVaR}_{\alpha}$ terimi, en kötü $\% (1 - \alpha)$ olasılıklı yıkım senaryolarında (tail risk) insani kaybı ve tedarik eşitsizliğini sınırlar.

---

## 🏗️ 3. Sistem Mimarisi

```mermaid
graph LR
    Sensors["Sismik İvmeölçerler, GNSS<br/>&amp; Uydu SAR / İHA Akışı"]
    EEW["P-Dalgası Tetikleyici &amp;<br/>Bayesian Odak Kestirimi"]
    Trigger["Otomatik Kesme (Scram)<br/>&amp; Halka Yayım Protokolü"]
    Surrogate["Yapısal Hasar &amp; Talep<br/>Kestirim Vekil Modeli"]
    Solver["İki Aşamalı Stokastik MILP<br/>&amp; CVaR Rotalama Motoru"]
    Dispatch["İHA / Kara Konvoyu<br/>Dinamik Görev Atama"]

    Sensors --> EEW
    EEW -->|S-Dalgası Öncesi| Trigger
    EEW --> Surrogate
    Surrogate -->|Senaryo Kümesi Xi| Solver
    Solver --> Dispatch
    Dispatch -.->|Geri Beslemeli Yol Durumu| Surrogate
```

---

## 📊 4. Karşılaştırmalı Analiz Matrisi

| Yaklaşım / Model | Belirsizlik Modelleme | Hesaplama Karmaşıklığı | Kuyruk Riski (Tail Risk) Koruması | Saha Tepki Süresi |
| :--- | :--- | :---: | :--- | :---: |
| **Deterministik VRP** | Yok (Nokta tahmin) | NP-Zor (Orta ölçekte hızlı) | Zayıf; yol kapanmalarında çöker | Saniyeler |
| **İki Aşamalı Stokastik (2S-SP)** | Bilinen senaryo dağılımı $\mathbb{P}$ | $\mathcal{O}(|\Xi| \cdot \text{MILP})$ | Beklenen değer odaklı; $\text{CVaR}$ ile güçlü | Dakikalar (Benders ayrıştırma) |
| **Dağılımsal Gürbüz (Wasserstein DRO)** | Belirsizlik topu $\mathcal{B}_{\epsilon}(\hat{\mathbb{P}})$ | İkinci derece konik / MILP | Çok Yüksek (En kötü dağılıma karşı) | Dakikalar |
| **Çok Ajanlı Pekiştirmeli Öğrenme** | Çevrimiçi MDP geçişleri | Eğitim: Yüksek / Çıkarım: $\mathcal{O}(|\mathcal{V}|)$ | Ödül şekillendirmeye bağlı | Milisaniye-Saniye |
| **Fizik Tabanlı EEW (FinDer/ElarmS)** | Gerçek zamanlı P-dalgası kestirimi | $\mathcal{O}(|\mathcal{S}|)$ akış işleme | Kritik altyapı kesme (scram) odaklı | $1 - 4$ Saniye |

---

## 💻 5. Referans Python Uygulaması

Aşağıdaki Python modülü; çok istasyonlu P/S dalgası öncü uyarı süresi hesabını ve senaryo tabanlı **ikinci aşama telafi (recourse) insani yardım dağıtım maliyetini** hesaplayan öz-yeterli bir karar destek prototipidir:

```python
"""
Deprem Erken Uyarı Öncü Süre Hesaplayıcı ve Senaryo Tabanlı Afet Lojistiği Değerlendiricisi
"""
from dataclasses import dataclass
from typing import Dict, List, Tuple
import math


@dataclass(frozen=True)
class Point2D:
    x_km: float
    y_km: float

    def distance_to(self, other: "Point2D") -> float:
        return math.hypot(self.x_km - other.x_km, self.y_km - other.y_km)


def compute_seismic_lead_time(
    epicenter: Point2D,
    depth_km: float,
    stations: List[Point2D],
    target: Point2D,
    min_stations: int = 3,
    vp_kms: float = 6.0,
    vs_kms: float = 3.5,
    processing_delay_s: float = 1.5,
) -> float:
    """
    İlk min_stations istasyonda P-dalgası algılandıktan sonra hedef şehirdeki
    S-dalgası öncesi net erken uyarı süresini (saniye) döndürür.
    """
    p_arrivals = sorted(
        math.hypot(s.distance_to(epicenter), depth_km) / vp_kms for s in stations
    )
    trigger_time = p_arrivals[min(min_stations - 1, len(p_arrivals) - 1)]
    s_arrival_target = math.hypot(target.distance_to(epicenter), depth_km) / vs_kms
    return s_arrival_target - (trigger_time + processing_delay_s)


def evaluate_two_stage_relief_cvar(
    prepositioned_stock: Dict[str, float],
    scenarios: List[Tuple[float, Dict[str, float], Dict[str, float]]],
    unmet_penalty: float = 100.0,
    alpha: float = 0.90,
) -> Dict[str, float]:
    """
    İki aşamalı stokastik afet lojistiğinde beklenen telafi maliyeti ve CVaR_alpha hesabı.
    Her senaryo: (olasılık, düğüm_talepleri, yol_erişilebilirlik_oranı)
    """
    scenario_losses: List[Tuple[float, float]] = []
    expected_cost = 0.0

    for prob, demand, link_avail in scenarios:
        recourse_cost = 0.0
        for node, req in demand.items():
            usable_supply = prepositioned_stock.get(node, 0.0) * link_avail.get(node, 1.0)
            unmet = max(0.0, req - usable_supply)
            recourse_cost += unmet * unmet_penalty
        scenario_losses.append((recourse_cost, prob))
        expected_cost += prob * recourse_cost

    # CVaR_alpha: En kötü (1 - alpha) kuyruk olasılığı üzerindeki koşullu beklenti
    scenario_losses.sort(key=lambda item: item[0], reverse=True)
    tail_mass = 1.0 - alpha
    accum_prob = 0.0
    cvar_num = 0.0
    for loss, prob in scenario_losses:
        if accum_prob >= tail_mass:
            break
        take = min(prob, tail_mass - accum_prob)
        cvar_num += loss * take
        accum_prob += take

    cvar = cvar_num / tail_mass if tail_mass > 1e-9 else scenario_losses[0][0]
    return {"expected_recourse_cost": expected_cost, "cvar_tail_cost": cvar}
```

---

## 📚 6. Kanonik Bibliyografya ve Temel Eserler

1. **Allen, R. M., & Kanamori, H. (2003):** *“The Potential for Earthquake Early Warning in Southern California”*, Science, 300(5620), 786–789.
2. **Allen, R. M., & Melgar, D. (2019):** *“Earthquake Early Warning: Advances, Scientific Challenges, and Societal Needs”*, Annual Review of Earth and Planetary Sciences, 47, 361–388.
3. **Barbarosoğlu, G., & Arda, Y. (2004):** *“A Two-Stage Stochastic Programming Framework for Transportation Planning in Disaster Response”*, Journal of the Operational Research Society, 55(1), 43–53.
4. **Rawls, C. G., & Turnquist, M. A. (2010):** *“Pre-Positioning of Emergency Supplies for Disaster Response”*, Transportation Research Part B: Methodological, 44(4), 521–534.
5. **Özdamar, L., Ekinci, E., & Küçükyazıcı, B. (2004):** *“Emergency Logistics Planning in Natural Disasters”*, Annals of Operations Research, 129, 217–245.
6. **Holguín-Veras, J., Pérez, N., Jaller, M., Van Wassenhove, L. N., & Aros-Vera, F. (2013):** *“On the Appropriate Objective Function for Post-Disaster Humanitarian Logistics Models”*, Journal of Operations Management, 31(5), 262–280.
7. **Bertsimas, D., Gupta, V., & Kallus, N. (2018):** *“Data-Driven Robust Optimization”*, Mathematical Programming, 167, 235–292.

---

## 🔬 7. Açık Araştırma Problemleri (2026+)

- **Sismik Çift-Dalga (Fibre-Optic DAS) ve Dağıtık Akustik Algılama:** Denizaltı ve şehir içi fiber optik kabloların yoğun sismik ağlara dönüştürülerek kör bölge (blind zone) yarıçapının daraltılması.
- **Gerçek Zamanlı Bayesian Senaryo Güncellemesi:** İHA ve uydu SAR görüntüleri geldikçe iki aşamalı stokastik MILP ağaçlarının saniyeler içinde sıcak başlatma (warm-start) ile yeniden çözülmesi.
- **İnsani Yoksunluk Maliyeti (Deprivation Cost) ve Etik Önceliklendirme:** Lojistik amaç fonksiyonlarında salt mesafe/maliyet yerine zamana göre üstel artan insan ıstırabı fonksiyonlarının adil ve şeffaf biçimde modellenmesi.
- **Haberleşme Kesintisinde Dağıtık Mesh Koordinasyonu:** Baz istasyonlarının devre dışı kaldığı durumlarda otonom araç ve dronların gecikmeye toleranslı ağlar (DTN) üzerinden mutabakatlı rota optimizasyonu yapması.
