[← Kademe](./README.md) · [📚 Bölüm](../README.md) · [🌌 UAOS Ana Sayfa](../../../readme.md)

# 🎨 Stüdyo Aydınlatması, Renk Bilimi ve Hesaplamalı Görüntüleme

### *Fotoğraf · Kademe 02 Ders ve Uygulama Modülü*

> *“Büyük fotoğrafçı ışığı yalnızca beklemez; ışığı ölçer, şekillendirir ve anlamın hizmetine koşar.”* — **Gregory Heisler**

---

## 1. Haftalık Çekirdek Müfredat Planı (14 Hafta)

| Hafta | Alan | İşlenecek Çekirdek Konular | Stüdyo / Laboratuvar Çıktısı |
| :---: | :--- | :--- | :--- |
| **1–2** | Stüdyo Aydınlatma Geometrisi | Ters kare yasası ($1/r^2$), ana/dolgu/saç ışığı, Rembrandt & kelebek aydınlatma | Çok ışıklı portre ve ürün ışık diyagramı |
| **3–4** | Fotometri & Işık Ölçümü | Olay ışığı (*incident*) vs yansıyan (*spot*) ölçüm, gri kart (%18 yansıtma) | Bölge Sistemi ton yerleştirme deneyi |
| **5–6** | Analog & Alternatif Baskı | Gümüş jelatin banyo kimyası, cyanotype, platin-paladyum baskı | Karanlık oda kontak baskı portfolyosu |
| **7–8** | Renk Bilimi & ICC Yönetimi | CIE 1931 XYZ, CIE $L^*a^*b^*$, $\Delta E_{2000}$ renk farkı, monitör/yazıcı kalibrasyonu | Renk doğruluklu Fine Art baskı akışı |
| **9–10** | Belgesel & Kavramsal Anlatı | Görsel hikâye kurgusu, dizi editing, etik sınırlar | 12 fotoğraflık tematik görsel deneme |
| **11–12** | Hesaplamalı Fotoğrafçılık I | HDR ton eşleme, Focus Stacking, Panoramik homografi birleştirme | Çoklu pozlama derinlik/DR sentezi |
| **13–14** | Hesaplamalı Fotoğrafçılık II | Gürültü azaltma, ışık alanı (*light field*) ve fotogrametriye giriş | Çok açılı 3B nokta bulutu modeli |

---

## 2. Kuramsal İlişkiler: Ters Kare Yasası ve Algısal Renk Farkı

### 2.1 Aydınlatma Düşüşü ve Ters Kare Yasası
Noktasal bir ışık kaynağının $r$ mesafesindeki aydınlık düzeyi $E = I / r^2$ ile azalır. Kaynağı konuya yakınlaştırmak ($r$ küçük) konu üzerindeki gölge geçişini yumuşatırken arka planın hızla kararmasını sağlar.

### 2.2 Algısal Renk Uzayı (CIE $L^*a^*b^*$)
İnsan gözünün renk farkı algısını modellemek için kullanılan Öklid uzaklığı:

$$\Delta E^*_{ab} = \sqrt{(L^*_2 - L^*_1)^2 + (a^*_2 - a^*_1)^2 + (b^*_2 - b^*_1)^2}$$

$\Delta E < 1.0$ insan gözünün ayırt edemediği renk tutarlılığını temsil eder.

```mermaid
flowchart LR
    RAW["14-Bit Lineer RAW"] --> WB["Beyaz Dengesi &\nKamera ICC Profili"]
    WB --> LAB["CIE L*a*b* Ton &\nGamut Eşleme"]
    LAB --> SOFT["Soft Proofing\n(Kağıt Profili Simülasyonu)"]
    SOFT --> PRINT["Fine Art Pigment Baskı\n(ISO 12647 Uyumlu)"]
```

---

## 3. Hesaplamalı Laboratuvar: Python ile Lineer Pozlama Birleştirme (Basit HDR)

Aşağıdaki Python betiği; gölge ve açık tonları ayrı ayrı yakalayan 3 farklı pozlamadan (`-2 EV`, `0 EV`, `+2 EV`) doygunluk maskesiyle tek bir yüksek dinamik aralıklı (HDR) parlaklık haritası hesaplar:

```python
import numpy as np

# Sentetik 3 pozlama (normalleştirilmiş 0..1): -2 EV, 0 EV, +2 EV
np.random.seed(7)
sahne_hdr = np.exp(np.linspace(-3, 2, 16)).reshape(4, 4)
ev_carpanlari = [0.25, 1.0, 4.0]
pozlama_yigini = [np.clip(sahne_hdr * g, 0.0, 1.0) for g in ev_carpanlari]

# Doygun pikselleri (0.05..0.95 dışı) dışlayan üçgen ağırlık fonksiyonu
pay, payda = np.zeros_like(sahne_hdr), np.zeros_like(sahne_hdr) + 1e-8
for img, g in zip(pozlama_yigini, ev_carpanlari):
    w = np.maximum(0.0, 0.5 - np.abs(img - 0.5))
    pay += w * (img / g)
    payda += w

kurtarilmis_hdr = pay / payda
bagil_hata = np.mean(np.abs(kurtarilmis_hdr - sahne_hdr) / sahne_hdr)
print(f"Kurtarılan HDR dinamik aralık: {kurtarilmis_hdr.max()/kurtarilmis_hdr.min():.1f}:1")
print(f"Ortalama bağıl parlaklık hatası: %{bagil_hata * 100:.2f}")
```

---

## 4. Kanonik Ders Kitapları

- **Fil Hunter, Steven Biver & Paul Fuqua**, *Light: Science & Magic* (Routledge) — Yansıma ve aydınlatma fiziğinin standart kitabı.
- **Bruce Fraser, Chris Murphy & Fred Bunting**, *Real World Color Management* (Peachpit Press).
- **Richard Szeliski**, *Computer Vision: Algorithms and Applications* (Springer) — Hesaplamalı fotoğrafçılık bölümleri.
