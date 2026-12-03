# 🎭 Üretken Sahne Sanatları, Gerçek Zamanlı Mekansal Etkileşim ve Dijital Tiyatro Mimarisi
### *İleri Performans Teknolojileri & İnteraktif Sahne Mühendisliği Monografı (2026+)*

> **Odak Alanı:** Üretken Sahne Sanatları, Kinematik Durum Uzayı, Mekansal Ses (Ambisonics), Düşük Gecikmeli OSC/DMX Kontrolü
> *“Dijital tiyatroda sahne artık statik bir dekor değil; oyuncunun bedeniyle nefes alan, duyumsayan ve yanıt veren sibernetik bir organizmadır.”*

---

## 📌 1. Giriş ve Kuramsal Temeller

**Üretken Sahne Sanatları ve Dijital Tiyatro (Generative Performing Arts & Digital Theatre)**; canlı performansın geçiciliği ile gerçek zamanlı hesaplama sistemlerinin (bilgisayarlı görü, derin üretken modeller, mekansal ses sentezi ve kinetik sahne otomasyonu) bedensel etkileşim içinde birleştiği hibrit bir sanat-mühendislik disiplinidir. Klasik önceden kurgulanmış (pre-rendered) sahne projeksiyonlarının aksine çağdaş interaktif sahne mimarisi, oyuncunun kinematik hareketlerini, biyometrik sinyallerini ve ses tınısını milisaniye ölçeğinde yakalayarak ışık, görüntü ve akustik uzayı dinamik biçimde yeniden üretir.

Canlı tiyatroda algısal eşzamanlılığın korunabilmesi için **algılayıcıdan eyleyiciye (sensor-to-actuator) uçtan uca gecikme bütçesinin $\le 16.7\text{ ms}$** (60 FPS video veya 120 Hz ses/kontrol çerçevesi altında) tutulması kritik bir zorunluluktur. Bu monograf, oyuncunun 3B iskelet izlemesinden **Kalman filtresi tabanlı durum kestirimine**, **Ambisonics mekansal ses alanına** ve deterministik ağ protokolleri (**OSC / sACN / Art-Net DMX**) üzerinden çalışan düşük gecikmeli sahne orkestrasyonuna kadar tüm kuramsal ve pratik katmanları incelemektedir.

---

## 📐 2. Matematiksel ve Biçimsel Modeller

### 2.1. Sahne Kinematik Durum Uzayı ve Ayrık Zamanlı Kalman Filtresi
Oyuncunun derinlik kameraları (LiDAR/RGB-D) veya optik hareket yakalama (MoCap) sistemlerinden alınan gürültülü 3B eklem konumu $\mathbf{z}_k \in \mathbb{R}^3$, konum ve hızı içeren gizli durum vektörü $\mathbf{x}_k = [p_x, p_y, p_z, v_x, v_y, v_z]^\top \in \mathbb{R}^6$ ile sabit hızlı/ivmeli kinematik modelde filtrelenir:

$$\mathbf{x}_{k|k-1} = \mathbf{F} \mathbf{x}_{k-1|k-1}, \quad \mathbf{P}_{k|k-1} = \mathbf{F}\mathbf{P}_{k-1|k-1}\mathbf{F}^\top + \mathbf{Q}$$

$$\mathbf{K}_k = \mathbf{P}_{k|k-1}\mathbf{H}^\top \left(\mathbf{H}\mathbf{P}_{k|k-1}\mathbf{H}^\top + \mathbf{R}\right)^{-1}, \quad \mathbf{x}_{k|k} = \mathbf{x}_{k|k-1} + \mathbf{K}_k \left(\mathbf{z}_k - \mathbf{H}\mathbf{x}_{k|k-1}\right)$$

Burada $\mathbf{F}$ örnekleme periyodu $\Delta t$'ye bağlı durum geçiş matrisi, $\mathbf{Q}$ süreç gürültüsü kovaryansı ve $\mathbf{R}$ sensör ölçüm gürültüsüdür. Öngörü adımı ($\mathbf{x}_{k+1|k}$), ağ ve projektör gecikmesini telafi eden **ileri-beslemeli (feed-forward)** sahne takibine olanak tanır.

