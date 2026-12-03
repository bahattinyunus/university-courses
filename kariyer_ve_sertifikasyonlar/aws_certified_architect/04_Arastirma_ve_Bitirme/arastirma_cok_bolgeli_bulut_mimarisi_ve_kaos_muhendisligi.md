# ☁️ Çok Bölgeli Bulut Mimarisi, Dağıtık Konsensüs ve Kaos Mühendisliği
### *Yüksek Erişilebilirlik, Aktif-Aktif Veri Topolojileri ve Dayanıklılık Mühendisliği Monografı (2026+)*

> **Odak Alanı:** Aktif-Aktif Çok Bölgeli Mimari, RPO/RTO Markov Modelleri, Quorum Tutarlılığı, Hücresel İzolasyon (Cell-Based), Kaos Mühendisliği
> *“Dağıtık sistemlerde arıza, önlenmesi gereken bir anomali değil; sistemin her an içinde yaşadığı sürekli ve kaçınılmaz bir çalışma durumudur.”*

---

## 📌 1. Giriş ve Kuramsal Temeller

Kurumsal ölçekli bulut sistemleri, tek bir veri merkezinin veya tek bir coğrafi bölgenin (Region) sağladığı yüksek erişilebilirlik sınırlarını aşarak, kıtasal ölçekteki altyapı kesintilerine, BGP yönlendirme sızıntılarına ve kontrol düzlemi (Control Plane) çöküşlerine karşı bağışıklık kazanmak zorundadır. **Çok Bölgeli Bulut Mimarisi (Multi-Region Cloud Architecture)**, iş yüklerini birden fazla bağımsız hata alanına (Fault Domain) yayarak kurtarma süresi hedefini (RTO) ve kurtarma noktası hedefini (RPO) sıfıra yakınsamayı amaçlar.

Ancak coğrafi dağıtım, hız sınırını ışık hızının fiber optikteki yayılım gecikmesiyle ($\approx 200\text{ km/ms}$) belirlediği temel bir fiziksel ödünleşim doğurur. CAP ve PACELC teoremleri uyarınca, ağ bölünmesi (partition) olmadığında dahi gecikme ($L$) ile güçlü tutarlılık ($C$) arasında seçim yapılmalıdır. Bu gerilimi yönetmek için modern AWS ve bulut-yerel (cloud-native) mimariler; **Hücresel İzolasyon (Cell-Based Architecture)**, statik kararlılık (static stability), deterministik durum makineleri ve kontrollü arıza enjeksiyonuna dayanan **Kaos Mühendisliği (Chaos Engineering)** disiplinlerini birleştirir.

---

## 📐 2. Matematiksel ve Biçimsel Modeller

### 2.1. Seri-Paralel Markov Erişilebilirlik ve RPO/RTO Modeli
Bir bölgedeki $m$ adet erişilebilirlik alanının (Availability Zone - AZ) her birinin anlık arıza oranı $\lambda$ ve onarım oranı $\mu$ olmak üzere sürekli zamanlı Markov zinciri (CTMC) ile tanımlandığını varsayalım. Tek bir bölgenin kararlı durum erişilebilirliği $A_{\text{reg}} = 1 - \left(\frac{\lambda}{\lambda + \mu}\right)^m$ iken, $K$ bağımsız bölge üzerinden aktif-aktif çalışan bir sistemin bileşik erişilebilirliği:

$$A_{\text{global}} = 1 - \prod_{r=1}^{K} \left(1 - A_{\text{reg}, r}\right) \cdot \left(1 - A_{\text{DNS/Edge}}\right) \approx 1 - \left(1 - A_{\text{reg}}\right)^K - U_{\text{CP}}$$

Burada $U_{\text{CP}}$ paylaşılan küresel kontrol düzlemi (Global Control Plane) ortak nedenli arıza (common-cause failure) olasılığıdır. Sıfıra yakın RPO için asenkron replikasyon gecikmesi $\Delta_{\text{rep}}$ altında veri kaybı beklentisi $\mathbb{E}[\text{RPO}] = \int_0^\infty t \cdot f_{\text{lag}}(t)\,dt$ ile ölçülür.

### 2.2. Quorum Kesişim Koşulu ve Kuyruk Gecikmesi (Tail Latency)
$N$ replikalı bir dağıtık depolama kümesinde güçlü okuma/yazma tutarlılığı için okuma quorum'u $R$ ve yazma quorum'u $W$ şu güvercin yuvası (pigeonhole) eşitsizliğini sağlamalıdır:

$$W + R > N, \quad W > \frac{N}{2}$$

