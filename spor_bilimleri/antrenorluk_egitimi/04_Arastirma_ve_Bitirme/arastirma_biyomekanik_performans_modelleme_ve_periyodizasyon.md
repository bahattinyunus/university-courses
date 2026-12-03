# 🏋️ Biyomekanik Performans Modelleme, Yük Takibi ve Antrenman Periyodizasyonu
### *İleri Antrenörlük Bilimi Araştırma Raporu & Fizyolojik Sistem Mühendisliği Monografı (2026+)*

> **Odak Alanı:** Banister Impulse-Response Modeli, Akut:Kronik İş Yükü Oranı (ACWR), Ters Dinamik Biyomekanik, Doğrusal Olmayan Periyodizasyon

> *“Antrenman bilimi, biyolojik dokuya uygulanan mekanik stres ile nöro-endokrin adaptasyon arasındaki doğrusal olmayan faz gecikmesini mühendislik hassasiyetiyle yönetme sanatıdır.”*

---

## 📌 1. Giriş ve Kuramsal Temeller

Elit sporcularda atletik performansın optimizasyonu, bir yandan yüksek antrenman uyaranları ile fizyolojik kapasiteyi (VO2max, kuvvet-hız profili, nöromüsküler verimlilik) maksimize etmeyi, diğer yandan ise aşırı yüklenme (overtraining) ve yumuşak doku yaralanması riskini minimize etmeyi gerektirir. Geleneksel lineer periyodizasyon şemaları, sporcular arası bireysel genetik yanıt değişkenliğini ve maç fikstürünün yarattığı düzensiz stresi açıklamakta yetersiz kalmaktadır.

Modern antrenörlük bilimi, dış yük (GPS ivmelenme, kuvvet platformu yer tepki kuvvetleri) ile iç yükü (kalp hızı değişkenliği, laktat eğrisi, algılanan zorluk derecesi - sRPE) birleştiren **sistem dinamikleri modelleri** ve **ters dinamik biyomekanik çözücüler** aracılığıyla bireyselleştirilmiş adaptasyon yörüngeleri oluşturmaktadır.

---

## 📐 2. Matematiksel ve Biçimsel Modeller

### 2.1. Banister Impulse-Response (Fitness–Fatigue) Diferansiyel Sistemi
Banister (1975) tarafından önerilen iki bölmeli sistemde, $t$ günündeki günlük antrenman yükü dürtüsü $w(t)$ verildiğinde, pozitif adaptasyon bileşeni olan zindelik ($g(t)$) ve negatif bileşen olan yorgunluk ($h(t)$) birinci mertebeden doğrusal diferansiyel denklemlerle tanımlanır:

$$\frac{dg(t)}{dt} = -\frac{1}{\tau_1} g(t) + k_1 w(t), \qquad \frac{dh(t)}{dt} = -\frac{1}{\tau_2} h(t) + k_2 w(t)$$

Burada $\tau_1$ zindelik bozunma zaman sabitini ($35\text{–}50$ gün), $\tau_2$ ise yorgunluk toparlanma zaman sabitini ($5\text{–}15$ gün) ifade eder ($\tau_1 > \tau_2$). Ayrık günlük adımlarla anlık performans çıktısı $p(t)$ başlangıç seviyesi $p_0$ üzerine konvolüsyon toplamıyla yazılır:

$$p(t) = p_0 + k_1 \sum_{i=1}^{t-1} w(i) e^{-(t-i)/\tau_1} - k_2 \sum_{i=1}^{t-1} w(i) e^{-(t-i)/\tau_2}$$

### 2.2. Üstel Ağırlıklı Hareketli Ortalama (EWMA) Tabanlı ACWR
Sınır etkilerini gidermek amacıyla Williams ve ark. (2017) tarafından önerilen EWMA formülasyonunda, akut ($N_a = 7$ gün) ve kronik ($N_c = 28$ gün) pencereler için sönümleme faktörü $\lambda = \frac{2}{N + 1}$ olmak üzere yük takibi şöyle güncellenir:

$$\text{EWMA}_t = w_t \cdot \lambda + (1 - \lambda) \cdot \text{EWMA}_{t-1}, \qquad \text{ACWR}_t = \frac{\text{EWMA}_{t, \text{akut}}}{\text{EWMA}_{t, \text{kronik}}}$$

### 2.3. Çok Eklemli Ters Dinamik (Inverse Dynamics) Eklem Momenti
Alt ekstremite patlayıcı hareketlerinde $j$-inci eklemdeki net içsel kas momenti $\boldsymbol{\tau}_j$, Newton-Euler denklemleriyle yer tepki kuvveti $\mathbf{F}_k$ ve segment atalet tensörü $\mathbf{I}_j$ üzerinden hesaplanır:

$$\boldsymbol{\tau}_j = \mathbf{I}_j \boldsymbol{\alpha}_j + \boldsymbol{\omega}_j \times (\mathbf{I}_j \boldsymbol{\omega}_j) - \sum_{k} \left( \mathbf{r}_{jk} \times \mathbf{F}_k \right) - \mathbf{r}_{j, \text{CoM}} \times m_j \mathbf{g}$$

---

## 🏗️ 3. Sistem Mimarisi

```mermaid
graph TD
    IMU["Giyilebilir IMU GPS ve Kuvvet Platformu"]
    HRV["Otonom Ic Yuk Akisi HRV sRPE Laktat"]
    Bio["Ters Dinamik Biyomekanik Cozucu"]
    EWMA["Cok Olcekli Yuk Motoru EWMA ACWR"]
    ODE["Banister Fitness-Fatigue Kalibrasyon Cekirdegi"]
    Opt["Kisitli Periyodizasyon ve Tapering Optimizasyonu"]
    Coach["Antrenor Karar Paneli ve Mikro-Dongu"]

    IMU --> Bio
    IMU --> EWMA
    HRV --> ODE
    Bio --> EWMA
    EWMA --> ODE
    ODE --> Opt
    Opt --> Coach
```

---

## 📊 4. Karşılaştırmalı Analiz Matrisi

| Modelleme Yaklaşımı | Zaman Sabiti Duyarlılığı | Bireyselleştirme Kapasitesi | Veri Gürültü Direnci | Saha Uygulanabilirliği |
| :--- | :---: | :---: | :---: | :---: |
| **Klasik Yuvarlanan ACWR** | Düşük (eşit ağırlık) | Düşük | Orta | Yüksek (hızlı saha taraması) |
| **EWMA ACWR** | Yüksek (yakın geçmiş ağırlıklı) | Orta | Yüksek | Yüksek (günlük yük uyarısı) |
| **Banister Impulse-Response** | Çok Yüksek ($\tau_1, \tau_2$ uyumu) | Yüksek (parametre kestirimi) | Orta (aykırı değer hassas) | Orta (düzenli test gerektirir) |
| **Doğrusal Olmayan Durum-Uzayı** | Dinamik ($\tau_2(w)$ yüke bağlı) | Çok Yüksek | Yüksek (Kalman/Bayes) | Araştırma ve elit kulüp düzeyi |
| **Kas-İskelet Ters Dinamiği** | Anlık (milisaniye) | Çok Yüksek (antropometrik) | Düşük (marker/IMU kayması) | Laboratuvar ve hibrit analiz |

---

## 💻 5. Referans Python Uygulaması