### 2.2. Küresel Harmonik Mekansal Ses Alanı (High-Order Ambisonics - HOA)
Sahne içinde $(\theta_s, \phi_s)$ azimut ve yükseliş açılarında bulunan bir sanal ses kaynağı $s(t)$'nin $L$. dereceden Ambisonics kodlaması, $(L+1)^2$ adet küresel harmonik kanalında $Y_l^m(\theta_s, \phi_s)$ katsayılarıyla temsil edilir ve $N_{\text{spk}}$ adet sahne hoparlörüne kod çözücü matris $\mathbf{D}$ ile dağıtılır:

$$\mathbf{b}(t) = s(t) \, \mathbf{y}(\theta_s, \phi_s), \quad \mathbf{g}_{\text{spk}}(t) = \mathbf{D} \, \mathbf{b}(t), \quad \mathbf{D} = \mathbf{Y}_{\text{spk}}^\top \left(\mathbf{Y}_{\text{spk}} \mathbf{Y}_{\text{spk}}^\top + \lambda \mathbf{I}\right)^{-1}$$

### 2.3. Uçtan Uca Gecikme Bütçesi ve Senkronizasyon Kısıtı
Üretken görsel-işitsel sahne döngüsünün toplam gecikmesi $L_{\text{total}}$, algısal eşik $L_{\max}$'ı aşmamalıdır:

$$L_{\text{total}} = L_{\text{capture}} + L_{\text{inference}} + L_{\text{OSC/sACN}} + L_{\text{render/DMX}} + J_{\text{net}} \le L_{\max} \approx 16.67\text{ ms}$$

Burada $J_{\text{net}}$ ağ seğirmesini (jitter) ifade eder ve deterministik UDP zaman damgası tamponlaması ile sınırlandırılır.

---

## 🏗️ 3. Sistem Mimarisi ve İşlem Hattı

Canlı oyuncu hareketinden gerçek zamanlı üretken görsel projeksiyon, Ambisonics ses ve DMX ışık/kinetik kontrolüne uzanan kapalı döngü sahne mimarisi:

```mermaid
flowchart LR
    A["Sahne Sensör Dizisi<br/>(Optik MoCap / LiDAR / IMU / Mikrofon)"] --> B["Durum Kestirim ve Öngörü Motoru<br/>(6-DOF Kalman Filtresi + Hareket Özniteliği)"]
    B --> C["Etkileşimli Dramaturji Yönlendiricisi<br/>(Düşük Gecikmeli OSC / PTPv2 Senkronu)"]
    C --> D["Üretken Görsel İşlem Hattı<br/>(Gerçek Zamanlı Diffusion / TouchDesigner / GLSL)"]
    C --> E["Mekansal Ses Motoru<br/>(3. Derece Ambisonics + WFS Hoparlör Matrisi)"]
    C --> F["Kinetik ve Işık Denetimi<br/>(sACN / Art-Net DMX512 Çerçeve Üretimi)"]
    D --> G["Fiziksel Sahne ve İzleyici Algısı<br/>(Kapalı Döngü Geribildirim <= 16.7 ms)"]
    E --> G
    F --> G
```

---

## 📊 4. Karşılaştırmalı Analiz Matrisi

Dijital tiyatro ve interaktif performans sistemlerinde kullanılan başlıca kontrol, mekansallaştırma ve sentez bileşenlerinin karşılaştırması:

