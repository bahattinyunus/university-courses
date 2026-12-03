# ⚽ Futbol Analitiği: Beklenen Gol (xG), Mekânsal Kontrol ve Dinamik Pozisyon Değerleme
### *İleri Spor Bilimleri Araştırma Raporu & Hesaplamalı Taktik Monografı (2026+)*

> **Odak Alanı:** Beklenen Gol (xG), Pitch Control (Mekânsal Kontrol), Expected Possession Value (EPV), Takip Verisi Modellemesi

> *“Modern futbol sahası artık yalnızca fiziksel mücadelenin değil; uzay-zamansal olasılık yoğunluklarının ve çok etmenli oyun kuramının sürekli yeniden hesaplandığı dinamik bir topolojik alandır.”*

---

## 📌 1. Giriş ve Kuramsal Temeller

Futbol analitiği son on yılda, yalnızca topa temas anlarını kaydeden ayrık olay verilerinden (event data), tüm oyuncuların ve topun 25 Hz frekansındaki koordinatlarını içeren yüksek çözünürlüklü optik ve GPS takip verilerine (tracking data) geçiş yapmıştır. Klasik şut sayısı veya isabet oranı gibi sonuç odaklı metrikler, futbolun düşük skorlu doğası gereği yüksek rastgelelik (variance) barındırır ve taktiksel kaliteyi önyargısız biçimde ölçemez.

Bu eksikliği gidermek amacıyla geliştirilen **Beklenen Gol (Expected Goals - xG)** modelleri şut kalitesini bağlamsal faktörlerle nicelleştirirken, **Mekânsal Kontrol (Pitch Control)** ve **Beklenen Top Sahipliği Değeri (Expected Possession Value - EPV)** çerçeveleri ise topsuz koşuları, alan paylaşımını ve pas seçeneklerinin gizli değerini sürekli uzay-zaman düzleminde modellemektedir.

---

## 📐 2. Matematiksel ve Biçimsel Modeller

### 2.1. Lojistik ve Bağlamsal Beklenen Gol (xG) Formülasyonu
Bir şutun golle sonuçlanma olasılığı, şut anındaki geometrik ve savunma baskısı öznitelik vektörü $\mathbf{x} \in \mathbb{R}^d$ (kaleye uzaklık $r$, şut açısı $\theta$, kaleci konumu, savunma engelleme konisi, vücut bölümü ve asist tipi) üzerinden lojistik regresyon veya gradyan artırımlı karar ağaçları ile tahmin edilir:

$$P(\text{Gol} = 1 \mid \mathbf{x}) = \text{xG}(\mathbf{x}) = \sigma(\mathbf{w}^T \phi(\mathbf{x}) + b) = \frac{1}{1 + \exp\left(-(\mathbf{w}^T \phi(\mathbf{x}) + b)\right)}$$

Kale direkleri arasındaki görünür açı $\theta$ (kale genişliği $W = 7.32\text{ m}$), şut koordinatı $(x, y)$'nin kale merkezine $(x_g, y_g)$ göre konumuyla şöyle tanımlanır:

$$\theta(x, y) = \arctan\left( \frac{W \cdot (x_g - x)}{(x_g - x)^2 + (y - y_g)^2 - (W/2)^2} \right)$$

### 2.2. Fizik Tabanlı Mekânsal Kontrol (Pitch Control) ve Varış Süresi
Spearman (2018) yaklaşımına göre saha üzerindeki hedef nokta $\mathbf{r} \in \mathbb{R}^2$ üzerinde $t$ anında $i$-inci oyuncunun kontrol olasılığı, reaksiyon süresi ($\tau_r$) ve maksimum hız ($v_{\max}$) kısıtları altındaki beklenen varış süresi $T_{\text{int}, i}(\mathbf{r})$ üzerinden hesaplanır:

$$T_{\text{int}, i}(\mathbf{r}) = \tau_r + \frac{\|\mathbf{r} - (\mathbf{p}_i + \mathbf{v}_i \tau_r)\|_2}{v_{\max}}, \qquad f_i(t, \tau, \mathbf{r}) = \frac{1}{1 + \exp\left( -\frac{\tau - T_{\text{int}, i}(\mathbf{r})}{s} \right)}$$

