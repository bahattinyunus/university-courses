[← Kademe](./README.md) · [📚 Bölüm](../README.md) · [🌌 UAOS Ana Sayfa](../../../readme.md)

# 🚀 Bilişsel Elektronik Harp, RF-Siber Füzyon ve İleri Proje Tasarımı

### *Siber Savunma ve Elektronik Harp · Kademe 03 Ders ve Uygulama Modülü*

> *“Sabit tehdit kütüphaneleri bilinmeyen dalga formları karşısında kördür; yeni nesil savunma, spektrumda çevrimiçi öğrenen bilişsel döngüler gerektirir.”* — **Simon Haykin**

---

## 1. İleri Uzmanlaşma Odakları

| Uzmanlaşma Alanı | Çekirdek Problem Uzayı | Referans Teknoloji Yığını | Hedeflenen Çıktı |
| :--- | :--- | :--- | :--- |
| **Bilişsel Jamming & RL** | Bilinmeyen çevik radarlara karşı dinamik dalga formu seçimi | `PyTorch`, `Gymnasium`, `GNU Radio` | Q-learning / PPO tabanlı uyarlanabilir karıştırıcı |
| **LPI / LPD Dalga Formları** | Düşük yakalanma olasılıklı haberleşme ve radar tasarımı | `OFDM`, `FHSS/DSSS`, `USRP B210` | Gürültü altı tespit dirençli link prototipi |
| **Avionik & Taktik Veri Yolu Güvenliği** | `MIL-STD-1553B`, `ARINC 429`, `CAN` hatlarında enjeksiyon tespiti | `Scapy`, `Zeek`, `YARA`, Donanım TAP | Gerçek zamanlı bus anomali IDS motoru |
| **RF Parmak İzi & Siber-RF Köprüsü** | Cihaz donanım kusurlarından (CFO, I/Q dengesizliği) kimlik doğrulama | `SciPy`, `SoapySDR`, Spektrum Analizörü | Donanım tabanlı RF kimlik doğrulama sınıflandırıcısı |

---

## 2. Açık Kaynak Araç Yığını

- **SDR & RF Simülasyon:** `GNU Radio`, `SoapySDR`, `gqrx`, `inspectrum`, `Liquid-DSP`
- **Ağ & Taktik Güvenlik:** `Suricata`, `Zeek`, `Wireshark`, `Ghidra` (Gömülü RF firmware tersine mühendislik)
- **Modelleme:** `NumPy`, `SciPy`, `MATLAB/Octave`, `PyTorch`

---

## 3. Bitirme Projesi Tasarımı: CEMA Taktik Spektrum ve Ağ Korelasyon Motoru

Öğrenci, bir taktik komuta merkezindeki **pasif RF izleme (SDR)** ile **taktik IP ağ telemetrisini (Zeek)** tek bir zaman-senkronlu korelasyon motorunda birleştiren prototip tasarlar:

```mermaid
flowchart TB
    SDR["SDR Ön Uç\n(I/Q & PDW Akışı)"] --> FUSE["Zaman-Senkronlu\nCEMA Korelasyon Motoru"]
    NET["Taktik Ağ Sensörü\n(Zeek / NetFlow)"] --> FUSE
    FUSE --> DET1["RF Anomali\n(Sahte Baz İstasyonu / Jamming)"]
    FUSE --> DET2["Siber Anomali\n(C2 Beacon / ICS Komut Enjeksiyonu)"]
    DET1 & DET2 --> DASH["Karar Destek Panosu\n(Olay Zinciri & Karşı-Tedbir Önerisi)"]
```

### Değerlendirme Rubriği
1. **Yanlış Alarm Oranı ($P_{fa}$):** Sentetik karmaşık spektrum gürültüsünde $P_{fa} < 10^{-3}$ altında $\ge \%92$ tespit doğruluğu.
2. **Gecikme Bütçesi:** PDW çıkarımından uyarı üretimine kadar uçtan uca gecikme $\le 50\text{ ms}$.
3. **Tekrarlanabilirlik:** Docker/Python ortamında deterministik veri setiyle tam yeniden üretilebilir test raporu.