| Bileşen / Protokol | Matematiksel / İletişim Temeli | Tipik Gecikme / Karmaşıklık | Sahne Sanatlarındaki Rol ve Ödünleşimler |
| :--- | :--- | :---: | :--- |
| **OSC (Open Sound Control)** | UDP paketli tip-etiketli mesajlaşma | $< 1\text{ ms}$ (LAN), $\mathcal{O}(|\text{msg}|)$ | Esnek adres uzayı (`/stage/actor1/pos`); paket kaybına karşı durum güncellemesi idempotent olmalıdır. |
| **sACN / Art-Net (DMX512)** | 512 kanallı evren başına 44 Hz tarama | $\sim 22.7\text{ ms}$ (tam çerçeve) | Işık ve motor kontrolünde endüstri standardı; çok evrenli senkron için sACN multicast tercih edilir. |
| **Kalman Kinematik Öngörü** | $\hat{\mathbf{x}}_{k+1\|k} = \mathbf{F}\hat{\mathbf{x}}_{k\|k}$ | $\mathcal{O}(d^3)$ ($d=6$ için $\mu\text{s}$) | Işık takip (follow-spot) ve projeksiyon kaymasını sıfırlar; ani sıçramalarda adaptif $Q$ gerekir. |
| **High-Order Ambisonics** | $\mathbf{g} = \mathbf{D} \, \mathbf{y}(\theta, \phi) s(t)$ | $\mathcal{O}(N_{\text{spk}} (L+1)^2)$ | Hoparlör diziliminden bağımsız ses sahnesi kurar; tatlı nokta (sweet-spot) dışında odak zayıflar. |
| **Gerçek Zamanlı Akış-Difüzyon** | StreamDiffusion / TensorRT FP8 | $8\text{–}25\text{ ms}$ / kare | Dinamik sahne estetiği üretir; VRAM bant genişliği ve zamansal titreme (temporal flicker) riski taşır. |

---

## 💻 5. Referans Python Uygulaması

Aşağıdaki Python modülü, sahne üzerindeki oyuncunun 3B pozisyon ölçümlerini **6-Boyutlu Sabit Hızlı Kalman Filtresi** ile pürüzsüzleştirip ileri-beslemeli projeksiyon öngörüsü yapan ve hedef koordinatları deterministik **OSC-benzeri / DMX512** (pan-tilt 16-bit çözünürlük) kontrol çerçevelerine dönüştüren çekirdek sahne kontrol motorudur:

```python
"""
Dijital Tiyatro İçin Gerçek Zamanlı Kinematik Kalman Öngörü ve DMX512 Sahne Kontrol Motoru
"""
from dataclasses import dataclass
import math
from typing import List, Tuple


@dataclass
class StageFrameCommand:
    predicted_xyz: Tuple[float, float, float]
    dmx_pan_coarse: int
    dmx_pan_fine: int
    dmx_tilt_coarse: int
    dmx_tilt_fine: int
    latency_budget_ok: bool


class StageKinematicController:
    def __init__(self, dt: float = 1.0 / 60.0, process_noise: float = 0.05, meas_noise: float = 0.02) -> None:
        self.dt = dt
        self.q_var = process_noise
        self.r_var = meas_noise
        # Her eksen (x, y, z) için bağımsız 2x2 durum [pos, vel] ve kovaryans P
        self.state: List[List[float]] = [[0.0, 0.0] for _ in range(3)]
        self.cov: List[List[List[float]]] = [[[1.0, 0.0], [0.0, 1.0]] for _ in range(3)]

    def _kalman_axis_step(self, axis: int, z_meas: float, lookahead_steps: float) -> float:
        pos, vel = self.state[axis]
        p00, p01 = self.cov[axis][0]
        p10, p11 = self.cov[axis][1]
        dt = self.dt

        # 1. Öngörü (Predict): x = F * x, P = F * P * F^T + Q
        pred_pos = pos + dt * vel
        pred_vel = vel
        np00 = p00 + dt * (p10 + p01) + (dt * dt) * p11 + self.q_var * (dt ** 3) / 3.0
        np01 = p01 + dt * p11 + self.q_var * (dt ** 2) / 2.0
        np10 = p10 + dt * p11 + self.q_var * (dt ** 2) / 2.0
        np11 = p11 + self.q_var * dt

        # 2. Güncelleme (Update): H = [1, 0]
        innovation = z_meas - pred_pos
        s_cov = np00 + self.r_var
        k0 = np00 / s_cov
        k1 = np10 / s_cov

        upd_pos = pred_pos + k0 * innovation
        upd_vel = pred_vel + k1 * innovation
        self.state[axis] = [upd_pos, upd_vel]
        self.cov[axis] = [
            [(1.0 - k0) * np00, (1.0 - k0) * np01],
            [np10 - k1 * np00, np11 - k1 * np01],
        ]
        # Gecikme telafisi için ileri-beslemeli konum tahmini
        return upd_pos + (lookahead_steps * dt) * upd_vel

    @staticmethod
    def _angle_to_dmx16(angle_deg: float, max_span_deg: float) -> Tuple[int, int]:
        clamped = max(-max_span_deg / 2.0, min(max_span_deg / 2.0, angle_deg))
        normalized = (clamped + max_span_deg / 2.0) / max_span_deg
        val_16bit = int(round(normalized * 65535))
        return (val_16bit >> 8) & 0xFF, val_16bit & 0xFF

    def step(
        self,
        actor_xyz: Tuple[float, float, float],
        rig_height: float = 6.0,
        frame_compute_ms: float = 4.2,
    ) -> StageFrameCommand:
        lookahead = frame_compute_ms / (self.dt * 1000.0)
        px = self._kalman_axis_step(0, actor_xyz[0], lookahead)
        py = self._kalman_axis_step(1, actor_xyz[1], lookahead)
        pz = self._kalman_axis_step(2, actor_xyz[2], lookahead)

        # Tepe ışık/projektör kafası (0, 0, rig_height) için Pan ve Tilt açıları
        pan_deg = math.degrees(math.atan2(py, px))
        horiz_dist = math.hypot(px, py)
        tilt_deg = math.degrees(math.atan2(horiz_dist, max(rig_height - pz, 0.2)))

        p_c, p_f = self._angle_to_dmx16(pan_deg, max_span_deg=540.0)
        t_c, t_f = self._angle_to_dmx16(tilt_deg, max_span_deg=270.0)

        return StageFrameCommand(
            predicted_xyz=(px, py, pz),
            dmx_pan_coarse=p_c,
            dmx_pan_fine=p_f,
            dmx_tilt_coarse=t_c,
            dmx_tilt_fine=t_f,
            latency_budget_ok=(frame_compute_ms <= 16.67),
        )
```