Her replikanın tekil yanıt süresi $X_i \sim \text{Exp}(\text{veya Pareto})$ bağımsız rastgele değişkenler ise, yazma quorum gecikmesi $T_W$ $N$ örneklemin $W$-inci sıra istatistiğidir ($X_{(W:N)}$). Üstel dağılımlı $X_i$ varsayımı altında beklenen quorum gecikmesi harmonik seri cinsinden:

$$\mathbb{E}[T_W] = \mathbb{E}\left[X_{(W:N)}\right] = \frac{1}{\gamma} \sum_{j=N-W+1}^{N} \frac{1}{j}$$

Bölgeler arası $p99$ kuyruk gecikmesi (tail latency), yavaş bölgenin etkisini maskelemek adına $W < N$ esnek quorum seçimi veya CRDT (Conflict-Free Replicated Data Types) tabanlı nihai tutarlılıkla düşürülür.

### 2.3. Hücresel Etki Alanı (Blast Radius) İndirgemesi
$N_{\text{tenant}}$ kiracılı bir sistemin $C$ adet paylaşımsız hücreye (cell) bölünmesi ve Shuffle Sharding ile her kiracının $k$ sanal birime atanması durumunda, tekil bir hücre arızası veya "zehirli istek" (poison pill) saldırısının tüm sisteme etki alanı (blast radius) üstel olarak küçülür:

$$\text{BlastRadius}_{\text{cell}} = \frac{1}{C}, \quad P(\text{Çakışma}_{\text{Shuffle}}) = \frac{\binom{k}{v}}{\binom{C}{v}} \ll \frac{1}{C}$$

---

## 🏗️ 3. Sistem Mimarisi

Aşağıdaki mimari, Küresel Yönlendirme (Anycast/Route53), Bölgesel Hücresel İzolasyon (Cell-Based Bulkheads), Çift Yönlü Replikasyon ve Kaos Denetleyicisi bileşenlerini göstermektedir:

```mermaid
flowchart TB
    Client["Küresel İstemci Trafiği"]
    Edge["Anycast Edge & Sağlık Kontrollü DNS<br/>(ARC Routing Control / Health Checks)"]

    subgraph RegA["Bölge A (us-east-1) - Aktif"]
        direction TB
        CellA1["Hücre A1 (ALB + EKS/ECS + Statik Önbellek)"]
        CellA2["Hücre A2 (İzole Kiracı Grubu)"]
        DBA[("DynamoDB Global Table / Aurora Writer")]
    end

    subgraph RegB["Bölge B (eu-central-1) - Aktif"]
        direction TB
        CellB1["Hücre B1 (ALB + EKS/ECS + Statik Önbellek)"]
        CellB2["Hücre B2 (İzole Kiracı Grubu)"]
        DBB[("DynamoDB Global Table / Aurora Replikası")]
    end

    Chaos["Kaos Mühendisliği Denetleyicisi<br/>(FIS / Steady-State Hypothesis Engine)"]

    Client --> Edge
    Edge -->|Düşük Gecikme / Sağlıklı| CellA1 & CellA2
    Edge -->|Bölgesel Kesintide Otomatik Tahliye| CellB1 & CellB2
    CellA1 & CellA2 --> DBA
    CellB1 & CellB2 --> DBB
    DBA <-->|Asenkron CRDT / LWW Replikasyonu| DBB
    Chaos -.->|Paket Kaybı / AZ Kesintisi / Gri Hata Enjeksiyonu| RegA & RegB
```

---

## 📊 4. Karşılaştırmalı Analiz Matrisi

| Topoloji Stratejisi | RTO (Kurtarma Süresi) | RPO (Veri Kaybı) | Bölgeler Arası Gecikme Etkisi | Maliyet ve Operasyonel Karmaşıklık |
| :--- | :---: | :---: | :---: | :--- |
| **Backup & Restore** | Saatler | Saatler | Yok | En Düşük ($\approx 1\times$ + Depolama) |
| **Pilot Light** | $10\text{--}30\text{ dk}$ | Saniyeler - Dakikalar | Asenkron replikasyon | Düşük-Orta (Çekirdek veri sürekli açık) |
| **Warm Standby** | $1\text{--}5\text{ dk}$ | Saniyeler | Asenkron replikasyon | Orta-Yüksek (Küçültülmüş aktif kopya) |
| **Multi-Site Active-Active (CRDT)** | $< 1\text{ sn}$ (Anlık) | $\approx 0$ (Çakışma Çözümlü) | Yerel okuma/yazma ($< 20\text{ ms}$) | Çok Yüksek (Çakışma çözümü ve tutarlılık) |
| **Active-Active Güçlü Quorum (Paxos/Spanner)** | $< 5\text{ sn}$ | $0$ (Sıfır Veri Kaybı) | Yüksek ($1\text{--}2\times$ RTT kıtalararası) | En Yüksek (TrueTime / Atomik Saat Senkronu) |

---

