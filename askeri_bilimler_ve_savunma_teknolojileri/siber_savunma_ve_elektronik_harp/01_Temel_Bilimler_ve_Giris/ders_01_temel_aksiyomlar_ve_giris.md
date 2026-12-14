[← Kademe](./README.md) · [📚 Bölüm](../README.md) · [🌌 UAOS Ana Sayfa](../../../readme.md)

# ⚡ Elektromanyetik Spektrum Fiziği, Radar Denklemi ve Siber Tehdit Temelleri

### *Siber Savunma ve Elektronik Harp · Kademe 01 Ders ve Uygulama Modülü*

> *“Elektronik harp, elektromanyetik enerjinin savaş alanındaki hareket yasalarını bilgi üstünlüğüne tahvil etme bilimidir.”* — **David L. Adamy**

---

## 🎯 Modülün Amacı

Kademe 01, siber savunma ve elektronik harbin arkasındaki temel fiziksel ve enformasyonel aksiyomları kurar. Radar menzil denklemi, gürültü tabanı, Shannon kanal kapasitesi ve siber-fiziksel saldırı yüzeyi teorisi matematiksel olarak bütünleştirilir.

---

## ⚖️ Çekirdek Aksiyomlar ve Kuramsal Çerçeve

### 1. Monostatik Radar Menzil Denklemi
$P_t$ tepe gücüne, $G$ anten kazancına ve $\lambda$ dalga boyuna sahip bir radarın, $\sigma$ radar kesit alanlı hedeften $R$ mesafesinde aldığı güç $P_r$:

$$P_r = \frac{P_t G^2 \lambda^2 \sigma}{(4\pi)^3 R^4 L}$$

Burada $L \ge 1$ sistem ve atmosferik kayıpları gösterir. Alınan gücün $R^{-4}$ ile azalması, tek yönlü karıştırma (jamming) gücünün ise $R_j^{-2}$ ile azalması, elektronik taarruzun temel fiziksel kaldıracıdır.

### 2. Gürültü Tabanı, SNR ve Shannon–Hartley Sınırı
$B$ bant genişliğindeki bir alıcının termal gürültü gücü ve gürültü faktörü $F$ ile belirlenen algılama eşiği:

$$N = k_B T_0 B F, \qquad C = B \log_2\left(1 + \frac{S}{N + J}\right)$$

Karıştırıcı gücü $J$ arttıkça haberleşme kanalının maksimum bilgi hızı $C$ logaritmik olarak çöker; modern Bilişsel EW bu oranı minimum enerjiyle maksimize etmeyi hedefler.

### 3. Siber-Elektromanyetik Kill Chain Bütünleşmesi

```mermaid
flowchart LR
    A["1. Pasif Keşif (ESM / OSINT)\nYayıcı ve Ağ Haritalama"] --> B["2. Karakterizasyon (ELINT / DPI)\nDalga Formu & Protokol Analizi"]
    B --> C["3. Vektör Seçimi\nRF Jamming vs. Siber Enjeksiyon"]
    C --> D["4. Senkronize Etki (CEMA)\nDRFM Yanıltma / C2 Kesintisi"]
    D --> E["5. Hasar Kıymetlendirmesi (BDA)\nSpektrum & Telemetri Doğrulama"]
```

---

## 🔬 Çözümlü Uygulama: Self-Screening Jammer İçin Crossover Menzili

**Problem:** $P_t = 100\text{ kW}$ ($50\text{ dBW}$), anten kazancı $G = 35\text{ dB}$, kaybı $L = 6\text{ dB}$ ($4$) olan X-bant bir radar, $\sigma = 5\text{ m}^2$ RCS'li bir platformu izlemektedir. Platformdaki öz-koruma karıştırıcısı (SSJ) $P_j = 500\text{ W}$ ve $G_j = 10\text{ dB}$ ($10$) ile radarın $B_r = 2\text{ MHz}$ bant genişliğini örten $B_j = 20\text{ MHz}$ baraj karıştırması yapmaktadır. $J/S = 1$ ($0\text{ dB}$) olduğu **crossover menzilini** ($R_{co}$) hesaplayınız.

1. **Formül:** $J/S = \frac{P_j G_j}{P_t G} \frac{4\pi R^2 L}{\sigma} \frac{B_r}{B_j}$ denkleminden $J/S = 1$ için:

$$R_{co} = \sqrt{\frac{P_t G \sigma B_j}{4\pi P_j G_j L B_r}}$$

2. **Sayısal Yerine Koyma:** $G = 10^{3.5} \approx 3162.3$, $P_t = 10^5\text{ W}$, $\sigma = 5\text{ m}^2$, $B_j/B_r = 10$, $P_j = 500\text{ W}$, $G_j = 10$, $L = 4$:

$$R_{co} = \sqrt{\frac{10^5 \times 3162.3 \times 5 \times 10}{4\pi \times 500 \times 10 \times 4}} = \sqrt{\frac{1.581 \times 10^{10}}{2.513 \times 10^5}} \approx \sqrt{62912} \approx 250.8\text{ m}$$

**Yorum:** Baraj karıştırması enerjiyi geniş banda yaydığı için $R_{co}$ çok düşüktür. Aynı karıştırıcı DRFM ile $B_j \approx B_r$ olacak şekilde dar bant spot/aldatma karıştırmasına geçerse enerji verimliliği 10 kat artar.

---

## 📚 Temel Kaynaklar

- **Filippo Neri**, *Introduction to Electronic Defense Systems* (SciTech Publishing).
- **Richard A. Poisel**, *Electronic Warfare Target Location Methods* (Artech House).
- **Ross J. Anderson**, *Security Engineering* (Wiley) — Fiziksel, kriptografik ve sistem güvenliği temelleri.