Topun $\mathbf{r}$ noktasına ulaşma sürecinde hücum takımının ($\mathcal{A}$) toplam mekânsal kontrol olasılığı, savunma ($\mathcal{D}$) ile rekabet halinde anlık entegrasyonla elde edilir:

$$PC_{\mathcal{A}}(\mathbf{r}, t) = \int_0^{\infty} \lambda_{\text{ctrl}} \left(1 - PC_{\mathcal{A}} - PC_{\mathcal{D}}\right) \sum_{i \in \mathcal{A}} f_i(t, \tau, \mathbf{r}) \, d\tau$$

### 2.3. Beklenen Top Sahipliği Değeri (EPV) Ayrıştırması
Bir $S_t$ oyun durumunun beklenen gol değeri, pas, dripling ve şut kararlarının koşullu olasılıkları üzerinden ayrıştırılır:

$$\text{EPV}(S_t) = \sum_{a \in \{\text{şut, pas, dripling}\}} P(a \mid S_t) \cdot \mathbb{E}\left[ V(S_{t+1}) \mid S_t, a \right]$$

---

## 🏗️ 3. Sistem Mimarisi

```mermaid
graph TD
    Track["Optik ve GPS Takip Verisi 25 Hz"]
    Event["Senkronize Olay Verisi Pas ve Sut"]
    Kin["Kinematik Durum Kestiricisi Kalman Filtresi"]
    PC["Mekansal Kontrol Motoru Pitch Control"]
    XG["Baglamsal xG ve Pas Riski Modulu"]
    EPV["EPV Karar ve Pozisyon Degerleme Katmani"]
    Dash["Taktik Karar Destek Arayuzu"]

    Track --> Kin
    Event --> XG
    Kin --> PC
    Kin --> XG
    PC --> EPV
    XG --> EPV
    EPV --> Dash
```

---

## 📊 4. Karşılaştırmalı Analiz Matrisi

| Analitik Model | Veri Gereksinimi | Mekânsal Çözünürlük | Topsuz Oyun Temsili | Hesaplama Maliyeti |
| :--- | :--- | :---: | :---: | :---: |
| **Klasik Şut xG (Lojistik)** | Olay verisi (x, y, vücut) | Ayrık şut anı | Yok | $\mathcal{O}(1)$ / şut |
| **360° Bağlamsal xG (XGBoost/GNN)** | Olay + dondurulmuş kare | Kısmi savunma konisi | Kısmi (anlık pozisyon) | $\mathcal{O}(N)$ / şut |
| **Voronoi Tessellation** | Takip verisi (25 Hz) | Sürekli 2B saha | Geometrik (hızsız) | $\mathcal{O}(N \log N)$ / kare |
| **Fizik Tabanlı Pitch Control** | Takip verisi (konum + hız) | Sürekli 2B olasılık | Tam (kinematik varış) | $\mathcal{O}(G \cdot N)$ / kare |
| **Derin Çizge EPV (Graph-EPV)** | Takip + olay senkronu | Sürekli uzay-zaman | Tam (etkileşim çizgesi) | Yüksek (GPU çıkarımı) |

---

## 💻 5. Referans Python Uygulaması

