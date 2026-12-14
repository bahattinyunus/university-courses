[← Kademe](./README.md) · [📚 Bölüm](../README.md) · [🌌 UAOS Ana Sayfa](../../../readme.md)

# ✒️ Klasik Türk Edebiyatı, Yeni Türk Edebiyatı ve Derlem Dilbilimi

### *Türk Dili ve Edebiyatı · Kademe 02 Ders ve Uygulama Modülü*

> *“Her dönem kendi insan tipini ve hayal dünyasını önce dilin imkânları içinde inşa eder; Divan’dan Cumhuriyet’e uzanan çizgi bu estetik arayışın tarihidir.”* — **Mehmet Kaplan**

---

## 1. Haftalık Çekirdek Müfredat Planı (14 Hafta)

| Hafta | Alan | İşlenecek Çekirdek Konular | Uygulama / Çıktı |
| :---: | :--- | :--- | :--- |
| **1–2** | Eski Türk Edebiyatı | Nazım şekilleri (gazel, kaside, mesnevi, rubai), aruz ve bahirler | Fuzûlî & Bâkî gazel şerhi |
| **3–4** | Eski Türk Edebiyatı | Sebk-i Hindî (Nâilî, Neşâtî, Şeyh Galib), hikemî tarz (Nâbî) | Beyit yapısökümü ve mazmun ağı |
| **5–6** | Halk Edebiyatı | Anonim, Âşık ve Tekke geleneği; koşma, semai, nefes, halk hikâyeleri | Yunus Emre & Karacaoğlan analizi |
| **7–8** | Yeni Türk Edebiyatı | Tanzimat (Şinasi, Namık Kemal), Servet-i Fünûn (Tevfik Fikret, Halit Ziya) | *Aşk-ı Memnu* anlatıbilim çözümlemesi |
| **9–10** | Yeni Türk Edebiyatı | Millî Edebiyat, Cumhuriyet romanı ve şiiri (Tanpınar, Oğuz Atay, İkinci Yeni) | *Saatleri Ayarlama Enstitüsü* analizi |
| **11–12** | Anlambilim & Sözdizimi | Türkçede fiil çatısı, kiplik, görünüş, deyimleşme ve metafor | Sentaktik ağaç çözümlemesi |
| **13–14** | Hesaplamalı Filoloji | Dijital derlem hazırlama, TF-IDF, hece/vezin ve Burrows Delta analizi | Python ile üslup ölçüm deneyi |

---

## 2. Kuramsal Yapı: Anlatı Katmanları ve İstatistiksel Stilometri

### 2.1 Klasik Şiirde Aruz Kalıbı ve Anlam Dengesi
Bir gazelde ses mimarisi (`vezin` + `kafiye` + `redif`) ile anlam ekseni (`söz sanatları` + `tenasüp`) paralel işler. Örneğin *Mefâ‘îlün Mefâ‘îlün Mefâ‘îlün Mefâ‘îlün* (`· — — —`) kalıbında her açık/kapalı hece kesin bir ritmik zamanlama üretir.

### 2.2 Stilometrik Uzaklık Ölçümü (Burrows Delta)
İki metin $A$ ve $B$ arasındaki üslup mesafesi, en sık kullanılan $N$ işlevsel sözcüğün z-skorları ($z_i$) üzerinden ölçülür:

$$\Delta_B(A, B) = \frac{1}{N} \sum_{i=1}^{N} \left| z_i(A) - z_i(B) \right|$$

```mermaid
flowchart LR
    M["Yazma / Matbu Metin"] --> TR["Transkripsiyon & OCR\n(Unicode UTF-8)"]
    TR --> NORM["Normalizasyon & Lemmatizasyon\n(Kök-Ek Ayrıştırma)"]
    NORM --> FEAT["Özellik Çıkarımı\n(N-Gram, Ek Dağılımı, Vezin)"]
    FEAT --> STAT["Stilometrik & Semantik\nKarşılaştırma"]
```

---

## 3. Dijital Filoloji Laboratuvarı: Python ile Türkçe Sözcük ve Ek Çeşitliliği Analizi

Aşağıdaki Python betiği; metinler üzerinde **Tip-Örnek Oranı (TTR)** ve sözcük uzunluğu dağılımını ölçerek iki farklı edebi dönemin sözvarlığı yoğunluğunu karşılaştırır:

```python
import re
from collections import Counter

def metin_profili(metin: str) -> dict:
    sozcukler = re.findall(r"[A-Za-zÇĞİÖŞÜçğıöşüâîûÂÎÛ]+", metin.lower())
    if not sozcukler:
        return {"toplam": 0, "tekil": 0, "ttr": 0.0, "ort_uzunluk": 0.0}
    sayac = Counter(sozcukler)
    ttr = len(sayac) / len(sozcukler)
    ort_uz = sum(len(s) for s in sozcukler) / len(sozcukler)
    return {
        "toplam": len(sozcukler),
        "tekil": len(sayac),
        "ttr": round(ttr, 3),
        "ort_uzunluk": round(ort_uz, 2),
        "en_sik_3": sayac.most_common(3),
    }

ornek_divan = "Bende mecnundan füzun aşıklık istidadı var aşık-ı sadık menem mecnunun ancak adı var"
ornek_modern = "İnsan yaşadığı yere benzer o yerin suyuna toprağına suyunda yüzen balığa toprağını iten çiçeğe"
print("Divan Beyti:", metin_profili(ornek_divan))
print("Modern Düz yazı:", metin_profili(ornek_modern))
```

---

## 4. Kanonik Ders Kitapları

- **Haluk İpekten**, *Eski Türk Edebiyatı Nazım Şekilleri ve Aruz* (Dergâh).
- **Mehmet Kaplan**, *Şiir Tahlilleri I–II* & *Hikâye Tahlilleri* (Dergâh).
- **Berna Moran**, *Türk Romanına Eleştirel Bir Bakış I–III* (İletişim Yayınları).