---

## 📚 6. Kanonik Bibliyografya ve Temel Eserler

1. **Dixon, S. (2007):** *“Digital Performance: A History of New Media in Theater, Dance, Performance Art, and Installation”*, MIT Press.
2. **Zotter, F., & Frank, M. (2019):** *“Ambisonics: A Practical 3D Audio Theory for Recording, Studio Production, Sound Reinforcement, and Virtual Reality”*, Springer.
3. **Kalman, R. E. (1960):** *“A New Approach to Linear Filtering and Prediction Problems”*, Journal of Basic Engineering, 82(1), 35–45.
4. **Wright, M., & Freed, A. (1997):** *“Open Sound Control: A New Protocol for Communicating with Sound Synthesizers”*, ICMC Proceedings.
5. **Kodaira, A., et al. (2023):** *“StreamDiffusion: A Pipeline-level Solution for Real-time Interactive Generation”*, arXiv:2312.12491.
6. **Salter, C. (2010):** *“Entangled: Technology and the Transformation of Performance”*, MIT Press.

---

## 🔬 7. Açık Araştırma Problemleri (2026+)

- **Çok Oyunculu Çarpışma ve Oklüzyon Altında Kimlik Sürekliliği:** Kalabalık sahne koreografilerinde optik izleyicilerin birbirini örtmesi durumunda çoklu-kamera ve giyilebilir IMU füzyonuyla kimlik değişiminin (ID-switch) sıfırlanması.
- **Doğaçlama Dramaturjide Üretken Model Halüsinasyonu ve Estetik Denetim:** Büyük çok modlu modellerin canlı sahnede ışık/projeksiyon üretirken oyunun dramaturjik bütünlüğünden sapmasını önleyen deterministik estetik korkuluklar (guardrails).
- **PTPv2 (IEEE 1588) Üzerinden Sıfır-Seğirmeli Dağıtık Sahne Orkestrasyonu:** Farklı mekanlardaki (telematik tiyatro) oyuncuların ses, görüntü ve kinetik eylemlerinin milimetrealtı faz uyumuyla tek bir sanal sahnede birleştirilmesi.
