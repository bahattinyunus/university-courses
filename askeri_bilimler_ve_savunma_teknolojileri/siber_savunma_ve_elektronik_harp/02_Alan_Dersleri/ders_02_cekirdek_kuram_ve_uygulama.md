[← Kademe](./README.md) · [📚 Bölüm](../README.md) · [🌌 UAOS Ana Sayfa](../../../readme.md)

# 📡 Sinyal İşleme, Bilişsel EW ve Taktik Siber Savunma Sistemleri

### *Siber Savunma ve Elektronik Harp · Kademe 02 Ders ve Uygulama Modülü*

> *“Modern radar ve siber savunma mühendisliği, gürültünün içinden mikro-saniyelik örüntüleri gerçek zamanlı çıkarabilme sanatıdır.”* — **Mark A. Richards**

---

## 1. Haftalık Çekirdek Müfredat Planı (14 Hafta)

| Hafta | Ana Konu | Çekirdek Teknik İçerik | Laboratuvar / Çıktı |
| :---: | :--- | :--- | :--- |
| **1–2** | Sayısal Alıcı Mimarisi | I/Q örnekleme, Nyquist, ADC dinamik aralığı (SFDR), kanalizasyon | SDR ile I/Q spektrum yakalama |
| **3–4** | Radar Darbe Sıkıştırma | LFM Chirp, matched filter, Barker kodları, belirsizlik fonksiyonu | Python/NumPy ile Chirp sıkıştırma |
| **5–6** | Pasif ESM & Yön Bulma | TDOA, FDOA, AoA interferometri, PDW (Pulse Descriptor Word) kümeleme | Çoklu yayıcı PDW ayrıştırma |
| **7–8** | Elektronik Taarruz (EA) | RGPO/VGPO menzil-hız kapısı çekme, DRFM faz nicemleme hataları | DRFM sahte hedef simülasyonu |
| **9–10** | Elektronik Korunma (EP) | Uyarlamalı hüzmeleme (MVDR), yan lob söndürme, CFAR tespiti | CA-CFAR eşikleme uygulaması |
| **11–12** | Taktik Ağ & ICS Savunması | Zero-Trust taktik ağlar, RF-to-Cyber köprüleri, firmware bütünlüğü | Zeek/Suricata ile ICS anomali tespiti |
| **13–14** | Çoklu Sensör Füzyonu | Kalman/IMM hedef takibi, elektronik muharebe düzeni (EOB) | Birleşik CEMA senaryo tatbikatı |

---

## 2. Kuramsal İlişkiler ve Sistem Mimarisi

### 2.1 Doğrusal Frekans Modülasyonlu (LFM) Darbe Sıkıştırma
Geniş menzil ve yüksek çözünürlük ikilemini çözmek için darbe süresi $\tau$ içinde frekans $B$ bandında doğrusal taranır:

$$s(t) = \operatorname{rect}\left(\frac{t}{\tau}\right) \exp\left(j\pi \frac{B}{\tau} t^2\right), \qquad \text{İşleme Kazancı} = B \cdot \tau$$

```mermaid
flowchart LR
    RF["RF Giriş\n(X-Bant Anten)"] --> LNA["Düşük Gürültülü\nYükselteç (LNA)"]
    LNA --> MIX["I/Q Karıştırıcı &\nYüksek Hızlı ADC"]
    MIX --> FPGA["FPGA Kanalizer &\nPDW Çıkarıcı"]
    FPGA --> ESM["Bilişsel Sınıflandırıcı\n(ELINT Kütüphanesi)"]
    ESM --> DRFM["DRFM Modülatör\n(Faz/Gecikme/Doppler)"]
    DRFM --> DAC["DAC & Güç Katı\n(GaN HPA)"]
```

---

## 3. Sayısal Laboratuvar: LFM Chirp Darbe Sıkıştırma ve DRFM Sahte Hedef Simülasyonu

Aşağıdaki Python betiği; gerçek bir hedef yankısı ile DRFM tarafından 40 örnek geciktirilmiş bir sahte hedef (RGPO) sinyalinin eşleşmiş süzgeç (*matched filter*) çıktısını doğrular:

```python
import numpy as np

fs = 100e6       # 100 MHz örnekleme
tau = 4e-6       # 4 mikrosaniye darbe
B = 20e6         # 20 MHz chirp bant genişliği
t = np.arange(-tau / 2, tau / 2, 1 / fs)
chirp = np.exp(1j * np.pi * (B / tau) * t**2)

# Gürültülü alıcı penceresi: gerçek hedef (idx=120) + DRFM sahte yankı (idx=165)
rx = 0.08 * (np.random.randn(600) + 1j * np.random.randn(600))
rx[120:120 + len(chirp)] += 1.0 * chirp
rx[165:165 + len(chirp)] += 1.3 * chirp * np.exp(1j * 0.4)  # Yüksek kazançlı aldatma

# Matched filter (zaman terslemeli eşlenik konvolüsyon)
mf_out = np.abs(np.correlate(rx, chirp, mode="valid"))
peak_indices = np.argsort(mf_out)[-2:][::-1]
print(f"Darbe sıkıştırma kazancı (teorik B*tau): {B * tau:.1f} ({10*np.log10(B*tau):.1f} dB)")
print(f"Tespit edilen iki baskın menzil hücresi: {sorted(peak_indices)}")
```

---

## 4. Kanonik Ders Kitapları

- **Mark A. Richards**, *Fundamentals of Radar Signal Processing* (McGraw-Hill).
- **Andrea De Martino**, *Introduction to Modern EW Systems* (Artech House).
- **Phillip E. Pace**, *Detecting and Classifying Low Probability of Intercept Radar* (Artech House).