## 💻 5. Referans Python Uygulaması

Aşağıdaki Python modülü, çok bölgeli aktif-aktif sistemlerde **kararlı durum hipotezi (steady-state hypothesis)** doğrulaması yapan, bölge bazlı quorum gecikmesini simüle eden ve otomatik trafik tahliyesi (failover) kararını hesaplayan bir kaos mühendisliği değerlendirme motorunu içerir:

```python
"""
Çok Bölgeli Quorum Gecikmesi ve Kaos Dayanıklılık Simülatörü
"""
import random
from dataclasses import dataclass
from statistics import quantiles
from typing import Dict, List


@dataclass
class RegionHealth:
    name: str
    base_rtt_ms: float
    packet_loss_prob: float
    is_grey_failure: bool = False

    def sample_latency(self, rng: random.Random) -> float:
        if rng.random() < self.packet_loss_prob:
            return float("inf")
        jitter = rng.expovariate(1.0 / (self.base_rtt_ms * 0.25))
        penalty = 350.0 if self.is_grey_failure else 0.0
        return self.base_rtt_ms + jitter + penalty


class ChaosExperimentRunner:
    """Kaos enjeksiyonu altında N-replika W-quorum p99 SLO doğrulayıcısı."""

    def __init__(self, regions: List[RegionHealth], write_quorum: int, slo_p99_ms: float) -> None:
        if write_quorum > len(regions) or write_quorum <= len(regions) // 2:
            raise ValueError("Geçersiz quorum: N/2 < W <= N koşulu sağlanmalıdır.")
        self.regions = regions
        self.w = write_quorum
        self.slo_p99_ms = slo_p99_ms

    def run_steady_state_probe(self, num_requests: int = 2000, seed: int = 42) -> Dict[str, float]:
        rng = random.Random(seed)
        latencies: List[float] = []
        failed_quorums = 0

        for _ in range(num_requests):
            samples = sorted(reg.sample_latency(rng) for reg in self.regions)
            quorum_lat = samples[self.w - 1]
            if quorum_lat == float("inf"):
                failed_quorums += 1
            else:
                latencies.append(quorum_lat)

        success_rate = (num_requests - failed_quorums) / num_requests
        p99 = quantiles(latencies, n=100)[98] if len(latencies) >= 100 else float("inf")
        return {
            "availability": round(success_rate, 5),
            "p99_latency_ms": round(p99, 2),
            "slo_passed": float(p99 <= self.slo_p99_ms and success_rate >= 0.999),
        }
```

---

## 📚 6. Kanonik Bibliyografya ve Temel Eserler

1. **Lamport, L. (1998):** *“The Part-Time Parliament”*, ACM Transactions on Computer Systems, 16(2), 133–169 (Paxos Konsensüsü).
2. **Brewer, E. (2012):** *“CAP Twelve Years Later: How the ‘Rules’ Have Changed”*, IEEE Computer, 45(2), 23–29.
3. **Abadi, D. J. (2012):** *“Consistency Tradeoffs in Modern Distributed Database System Design”*, IEEE Computer (PACELC Teoremi).
4. **Corbett, J. C. et al. (2013):** *“Spanner: Google’s Globally Distributed Database”*, ACM TOCS, 31(3).
5. **Basiri, A. et al. (2016):** *“Chaos Engineering”*, IEEE Software, 33(3), 35–41 (Netflix Chaos Monkey & Steady-State).
6. **MacCárthaigh, C. (2020):** *“Availability with Cell-Based Architectures & Shuffle Sharding”*, AWS Builders' Library Technical Monograph.

---

## 🔬 7. Açık Araştırma Problemleri (2026+)

- **Gri Arızaların (Grey Failures) Otonom Tespiti:** Bileşenlerin tam çökmediği ancak kısmi paket kaybı veya mikro-duraksamalar (GC pauses, noisy neighbor) ürettiği gri arızalarda, klasik sağlık kontrollerinin (health checks) yanılmasını önleyen eBPF tabanlı gözlemlenebilirlik ve nedensel kök-neden çıkarımı.
- **Bölge Tahliyesinde (Region Evacuation) Metastatik Çöküşün Önlenmesi:** Bir bölgeden diğerine trafik kaydırıldığında artan bağlantı kurulum fırtınasının (retry storm) hedef bölgeyi de domino etkisiyle çökertmesini engelleyen adaptif yük atma (adaptive load shedding) kontrol teorisi.
- **Büyük Dil Modelleri İçin Çok Bölgeli KV-Cache Tutarlılığı:** Dağıtık yapay zeka çıkarım kümelerinde durumlu (stateful) bellek önbelleklerinin bölgeler arası düşük gecikmeli aktarımı ve karbon-farkında (carbon-aware) dinamik yönlendirme optimizasyonu.
