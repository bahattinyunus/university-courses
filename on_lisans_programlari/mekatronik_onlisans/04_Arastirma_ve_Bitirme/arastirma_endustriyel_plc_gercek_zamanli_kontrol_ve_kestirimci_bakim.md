# ⚙️ Endüstriyel PLC Gerçek Zamanlı Kontrol, Deterministik Ağlar ve Kestirimci Bakım
### *Siber-Fiziksel Üretim Sistemleri, Ayrık PID Dinamiği ve RUL Kestirimi Monografı (2026+)*

> **Odak Alanı:** Ayrık Zamanlı PID, Tarama Çevrimi Jitter Analizi, EtherCAT/PROFINET IRT, FFT Titreşim Analizi, Weibull RUL
> *“Endüstriyel otomasyonda gerçek zamanlılık sadece hızlı olmak değil; her mikrosaniyede fiziksel dünyanın deterministik yasalarına sadık kalabilmektir.”*

---

## 📌 1. Giriş ve Kuramsal Temeller

Endüstri 4.0 ve ötesindeki akıllı üretim tesisleri, fiziksel aktüatörleri ve yüksek hızlı servo mekanizmaları yöneten **Programlanabilir Mantıksal Denetleyiciler (PLC)** ile uç bilişim (Edge AI) düğümlerinin sıkı entegrasyonuna dayanmaktadır. Klasik PLC sistemleri deterministik bir **Tarama Çevrimi (Scan Cycle)** —Girdi Okuma, Lojik İşleme, Çıktı Yazma— üzerinde çalışır; ancak milisaniye altı (sub-millisecond) hareket kontrolü gerektiren mekatronik sistemlerde kontrol döngüsündeki en küçük zamanlama sapması (**jitter**) bile faz marjını eriterek mekanik rezonansa ve kararlılık kaybına yol açabilir.

Paralel olarak, plansız duruş sürelerini ortadan kaldırmak için periyodik veya reaktif bakım stratejileri yerini **Kestirimci Bakıma (Predictive Maintenance - PdM)** bırakmıştır. Kestirimci bakım; yüksek frekanslı ivmeölçer ve akım sensörlerinden gelen sinyalleri Hızlı Fourier Dönüşümü (FFT) ve Dalgacık Analizi ile frekans uzayına taşır, erken yatak/dişli arızalarını yakalar ve ekipmanın **Kalan Faydalı Ömrünü (Remaining Useful Life - RUL)** Weibull tehlike oranı ile olasılıksal olarak kestirir.

---

## 📐 2. Matematiksel ve Biçimsel Modeller

### 2.1. Ayrık Zamanlı PID Denetleyici ve Sarma Önleyici (Anti-Windup)
$T_s$ örnekleme periyoduyla çalışan dijital bir PLC’de referans $r[k]$ ile ölçüm $y[k]$ arasındaki hata $e[k] = r[k] - y[k]$ için Tustin (trapezoidal) ayrıklaştırma ve geri hesaplamalı (back-calculation) anti-windup içeren kontrol yasası:

$$u[k] = K_p e[k] + I[k] + D[k]$$

$$I[k] = I[k-1] + K_i \frac{T_s}{2}\left(e[k] + e[k-1]\right) + \frac{T_s}{T_t}\left(u_{\text{sat}}[k-1] - u[k-1]\right)$$

$$D[k] = \frac{2\tau_d - T_s}{2\tau_d + T_s} D[k-1] - \frac{2 K_d}{2\tau_d + T_s}\left(y[k] - y[k-1]\right)$$

Burada türev terimi referans sıçramalarından (derivative kick) kaçınmak için doğrudan çıkış $y[k]$ üzerine uygulanır, $\tau_d$ alçak geçiren filtre zaman sabitidir ve $T_t$ doygunluk geri izleme sabitidir.

### 2.2. Tarama Çevrimi Jitter’ının Faz Marjı Üzerindeki Etkisi
Bir kontrol döngüsünün nominal periyodu $T_s$ iken işletim sistemi veya saha veriyolu kaynaklı gecikme ve rastgele seğirme $\Delta J$ ortaya çıktığında, kesim frekansı $\omega_c$'de sistemin kaybettiği faz marjı $\Delta \phi_{\text{loss}}$ şu biçimde tanımlanır:

$$\Delta \phi_{\text{loss}} = \omega_c \cdot \left(\frac{T_s}{2} + \tau_{\text{bus}} + J_{\max}\right) \text{ [rad]}$$

Kararlı kapalı döngü için $\phi_{\text{margin}} - \Delta \phi_{\text{loss}} > 30^\circ$ koşulu sağlanmalıdır; bu da EtherCAT veya TSN (Time-Sensitive Networking) gibi donanımsal saat senkronizasyonlu ağları zorunlu kılar.

### 2.3. FFT Spektral Arıza Tespiti ve Weibull RUL Güvenilirlik Modeli
Rulman bilyesi dış bilezik (BPFO) ve iç bilezik (BPFI) karakteristik darbe frekansları dönme frekansı $f_r$, bilya sayısı $n_b$, bilya çapı $d$, hatve çapı $D$ ve temas açısı $\theta$ cinsinden hesaplanır:

$$f_{\text{BPFO}} = \frac{n_b}{2} f_r \left(1 - \frac{d}{D}\cos\theta\right), \quad S_x[m] = \left| \sum_{n=0}^{N-1} x[n] w[n] e^{-j \frac{2\pi m n}{N}} \right|^2$$

Titreşim spektrumundaki hasar indisi eşiği aştığında ekipmanın $\beta > 1$ (aşınma fazı) şekil parametresi ve $\eta$ ölçek parametreli Weibull dağılımı altında $t_0$ yaşına ulaşmış bir makinenin koşullu Kalan Faydalı Ömrü (MRL / RUL):

$$\text{RUL}(t_0) = \mathbb{E}[T - t_0 \mid T > t_0] = \int_{t_0}^{\infty} \exp\left( -\left(\frac{t}{\eta}\right)^\beta + \left(\frac{t_0}{\eta}\right)^\beta \right) dt$$

---

## 🏗️ 3. Sistem Mimarisi

IEC 61131-3 gerçek zamanlı PLC çekirdeği, IEEE 802.1Qbv TSN / EtherCAT deterministik saha veriyolu ve paralel Edge PdM boru hattının katmanlı mimarisi:

```mermaid
flowchart LR
    Plant["Fiziksel Mekatronik Tesis<br/>(Servo Motorlar, Rulmanlar, Enkoderler)"]
    IO["Deterministik Saha Ağı<br/>(EtherCAT / PROFINET IRT / TSN - Jitter < 1 µs)"]
    PLC["Gerçek Zamanlı PLC Çekirdeği (RT-OS)<br/>(IEC 61131-3 Döngüsü: Ayrık PID + Güvenlik Interlock)"]
    DAQ["Yüksek Frekanslı Kenar DAQ<br/>(20 kHz Titreşim & Motor Akımı Örnekleme)"]
    EdgeAI["Kestirimci Bakım Motoru (Edge)<br/>(Hann Pencereli FFT + Zarf Analizi + Weibull RUL)"]
    SCADA["OPC-UA PubSub / Dijital İkiz<br/>(Bakım İş Emri & Karar Destek)"]

    Plant <-->|Sensör / Aktüatör Sinyalleri| IO
    IO <-->|Sabit Tarama Çevrimi T_s| PLC
    Plant -->|Ham İvmeölçer Sinyali| DAQ
    DAQ -->|Tamponlanmış Bloklar| EdgeAI
    PLC -->|Makine Durumu & RPM| EdgeAI
    EdgeAI -->|Arıza İndisi & RUL| SCADA
    PLC <-->|OPC-UA Güvenli Telemetri| SCADA
```

---

## 📊 4. Karşılaştırmalı Analiz Matrisi

| Endüstriyel Haberleşme / Bakım Teknolojisi | Çevrim Süresi & Jitter | Senkronizasyon Mekanizması | Bant Genişliği / Ölçeklenebilirlik | Tipik Kullanım Senaryosu |
| :--- | :---: | :--- | :---: | :--- |
| **Modbus TCP (Standart Ethernet)** | $10\text{--}100\text{ ms}$ / Yüksek | Yok (CSMA/CD veya Best-Effort) | Orta | Hızlı olmayan SCADA izleme ve yardımcı I/O |
| **PROFINET IRT (Isochronous Real-Time)** | $250\text{ µs}\text{--}1\text{ ms}$ / $< 1\text{ µs}$ | Zaman dilimi rezervasyonu | $100\text{ Mbps} / 1\text{ Gbps}$ | Çok eksenli CNC ve paketleme hatları |
| **EtherCAT (On-the-Fly Processing)** | $100\text{ µs}$ / $< 1\text{ µs}$ | Dağıtık Saatler (Distributed Clocks) | Yüksek verim ($>90\%$ çerçeve doluluğu) | Yüksek hızlı robotik ve servo senkronizasyon |
| **IEEE 802.1 TSN + OPC-UA FX** | $< 500\text{ µs}$ / Sub-µs | IEEE 802.1AS (gPTP) | $1\text{--}10\text{ Gbps}$ (IT/OT Yakınsama) | Bulut/Edge bağlantılı modüler akıllı fabrikalar |
| **Zaman Uzayı RMS vs. Zarf FFT (PdM)** | Çevrim dışı / Uç ($10\text{--}50\text{ ms}$) | Örnekleme saati ($\ge 10\text{ kHz}$) | Olay/Özellik tabanlı düşük trafik | Erken evre rulman mikro-çatlak tespiti |

---

## 💻 5. Referans Python Uygulaması

Aşağıdaki Python modülü, hem **anti-windup özellikli ayrık zamanlı PID kontrol döngüsünü** hem de **Weibull sağkalım integrasyonu ile koşullu RUL kestirimini** harici sayısal paket gerektirmeden uygular:

```python
"""
Ayrık Zamanlı Anti-Windup PID Denetleyici ve Weibull RUL Kestirim Çekirdeği
"""
from dataclasses import dataclass
from math import exp


@dataclass
class PIDConfig:
    kp: float
    ki: float
    kd: float
    ts: float
    tau_d: float = 0.05
    u_min: float = -100.0
    u_max: float = 100.0


class DiscretePIDController:
    """Türev-ölçüm ve geri-hesaplamalı anti-windup içeren PLC PID bloğu."""

    def __init__(self, cfg: PIDConfig) -> None:
        self.cfg = cfg
        self.integral = 0.0
        self.derivative = 0.0
        self.prev_error = 0.0
        self.prev_y = 0.0
        self.anti_windup_track = 0.0

    def step(self, setpoint: float, measurement: float) -> float:
        c = self.cfg
        error = setpoint - measurement
        t_t = max(c.ts, (c.kp / c.ki) ** 0.5 if c.ki > 0 else c.ts * 10.0)

        self.integral += 0.5 * c.ki * c.ts * (error + self.prev_error) + (c.ts / t_t) * self.anti_windup_track
        denom = 2.0 * c.tau_d + c.ts
        self.derivative = ((2.0 * c.tau_d - c.ts) / denom) * self.derivative - (
            (2.0 * c.kd) / denom
        ) * (measurement - self.prev_y)

        u_raw = c.kp * error + self.integral + self.derivative
        u_sat = max(c.u_min, min(c.u_max, u_raw))

        self.anti_windup_track = u_sat - u_raw
        self.prev_error = error
        self.prev_y = measurement
        return u_sat


def estimate_weibull_rul(current_age_hours: float, beta: float, eta: float, horizon: float = 5000.0) -> float:
    """Simpson/Trapezoidal sayısal integrasyon ile koşullu Kalan Faydalı Ömür (RUL) hesabı."""
    if beta <= 0.0 or eta <= 0.0:
        raise ValueError("Weibull parametreleri pozitif olmalıdır.")
    steps = 1000
    dt = (horizon - current_age_hours) / steps if horizon > current_age_hours else 0.0
    if dt <= 0.0:
        return 0.0
    base_hazard = (current_age_hours / eta) ** beta
    area = 0.0
    for i in range(steps):
        t0 = current_age_hours + i * dt
        t1 = t0 + dt
        s0 = exp(-((t0 / eta) ** beta) + base_hazard)
        s1 = exp(-((t1 / eta) ** beta) + base_hazard)
        area += 0.5 * (s0 + s1) * dt
    return round(area, 2)
```

---

## 📚 6. Kanonik Bibliyografya ve Temel Eserler

1. **Åström, K. J., & Hägglund, T. (2006):** *“Advanced PID Control”*, ISA – The Instrumentation, Systems, and Automation Society (Anti-Windup ve Ayrıklaştırma).
2. **IEC 61131-3 (2013):** *“Programmable Controllers – Part 3: Programming Languages”*, International Electrotechnical Commission.
3. **Randall, R. B., & Antoni, J. (2011):** *“Rolling Element Bearing Diagnostics – A Tutorial”*, Mechanical Systems and Signal Processing, 25(2), 485–520.
4. **Si, X. S., Wang, W., Hu, C. H., & Zhou, D. H. (2011):** *“Remaining Useful Life Estimation – A Review on the Statistical Data Driven Approaches”*, European Journal of Operational Research, 213(1), 1–14.
5. **Prytz, G. (2008):** *“A Performance Analysis of EtherCAT and PROFINET IRT”*, IEEE International Conference on Emerging Technologies and Factory Automation (ETFA).
6. **Lee, E. A. (2008):** *“Cyber Physical Systems: Design Challenges”*, IEEE International Symposium on Object/Component/Service-Oriented Real-Time Distributed Computing.

---

## 🔬 7. Açık Araştırma Problemleri (2026+)

- **Fizik Bilgili Sinir Ağları (PINN) ile Sıfır-Örneklem RUL Kestirimi:** Yalnızca tarihsel arıza verilerine (run-to-failure) değil, rulman temas mekaniği ve ısı transferi kısmi diferansiyel denklemlerine (PDE) uyan PINN modelleriyle hiç arıza görülmemiş yeni makinelerde kalibrasyon yapılabilmesi.
- **Sanal PLC (vPLC) ve Deterministik Kubernetes Orkestrasyonu:** Donanım PLC’lerin RT-Linux ve PREEMPT_RT çekirdekli sanallaştırılmış konteynerlere taşınmasında bellek önbellek kirliliği (CAT/MBA) ve PCIe kesme gecikmelerinin deterministik olarak sınırlandırılması.
- **IT/OT Yakınsamasında Sıfır Güven (Zero-Trust) Güvenliği:** TSN ve OPC-UA FX üzerinden gerçek zamanlı kontrol döngülerine kriptografik kimlik doğrulama eklerken 100 mikrosaniye altı gecikme bütçesinin ihlal edilmemesi.
