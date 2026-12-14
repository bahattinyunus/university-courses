[← Kademe](./README.md) · [📚 Bölüm](../README.md) · [🌌 UAOS Ana Sayfa](../../../readme.md)

# 🫀 Egzersiz Fizyolojisi, Biyomekanik ve Futbol Performansının Aksiyomları

### *Futbol Bilimi · Kademe 01 Ders ve Uygulama Modülü*

> *“Antrenman adaptasyonu, organizmanın stres ile toparlanma arasındaki dengeye verdiği biyolojik yanıttır.”* — **Hans Selye (uyarlama)**

---

## 🎯 Modülün Amacı

Kademe 01; futbol performansının fizyolojik ve mekanik temellerini — enerji sistemleri, süperkompanzasyon, sprint kinematiği ve şut biyomekaniği — aksiyomatik olarak kurar.

---

## ⚖️ Futbol Biliminin Temel Aksiyomları

### 1. Fitness–Yorgunluk Modeli (Banister)
Sporcunun $t$ anındaki performansı, geçmiş antrenman yüklerinin $w(s)$ ürettiği pozitif adaptasyon (fitness) ile negatif etki (yorgunluk) arasındaki farktır:

$$p(t) = p_0 + k_1 \sum_{s<t} w(s) e^{-(t-s)/\tau_1} - k_2 \sum_{s<t} w(s) e^{-(t-s)/\tau_2}$$

Tipik olarak $\tau_1 \approx 42$ gün (fitness yavaş söner) ve $\tau_2 \approx 7$ gün (yorgunluk hızlı söner); bu nedenle maç öncesi yük azaltma (*tapering*) performansı yükseltir.

### 2. Sprint Kinematiği
Bir sprintin hız-zaman profili üstel modelle tanımlanır:

$$v(t) = v_{\max}\left(1 - e^{-t/\tau}\right)$$

Elit futbolcularda $v_{\max} \approx 9\text{–}10\text{ m/s}$ ve $\tau \approx 1.0\text{–}1.3\text{ s}$'dir; ilk 10 metredeki ivmelenme maç kazandıran pozisyonlarda belirleyicidir.

### 3. Antrenman Adaptasyon Döngüsü

```mermaid
flowchart LR
    LOAD["Antrenman Uyaranı\n(Dış Yük: GPS)"] --> INT["İçsel Yük\n(HR, sRPE, Laktat)"]
    INT --> FAT["Akut Yorgunluk"]
    FAT --> REC["Toparlanma\n(Uyku, Beslenme)"]
    REC --> SUP["Süperkompanzasyon\n(Performans Artışı)"]
    SUP --> LOAD
```

---

## 🔬 Çözümlü Uygulama: ACWR ile Sakatlık Riski Değerlendirmesi

**Senaryo:** Bir oyuncunun son 4 haftalık haftalık sRPE yükleri: 2200, 2400, 2300 ve 3600 AU'dur.

1. **Akut Yük (son hafta):** $3600$ AU.
2. **Kronik Yük (4 haftalık ortalama):** $(2200 + 2400 + 2300 + 3600) / 4 = 2625$ AU.
3. **ACWR:** $3600 / 2625 \approx 1.37$.

**Yorum:** Literatürde $0.8 \le \text{ACWR} \le 1.3$ "güvenli bölge", $\text{ACWR} > 1.5$ ise yüksek sakatlık riski olarak kabul edilir. $1.37$ değeri sınırın üzerindedir; bir sonraki hafta yükün kademeli artırılması önerilir. (Not: ACWR'nin istatistiksel sınırlılıkları Kademe 05'te ele alınır.)

---

## 📚 Temel Kaynaklar

- **W. Larry Kenney, Jack H. Wilmore & David L. Costill**, *Physiology of Sport and Exercise* (Human Kinetics).
- **Tim J. Gabbett**, *The training—injury prevention paradox* (BJSM, 2016).
- **Roger Bartlett**, *Introduction to Sports Biomechanics* (Routledge).
