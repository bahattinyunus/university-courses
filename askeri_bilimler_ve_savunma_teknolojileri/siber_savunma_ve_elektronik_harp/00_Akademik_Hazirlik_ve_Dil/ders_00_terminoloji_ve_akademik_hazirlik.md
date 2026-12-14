[← Kademe](./README.md) · [📚 Bölüm](../README.md) · [🌌 UAOS Ana Sayfa](../../../readme.md)

# 🛡️ Siber Savunma ve Elektronik Harp Terminolojisi, Spektrum Dili ve Hazırlık

### *Siber Savunma ve Elektronik Harp · Kademe 00 Ders ve Uygulama Modülü*

> *“Görünmeyeni duyabilen ve elektromanyetik spektrumu kontrol edebilen kuvvet, sahadaki fiziksel üstünlüğü daha ilk darbeden önce belirler.”* — **Sun Tzu & Modern Spektrum Doktrini**

---

## 1. Modülün Amacı ve Kapsamı

Bu hazırlık modülü; **Elektronik Harp (EW)**, **Siber Operasyonlar (Cyber Ops)** ve **Sinyal İstihbaratı (SIGINT)** disiplinlerinin ortak teknik dilini, NATO standart kısaltmalarını, RF/mikrodalga fiziksel birimlerini ve uluslararası savunma doktrini literatürünü akıcı biçimde okuyabilme yetkinliği kazandırır. Amaç, öğrenciyi klasik BT güvenliği kavramlarından **spektrum-temelli siber-fiziksel muharebe** diline geçirmektir.

---

## 2. Çekirdek Savunma ve Spektrum Terminolojisi (TR / EN Sözlük)

| Türkçe Terim | İngilizce Karşılık | Sembol / Kısaltma | Kavramsal Açıklama |
| :--- | :--- | :--- | :--- |
| **Elektronik Destek** | Electronic Support | `ES / ESM` | Tehdit yayıcılarının pasif tespiti, yön bulma (DF) ve kimliklendirilmesi |
| **Elektronik Taarruz** | Electronic Attack | `EA / ECM` | Düşman radar/haberleşme sistemlerini karıştırma (jamming) veya yanıltma |
| **Elektronik Korunma** | Electronic Protection | `EP / ECCM` | Dost sistemlerin karıştırma ve EMP etkilerine karşı dayanıklılık önlemleri |
| **Sayısal RF Bellek** | Digital Radio Frequency Memory | `DRFM` | Gelen radar darbesini örnekleyip faz/frekans değiştirerek geri yansıtan sistem |
| **Sinyal İstihbaratı** | Signals Intelligence | `SIGINT` | İletişim (COMINT) ve elektronik/radar (ELINT) sinyallerinden elde edilen istihbarat |
| **Etkin İzotropik Yayılan Güç** | Effective Isotropic Radiated Power | `EIRP` | Anten kazancı ile verici gücünün çarpımı ($\text{dBW}$ veya $\text{dBm}$) |
| **Karıştırma / Sinyal Oranı** | Jamming-to-Signal Ratio | `J/S` | Karıştırıcı gücünün hedef alıcıdaki gerçek sinyal gücüne logaritmik oranı |
| **Radar Kesit Alanı** | Radar Cross Section | `RCS` ($\sigma$) | Hedefin radar enerjisini yansıtma etkinliğini ölçen eşdeğer alan ($\text{m}^2$ / $\text{dBsm}$) |
| **Frekans Atlamalı Yayılı Spektrum** | Frequency-Hopping Spread Spectrum | `FHSS` | Taşıyıcı frekansını sözde-rastgele diziyle hızla değiştirerek jamming direnci sağlama |
| **Siber-Elektromanyetik Faaliyetler** | Cyber Electromagnetic Activities | `CEMA` | Siber operasyonlar ile elektronik harbin komuta-kontrol altında bütünleşik icrası |
| **Endüstriyel Kontrol Sistemleri** | Industrial Control Systems | `ICS / SCADA` | Kritik altyapı ve silah platformu alt sistemlerinin gerçek zamanlı denetimi |
| **Yüksek Güçlü Mikrodalga** | High-Power Microwave | `HPM` | Yönlendirilmiş darbe enerjisiyle rakip elektroniği kalıcı/geçici devre dışı bırakma |

---

## 3. Logaritmik Birimler, Spektrum Bantları ve Doktrin Notasyonu

Elektronik harp mühendisliğinde dinamik aralıklar çok geniş olduğu için tüm güç ve kazanç hesapları desibel ($\text{dB}$) ölçeğinde yapılır:

$$P_{\text{dBm}} = 10 \log_{10}\left(\frac{P_{\text{W}}}{10^{-3}\text{ W}}\right), \qquad L_{\text{FSPL}}(\text{dB}) = 20\log_{10}(d) + 20\log_{10}(f) + 20\log_{10}\left(\frac{4\pi}{c}\right)$$

- **IEEE / NATO Radar Bantları:** `L` (1–2 GHz), `S` (2–4 GHz), `C` (4–8 GHz), `X` (8–12 GHz), `Ku` (12–18 GHz), `Ka` (26.5–40 GHz).
- **Siber Çerçeve Referansları:** Kurumsal ve Taktik ağlarda `MITRE ATT&CK` ve `MITRE ATT&CK for ICS` taktik-teknik matrisleri ortak harekat dili sağlar.

---

## 4. Savunma Literatürü Aktif Okuma Protokolü

1. **Tehdit Modeli Çıkarma:** Bir radar veya siber doktrin metnini okurken önce sensör/ağ katmanını, frekans bandını ve komuta zincirini çıkarın.
2. **Link Bütçesi Doğrulama:** Yazarın verdiği menzil veya `J/S` iddialarını Friis iletim denklemi ile boyut analizi yaparak kontrol edin.
3. **Karşı-Önlem Eşlemesi:** Her `EA` tekniğinin yanına mutlaka karşılık gelen `EP` (ör. yan lob söndürme, darbe sıkıştırma, sıfır-güven segmentasyonu) tekniğini not edin.

---

## 5. Kademe 01'e Geçiş Önkoşul Kontrol Listesi

- [ ] Desibel ($\text{dB}, \text{dBm}, \text{dBW}, \text{dBsm}$) dönüşümlerini hesap makinesiz yaklaşık olarak yapabiliyorum.
- [ ] `ESM`, `ECM`, `ECCM` ve `CEMA` kavramlarının taktik farklarını örneklerle açıklayabiliyorum.
- [ ] Karmaşık sayılar, Euler formülü ($e^{j\omega t}$) ve Fourier dönüşümünün temel fiziksel anlamını biliyorum.
- [ ] OSI 7 katmanı ile `TCP/IP`, `MIL-STD-1553` ve `CAN-Bus` protokollerinin temel yapısını tanıyorum.
- [ ] İngilizce NATO/IEEE teknik veri föylerini (*datasheet*) ve tehdit bültenlerini sözlüksüz okuyabiliyorum.

---

## 6. Önerilen Hazırlık Kaynakları

- **David L. Adamy**, *EW 101: A First Course in Electronic Warfare* (Artech House) — Desibel hesabından anten ve alıcı temellerine berrak giriş.
- **Merrill I. Skolnik**, *Introduction to Radar Systems* (McGraw-Hill) — Radar denklemi ve hedef tespit fiziğinin temel kaynağı.
- **MITRE Corporation**, *ATT&CK Knowledge Base & D3FEND Matrix* (Açık Erişim) — Siber tehdit taktikleri ve savunma mimarisi sözlüğü.
