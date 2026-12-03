# 🧩 Nöroçeşitlilik, Yardımcı Teknolojiler ve Evrensel Öğrenme Tasarımı (UDL)
### *Özel Eğitim Mühendisliği ve Erişilebilirlik Araştırması Monografı (2026+)*

> **Odak Alanı:** Evrensel Öğrenme Tasarımı (UDL), Çok Modlu AAC Çözümleme, Uyarlamalı Fitts Yasası, Bilişsel Yük Optimizasyonu
> *“Engel bireyin bedeninde veya zihninde değil, çevrenin tek tip varsayımlarında bulunur; evrensel tasarım ise her nörobilişsel profil için eşit erişim kanalları inşa etmektir.”*

---

## 📌 1. Giriş ve Kuramsal Temeller

**Evrensel Öğrenme Tasarımı (Universal Design for Learning - UDL)**, nörobilim bulgularına dayanarak öğrenme ortamlarını tek bir "ortalama öğrenci" miti yerine değişkenlik gösteren **tanıma (recognition)**, **stratejik (strategic)** ve **duyuşsal (affective)** sinir ağlarına göre yapılandırır. Otizm spektrum durumu (ASD), DEHB (ADHD), disleksi, motor konuşma bozuklukları ve duyusal farklılıkları kapsayan **nöroçeşitlilik** perspektifi; bireyi "normale yakınsatmayı" değil, bilişsel ve motor etkileşim bant genişliğini maksimize etmeyi hedefler.

**Yardımcı Teknolojiler (Assistive Technologies - AT)** alanında 2026+ paradigması; statik sembol panolarından ve sabit tarama hızlarından uzaklaşarak göz izleme (eye-gaze), P300/SSVEP beyin-bilgisayar arayüzleri (BCI), uyarlamalı Fitts Yasası hedef ölçekleme ve bağlamsal büyük dil modelleriyle desteklenen **Çok Modlu Alternatif ve Artırıcı İletişim (AAC)** sistemlerine evrilmiştir.

---

## 📐 2. Matematiksel ve Biçimsel Modeller

### 2.1. Çok Modlu AAC Bayesyen Niyet Çözümleme (Intent Decoding)
Motor kısıtlılık veya gürültülü sensör (göz izleme titremesi, anahtar tarama gecikmesi) altında kullanıcının hedeflediği sembol/sözcük $w_k \in \mathcal{V}$, bağlamsal dil önseli $P(w_k \mid c)$ ile $T$ zaman adımlı çok modlu gözlem dizisinin ($\mathbf{s}_{1:T} = \{s^{\text{gaze}}_t, s^{\text{switch}}_t, s^{\text{EEG}}_t\}$) birleştirilmesiyle çözümlenir:

$$P(w_k \mid \mathbf{s}_{1:T}, c) = \frac{P(w_k \mid c) \prod_{t=1}^T P(\mathbf{s}_t \mid w_k)}{\sum_{j \in \mathcal{V}} P(w_j \mid c) \prod_{t=1}^T P(\mathbf{s}_t \mid w_j)}$$

Seçim eylemi, ardışık olasılık oranı testi (SPRT) mantığıyla sonsal belirsizlik (Shannon entropisi $H(W \mid \mathbf{s}_{1:T}, c)$) belirli bir güvenlik eşiği $\tau_H$ altına düştüğünde tetiklenir.

### 2.2. Motor Farklılıklara Uyarlanmış Fitts Yasası ve Etkin Verim
Klasik işaretçi hareket süresi $MT$, hedef mesafesi $D$ ve hedef genişliği $W$ ile logaritmik ölçeklenir. Tremor veya spastisiteye sahip kullanıcılarda hedef dağılımının standart sapması $\sigma_x$ kullanılarak **Etkin Genişlik** $W_e = 4.133\,\sigma_x$ ve bireyselleştirilmiş bilgi aktarım hızı (**Throughput**, $\text{bits/s}$) hesaplanır:

$$MT = a + b \, \log_2\left( \frac{D_e}{W_e} + 1 \right), \qquad TP = \frac{ID_e}{MT} = \frac{\log_2\left(\frac{D_e}{4.133\,\sigma_x} + 1\right)}{MT}$$

Arayüz motoru, kullanıcının anlık $\sigma_x$ dağılımını izleyerek $W_{\text{opt}}$ tuş boyutunu dinamik büyütür ve $TP$'yi maksimize eder.

### 2.3. UDL Bilişsel Yük Kısıtlı Çok Amaçlı Erişim Optimizasyonu
Sweller'ın **Bilişsel Yük Kuramı** uyarınca; çalışan bellek kapasitesi $C_{\text{WM}}$ aşılmadan, çoklu sunum ($R$), çoklu ifade ($E$) ve katılım ($A$) kipleri arasındaki öğrenme faydası maksimize edilir:

