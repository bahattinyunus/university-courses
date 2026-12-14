[← Kademe](./README.md) · [📚 Bölüm](../README.md) · [🌌 UAOS Ana Sayfa](../../../readme.md)

# 🔍 Metin Tenkidi, Dijital Beşeri Bilimler ve Edim-Bilim Projeleri

### *Türk Dili ve Edebiyatı · Kademe 03 Ders ve Uygulama Modülü*

> *“Geçmişin yazma mirasını dijital çağın hesaplamalı araçlarıyla buluşturmak, yalnızca arşivlemek değil; o metinleri yeniden konuşturmaktır.”* — **Dijital Beşeri Bilimler İlkesi**

---

## 1. İleri Uzmanlaşma Odakları

| Odak Alanı | Problem Uzayı | Araç Seti | Beklenen Çıktı |
| :--- | :--- | :--- | :--- |
| **Tenkitli Metin Neşri** | Çoklu el yazması nüshalarından şecere (stemma) kurma ve aparat hazırlama | `LaTeX (reledmac)`, `TEI-XML`, `CollateX` | Eleştirel edisyon kritik dosyası |
| **Hesaplamalı Türkoloji (NLP)** | Türkçe morfolojik belirsizlik giderme, NER ve tarihî metin etiketleme | `spaCy`, `Zemberek`, `BERTurk`, `UD-Turkish` | Açık kaynak etiketli tarihî derlem |
| **Karşılaştırmalı Mitoloji & Halkbilimi** | Aarne-Thompson-Uther masal tipleri ve Dede Korkut motif indeksleme | `Thompson Motif Index`, `QGIS`, `Python` | Motif haritası ve yapısal inceleme |
| **Modern Roman & Söylem Analizi** | Bakhtin çoksesliliği, bilinç akışı ve ideolojik söylem çözümlemesi | `Voyant Tools`, `NVivo` / `Python` | Anlatı ağı ve söylem raporu |

---

## 2. Açık Kaynak Araç Yığını

- **Metin Kodlama & Edisyon:** `TEI-XML (P5)`, `Oxygen / VS Code XML`, `LaTeX (ekdosis / reledmac)`
- **Türkçe NLP & Derlem:** `Zemberek-NLP`, `Turkish-NLP / HuggingFace BERTurk`, `AntConc`, `Voyant Tools`
- **Görüntü & Paleografya:** `Transkribus` (El yazması HTR), `IIIF` dijital yazma görüntüleyicileri

---

## 3. Bitirme Projesi: TEI-XML Tabanlı Dijital Divan/Yazma Edisyonu ve Stilometri Panosu

Öğrenci; en az 3 farklı yazma nüshası bulunan bir klasik veya geç dönem metninin (ör. 100 beyitlik bir mesnevi bölümü veya gazel seçkisi) dijital tenkitli neşrini ve istatistiksel incelemesini üretir:

```mermaid
flowchart LR
    MSS["Yazma Nüshalar\n(A, B, C Kütüphane Kopyaları)"] --> TRANS["Transkripsiyon &\nNüsha Karşılaştırma"]
    TRANS --> TEI["TEI-XML Kritik Aparat\n(&lt;app&gt;, &lt;lem&gt;, &lt;rdg&gt;)"]
    TEI --> PDF["Bilimsel Neşir\n(HTML + PDF/LaTeX)"]
    TEI --> NLP["Derlem Analizi\n(Sözcük/Kafiye/Stilometri)"]
```

### Değerlendirme Rubriği
1. **Filolojik Doğruluk:** Transkripsiyon işaretleri ve nüsha farkları (*variant readings*) bilimsel aparata eksiksiz işlenmelidir.
2. **TEI-XML Geçerliliği:** Üretilen XML belgesi resmi TEI P5 şemasından sıfır doğrulama hatasıyla geçmelidir.
3. **Analitik Sentez:** Metnin aruz/vezin sapmaları ve sözvarlığı istatistikleri tarihsel dönemle ilişkilendirilmelidir.