```python
"""Antrenman Periyodizasyonu: Banister Fitness-Fatigue ve EWMA ACWR Simülatörü"""
import math
from typing import List, Tuple

def simulate_banister_model(
    loads: List[float], p0: float = 100.0, k1: float = 0.015, k2: float = 0.028, tau1: float = 42.0, tau2: float = 10.0
) -> Tuple[List[float], List[float], List[float]]:
    """Ayrık Banister dürtü-yanıt denklemini çözer: (zindelik, yorgunluk, net_performans)."""
    fitness, fatigue, performance = [], [], []
    d1, d2 = math.exp(-1.0 / tau1), math.exp(-1.0 / tau2)
    g_t, h_t = 0.0, 0.0
    for w_t in loads:
        g_t = g_t * d1 + k1 * w_t
        h_t = h_t * d2 + k2 * w_t
        fitness.append(g_t)
        fatigue.append(h_t)
        performance.append(p0 + g_t - h_t)
    return fitness, fatigue, performance

def compute_ewma_acwr(loads: List[float], acute_days: int = 7, chronic_days: int = 28) -> List[float]:
    """Günlük yük serisi üzerinden EWMA tabanlı Akut:Kronik İş Yükü Oranını hesaplar."""
    if not loads:
        return []
    la, lc = 2.0 / (acute_days + 1.0), 2.0 / (chronic_days + 1.0)
    ea, ec = loads[0], loads[0]
    ratios: List[float] = []
    for w in loads:
        ea = w * la + (1.0 - la) * ea
        ec = w * lc + (1.0 - lc) * ec
        ratios.append(ea / ec if ec > 1e-6 else 1.0)
    return ratios

if __name__ == "__main__":
    loads = [420.0] * 14 + [580.0] * 7 + [220.0] * 7
    _, _, perf = simulate_banister_model(loads)
    acwr = compute_ewma_acwr(loads)
    print(f"21. Gün Performans: {perf[20]:.2f} | ACWR: {acwr[20]:.2f}")
    print(f"28. Gün (Taper Sonu) Performans: {perf[-1]:.2f} | ACWR: {acwr[-1]:.2f}")
```

---

## 📚 6. Kanonik Bibliyografya ve Temel Eserler

1. **Banister, E. W., Calvert, T. W., Savage, M. V., & Bach, T. (1975):** *“A Systems Model of Training for Athletic Performance”*, Australian Journal of Sports Medicine, 7(3), 57–61.
2. **Williams, S., West, S., Cross, M. J., & Stokes, K. A. (2017):** *“Better Way to Determine the Acute:Chronic Workload Ratio?”*, British Journal of Sports Medicine, 51(3), 209–210.
3. **Gabbett, T. J. (2016):** *“The Training—Injury Prevention Paradox: Should Athletes Be Training Smarter and Harder?”*, British Journal of Sports Medicine, 50(5), 273–280.
4. **Busso, T. (2003):** *“Variable Dose-Response Relationship Between Exercise Training and Performance”*, Medicine & Science in Sports & Exercise, 35(7), 1188–1195.
5. **Winter, D. A. (2009):** *“Biomechanics and Motor Control of Human Movement”*, 4th Edition, John Wiley & Sons.
6. **Issurin, V. B. (2010):** *“New Horizons for the Methodology and Physiology of Training Periodization”*, Sports Medicine, 40(3), 189–206.
7. **Impellizzeri, F. M., Tenan, M. S., Kempton, T., Novak, A., & Coutts, A. J. (2020):** *“Acute:Chronic Workload Ratio: Conceptual Issues and Fundamental Pitfalls”*, International Journal of Sports Physiology and Performance.

---

## 🔬 7. Açık Araştırma Problemleri (2026+)

- **Bireysel Kas-İskelet Dijital İkizleri (Musculoskeletal Digital Twins):** Giyilebilir IMU verilerinden gerçek zamanlı sonlu elemanlar ve ters dinamik çözümüyle aşil tendonu ve ön çapraz bağ (ACL) mikro-hasar birikiminin öngörülmesi.
- **Zamanla Değişen Parametreli Doğrusal Olmayan Banister Modelleri:** Sporcunun uyku kalitesi, seyahat stresi ve psikolojik yüküne göre $\tau_1(t), \tau_2(t)$ zaman sabitlerinin Bayesyen Kalman filtresiyle dinamik güncellenmesi.
- **Çok Hedefli Pekiştirmeli Öğrenme ile Mikro-Döngü Sentezi:** Sezon içi sıkışık fikstürde yaralanma olasılığını sınır altında tutarak kritik müsabaka gününde zirve performansı garantileyen stokastik optimal kontrol politikaları.