$$\max_{\pi \in \Pi_{\text{UDL}}} \; \sum_{m \in \{R, E, A\}} \omega_m \, U_m(\pi; \mathbf{p}_u) - \lambda_{\text{CL}} \max\left(0, \; L_{\text{intr}}(\pi) + L_{\text{extr}}(\pi) - C_{\text{WM}}(\mathbf{p}_u)\right)$$

Burada $\mathbf{p}_u$ bireyin duyusal eşiklerini (ör. görsel karmaşa hassasiyeti, işitsel gecikme toleransı), $L_{\text{extr}}(\pi)$ ise arayüzün yarattığı gereksiz (extraneous) bilişsel yükü ifade eder.

---

## 🏗️ 3. Sistem Mimarisi

```mermaid
graph TD
    Input["Çok Modlu Girdi Katmanı<br/>Göz İzleme, Anahtar Tarama, SSVEP, Ses"]
    Filter["Kalman / Saccade Gürültü Filtresi<br/>ve Motor Sapma Kestirimi"]
    Decoder["Bayesyen &amp; LLM Destekli<br/>AAC Niyet Çözümleyici"]
    Profile["Nörobilişsel Profil &amp;<br/>Duyusal Eşik Modeli"]
    UDL["UDL Uyarlama Politikası<br/>Sunum, İfade, Katılım Kipleri"]
    Output["Erişilebilir Çıktı<br/>Sentez Konuşma, Sade Metin, Dokunsal"]

    Input --> Filter
    Filter --> Decoder
    Filter -->|Motor Varyans Sigma_x| UDL
    Profile --> UDL
    Decoder --> UDL
    UDL --> Output
```

---

## 📊 4. Karşılaştırmalı Analiz Matrisi

| Yardımcı Teknoloji Modalitesi | İletişim Hızı (WPM) | Donanım / Kalibrasyon Yükü | Bilişsel Yük Profili | Birincil Hedef Kullanıcı Grubu |
| :--- | :---: | :--- | :--- | :--- |
| **Göz İzleme (Eye-Gaze AAC)** | $8 - 20$ WPM | Orta (Kızılötesi kalibrasyon) | Düşük-Orta (Göz yorgunluğu riski) | İleri motor yetersizlik, ALS, CP |
| **Uyarlamalı Anahtar Tarama** | $2 - 8$ WPM | Çok Düşük (Tek/çift anahtar) | Orta (Zamanlama dikkati gerektirir) | Ağır motor kısıtlılık |
| **P300 / SSVEP BCI Arayüzü** | $3 - 12$ WPM | Yüksek (EEG elektrot hazırlığı) | Yüksek (Görsel/dikkat yoğunluğu) | Kilitlenme sendromu (Locked-in) |
| **LLM Bağlamsal Sembol Tahmini** | $15 - 35$ WPM | Düşük (Yazılım tabanlı) | Çok Düşük (Tuş vuruşunu azaltır) | Konuşma güçlüğü, afazi, ASD |
| **UDL Çok Kipli Öğrenme İskelesi** | Etkileşimli | Düşük (Web/tablet uyumlu) | Kişiselleştirilmiş $C_{\text{WM}}$ sınırı | Disleksi, DEHB, nöroçeşitli sınıflar |

---

## 💻 5. Referans Python Uygulaması

Aşağıdaki Python kodu; kullanıcının işaretçi sapma verisinden **Uyarlamalı Fitts Yasası etkin hedef genişliği ve throughput ($TP$)** hesabını, ayrıca göz/anahtar gözlemleri üzerinde **Bayesyen AAC sembol niyet çözümleyicisini** uygular:

```python
"""
Uyarlamalı Fitts Yasası Hedef Boyutlandırıcı ve Bayesyen AAC Niyet Çözümleyici
"""
from dataclasses import dataclass
from typing import Dict, List, Tuple
import math


@dataclass(frozen=True)
class Point:
    x: float
    y: float


def adaptive_fitts_metrics(
    target_center: Point,
    start_point: Point,
    hit_offsets_x: List[float],
    movement_time_s: float,
    min_width_px: float = 32.0,
) -> Dict[str, float]:
    """
    Kullanıcının motor sapma dağılımından (sigma_x) etkin genişlik (W_e),
    zorluk indeksi (ID_e), Throughput (bits/s) ve önerilen hedef genişliğini döndürür.
    """
    n = len(hit_offsets_x)
    if n < 2 or movement_time_s <= 0.0:
        raise ValueError("Geçerli sapma örneklemi ve pozitif hareket süresi gerekli.")

    mean_x = sum(hit_offsets_x) / n
    variance = sum((dx - mean_x) ** 2 for dx in hit_offsets_x) / (n - 1)
    sigma_x = max(math.sqrt(variance), 1e-3)

    effective_width = 4.133 * sigma_x
    effective_distance = math.hypot(
        target_center.x - start_point.x, target_center.y - start_point.y
    )
    id_effective = math.log2((effective_distance / effective_width) + 1.0)
    throughput = id_effective / movement_time_s
    recommended_width = max(min_width_px, effective_width * 1.15)

    return {
        "sigma_x": sigma_x,
        "effective_width": effective_width,
        "id_effective_bits": id_effective,
        "throughput_bps": throughput,
        "recommended_width_px": recommended_width,
    }


def bayesian_aac_decode(
    vocab_priors: Dict[str, float],
    symbol_centers: Dict[str, Point],
    gaze_samples: List[Point],
    gaze_noise_sigma: float = 24.0,
) -> Tuple[str, float, float]:
    """
    Bağlamsal sözcük önseli P(w|c) ile gürültülü göz izleme (veya dokunma)
    örneklemlerini birleştirerek en olası AAC sembolünü ve sonsal entropiyi döndürür.
    """
    inv_two_var = 1.0 / (2.0 * (gaze_noise_sigma ** 2))
    log_posteriors: Dict[str, float] = {}

    for word, prior in vocab_priors.items():
        center = symbol_centers[word]
        log_p = math.log(max(prior, 1e-9))
        for sample in gaze_samples:
            sq_dist = (sample.x - center.x) ** 2 + (sample.y - center.y) ** 2
            log_p -= sq_dist * inv_two_var
        log_posteriors[word] = log_p

    max_log = max(log_posteriors.values())
    unnorm = {w: math.exp(lp - max_log) for w, lp in log_posteriors.items()}
    total = sum(unnorm.values())
    probs = {w: val / total for w, val in unnorm.items()}

    best_word = max(probs, key=probs.get)
    entropy = -sum(p * math.log2(p) for p in probs.values() if p > 1e-12)
    return best_word, probs[best_word], entropy
```

---

## 📚 6. Kanonik Bibliyografya ve Temel Eserler

1. **Meyer, A., Rose, D. H., & Gordon, D. (2014):** *“Universal Design for Learning: Theory and Practice”*, CAST Professional Publishing.
2. **Rose, D. H., & Meyer, A. (2002):** *“Teaching Every Student in the Digital Age: Universal Design for Learning”*, ASCD.
3. **Fitts, P. M. (1954):** *“The Information Capacity of the Human Motor System in Controlling the Amplitude of Movement”*, Journal of Experimental Psychology, 47(6), 381–391.
4. **MacKenzie, I. S. (1992):** *“Fitts' Law as a Research and Design Tool in Human-Computer Interaction”*, Human-Computer Interaction, 7(1), 91–139.
5. **Sweller, J., Ayres, P., & Kalyuga, S. (2011):** *“Cognitive Load Theory”*, Springer.
6. **Beukelman, D. R., & Light, J. C. (2020):** *“Augmentative & Alternative Communication: Supporting Children and Adults with Complex Communication Needs”* (5th ed.), Brookes Publishing.
7. **Wolpaw, J. R., Birbaumer, N., McFarland, D. J., Pfurtscheller, G., & Vaughan, T. M. (2002):** *“Brain-Computer Interfaces for Communication and Control”*, Clinical Neurophysiology, 113(6), 767–791.

---

## 🔬 7. Açık Araştırma Problemleri (2026+)

- **Yapay Zeka Ses ve İfade Özerkliği (Agency Preservation):** LLM destekli AAC tahminlerinin kullanıcının kendi sesini, mizahını ve iletişim niyetini bastırıp tekdüze "kurumsal dil" üretmesini engelleyen kişiselleştirilmiş hizalama yöntemleri.
- **Yorgunluğa Duyarlı Çok Modlu El Değiştirme (Dynamic Modality Handoff):** Göz yorgunluğu veya kas spazmı arttığında sistemin kesintisiz olarak göz izlemeden anahtar taramaya veya BCI'ya yumuşak geçiş (graceful degradation) yapması.
- **Kültürel ve Dilsel Çeşitlilikte Sembolontoloji:** Eklemeli diller (Türkçe gibi) için sembol tabanlı AAC gramatik morfoloji sentezinin düşük gecikmeyle çözülmesi.
- **Mahremiyet Korumalı Nöro-Telemetri:** EEG ve göz izleme biyometrisinden kullanıcının tıbbi/bilişsel tanılarının üçüncü taraflarca çıkarılmasını önleyen uç-cihaz (on-device) diferansiyel gizlilik mimarileri.
