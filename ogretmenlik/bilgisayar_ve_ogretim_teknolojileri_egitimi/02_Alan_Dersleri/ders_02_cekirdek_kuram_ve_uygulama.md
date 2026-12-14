[← Kademe](./README.md) · [📚 Bölüm](../README.md) · [🌌 UAOS Ana Sayfa](../../../readme.md)

# 💻 Öğretim Tasarımı Mühendisliği, LMS Mimarisi ve Öğrenme Analitiği

### *Bilgisayar ve Öğretim Teknolojileri Eğitimi · Kademe 02 Ders ve Uygulama Modülü*

> *“Veriyle aydınlatılmamış bir öğrenme ortamında öğretim tasarımcısı karanlıkta hedefe ok atar; öğrenme analitiği o hedefi görünür kılar.”* — **George Siemens (uyarlama)**

---

## 1. Haftalık Çekirdek Müfredat Planı (14 Hafta)

| Hafta | Alan | İşlenecek Çekirdek Konular | Uygulama / Laboratuvar Çıktısı |
| :---: | :--- | :--- | :--- |
| **1–2** | ADDIE & SAM Mühendisliği | İhtiyaç analizi, görev çözümlemesi, hızlı prototipleme, hikâye tahtası | Kapsamlı Öğretim Tasarımı Belgesi |
| **3–4** | Çoklu Ortam & Mikro Öğrenme | Mayer'in 12 ilkesi, etkileşimli video, senaryo-tabanlı dallanma | Etkileşimli H5P / Web ders paketi |
| **5–6** | LMS & Birlikte Çalışabilirlik | Moodle/Canvas mimarisi, LTI 1.3, SCORM 2004 vs. xAPI + LRS | Yerel LMS + xAPI olay akışı kurulumu |
| **7–8** | Programlama Pedagojisi | Blok tabanlı (Scratch) → metin (Python) geçişi, PRIMM yöntemi, hata ayıklama | İlköğretim/lise kodlama modülü |
| **9–10** | Bilgi İzleme (BKT / DKT) | Öğrenme hızı, kayma (*slip*) ve tahmin (*guess*) parametreleri | Python ile BKT öğrencilik simülasyonu |
| **11–12** | Oyunlaştırma & Simülasyon | Öz-Belirleme Kuramı (Özerklik, Yetkinlik, İlişkililik), WebXR temelleri | Eğitsel mini oyun veya sanal lab |
| **13–14** | Erişilebilirlik & Değerlendirme | Kirkpatrick 4 Düzeyi, WCAG 2.2, A/B pedagojik etki testi | Etki değerlendirme ve erişilebilirlik raporu |

---

## 2. Kuramsal Yapı: Bayesyen Bilgi İzleme (BKT) ve xAPI Ekosistemi

### 2.1 Bayesyen Bilgi İzleme Güncelleme Denklemleri
Öğrencinin $t$ anında beceriyi bilme olasılığı $P(L_t)$, tahmin olasılığı $P(G)$, kayma olasılığı $P(S)$ ve öğrenme geçiş olasılığı $P(T)$ iken doğru yanıt sonrası sonsal olasılık:

$$P(L_t \mid \text{Doğru}) = \frac{P(L_t)(1 - P(S))}{P(L_t)(1 - P(S)) + (1 - P(L_t))P(G)}, \qquad P(L_{t+1}) = P(L_t \mid \text{Gözlem}) + (1 - P(L_t \mid \text{Gözlem}))P(T)$$

```mermaid
flowchart LR
    ACT["Öğrenci Etkileşimi\n(Video, Quiz, Kod Editörü)"] -->|"xAPI (Actor-Verb-Object)"| LRS["Learning Record Store\n(LRS Veri Deposu)"]
    LRS --> BKT["BKT / IRT Motoru\n(Beceri Kestirimi)"]
    BKT --> REC["Uyarlamalı Öneri\n(İskele Desteği / Yeni Görev)"]
    BKT --> INST["Öğretmen Gösterge Paneli\n(Erken Risk Uyarısı)"]
```

---

## 3. Öğrenme Analitiği Laboratuvarı: Python ile BKT Bilgi Durumu Güncellemesi

Aşağıdaki Python betiği; bir öğrencinin ardışık yanıt dizisi (`[False, True, True, True]`) boyunca bir konudaki ustalaşma olasılığının (`P(L)`) Bayesçi olarak nasıl yükseldiğini hesaplar:

```python
def bkt_guncelle(gozlemler, p_init=0.25, p_t=0.20, p_g=0.20, p_s=0.10):
    p_l = p_init
    iz = []
    for adim, dogru in enumerate(gozlemler, 1):
        if dogru:
            pay = p_l * (1.0 - p_s)
            payda = pay + (1.0 - p_l) * p_g
        else:
            pay = p_l * p_s
            payda = pay + (1.0 - p_l) * (1.0 - p_g)
        p_l_obs = pay / payda
        p_l = p_l_obs + (1.0 - p_l_obs) * p_t
        iz.append((adim, dogru, round(p_l, 4)))
    return iz

sonuc = bkt_guncelle([False, True, True, True, True])
for adim, dogru, olasilik in sonuc:
    durum = "Doğru" if dogru else "Yanlış"
    print(f"Adım {adim} ({durum:6s}) -> Ustalaşma Olasılığı P(L) = {olasilik:.4f}")
```

---

## 4. Kanonik Ders Kitapları

- **Julie Dirksen**, *Design for How People Learn* (New Riders).
- **Michael Allen**, *Leaving ADDIE for SAM* (ATD Press).
- **Ryan S. Baker**, *Big Data and Education* — Eğitim veri madenciliği yöntemleri.