```python
"""Futbol Analitiği: Geometrik xG ve Kinematik Mekânsal Kontrol (Pitch Control) Hesaplayıcı"""
import math
from dataclasses import dataclass
from typing import List, Tuple

@dataclass
class PlayerState:
    player_id: str
    team: str  # "attack" veya "defense"
    x: float
    y: float
    vx: float
    vy: float
    max_speed: float = 8.5
    reaction_time: float = 0.7

def compute_shot_angle(x: float, y: float, goal_x: float = 105.0, goal_y: float = 34.0) -> float:
    dx, dy, w = max(goal_x - x, 0.01), y - goal_y, 7.32
    denom = dx ** 2 + dy ** 2 - (w / 2.0) ** 2
    return math.pi / 2.0 if denom <= 0.0 else max(0.0, math.atan((w * dx) / denom))

def estimate_logistic_xg(x: float, y: float, defenders_in_cone: int, is_header: bool = False) -> float:
    dist = math.hypot(105.0 - x, y - 34.0)
    angle = compute_shot_angle(x, y)
    logit = -1.25 - 0.115 * dist + 2.45 * angle - 0.42 * defenders_in_cone - (0.65 if is_header else 0.0)
    return 1.0 / (1.0 + math.exp(-logit))

def time_to_intercept(player: PlayerState, target: Tuple[float, float]) -> float:
    rx = player.x + player.vx * player.reaction_time
    ry = player.y + player.vy * player.reaction_time
    return player.reaction_time + (math.hypot(target[0] - rx, target[1] - ry) / player.max_speed)

def compute_pitch_control(
    players: List[PlayerState], target: Tuple[float, float], ball_time: float, s: float = 0.45
) -> float:
    att, dfn = 0.0, 0.0
    for p in players:
        prob = 1.0 / (1.0 + math.exp(-(ball_time - time_to_intercept(p, target)) / s))
        if p.team == "attack":
            att += prob
        else:
            dfn += prob
    return att / (att + dfn) if (att + dfn) > 1e-9 else 0.5

if __name__ == "__main__":
    xg_val = estimate_logistic_xg(x=93.0, y=31.5, defenders_in_cone=1)
    squad = [PlayerState("A9", "attack", 88.0, 28.0, 5.2, 1.1), PlayerState("D4", "defense", 91.5, 32.0, 3.0, -0.5)]
    pc_val = compute_pitch_control(squad, target=(95.0, 30.0), ball_time=1.4)
    print(f"xG: {xg_val:.3f} | Hücum Mekânsal Kontrolü: {pc_val:.3f}")
```

---

## 📚 6. Kanonik Bibliyografya ve Temel Eserler

1. **Spearman, W. (2018):** *“Beyond Expected Goals”*, MIT Sloan Sports Analytics Conference.
2. **Fernández, J., Bornn, L., & Cervone, D. (2019):** *“Decomposing the Immeasurable Sport: A Deep Learning Expected Possession Value Framework for Soccer”*, MIT Sloan Sports Analytics Conference.
3. **Decroos, T., Bransen, L., Van Haaren, J., & Davis, J. (2019):** *“Actions Speak Louder than Goals: Valuing Player Actions in Soccer (VAEP)”*, ACM SIGKDD.
4. **Rathke, A. (2017):** *“An Examination of Expected Goals and Shot Efficiency in Soccer”*, Journal of Human Sport and Exercise.
5. **Tuyls, K., Omidshafiei, S., Muller, P., et al. (2021):** *“Game Plan: What AI Can Do for Football, and What Football Can Do for AI”*, Journal of Artificial Intelligence Research (JAIR).
6. **Anzer, G., & Bauer, P. (2021):** *“A Goal Scoring Probability Model for Shots Based on Synchronized Positional and Event Data in Football (Soccer)”*, Frontiers in Sports and Active Living.
7. **Sumpter, D. (2016):** *“Soccermatics: Mathematical Adventures in the Beautiful Game”*, Bloomsbury Sigma.

---

## 🔬 7. Açık Araştırma Problemleri (2026+)

- **Çok Etmenli Karşı-Olgusal (Counterfactual) Taktik Simülasyonu:** Bir savunma oyuncusunun 1.5 m geride konumlanması veya bir orta sahanın farklı bir koşu koridoru seçmesi durumunda $\Delta\text{EPV}$ değişiminin nedensel çizge ağlarıyla (Causal GNN) hesaplanması.
- **Topsuz Koşu ve Aldatıcı Hareket (Decoy Run) Kredi Dağıtımı:** Topa hiç dokunmadan savunma bloğunu kırarak takım arkadaşına mekânsal kontrol kazandıran topsuz oyunculara Shapley değerleri üzerinden adil EPV payı atanması.
- **Tek Kamera Yayın Görüntüsünden Sıfır Gecikmeli 3B Kinematik:** Kulüp içi optik kamera sistemi olmadan standart televizyon yayınlarından homografi ve monoküler derinlik kestirimi ile canlı Pitch Control üretimi.
