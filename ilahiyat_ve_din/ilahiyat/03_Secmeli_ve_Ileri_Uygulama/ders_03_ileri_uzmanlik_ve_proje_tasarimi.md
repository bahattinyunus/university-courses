[← Kademe](./README.md) · [📚 Bölüm](../README.md) · [🌌 UAOS Ana Sayfa](../../../readme.md)

# 🔎 İleri Metin Şerhi, Dijital Hadis Ağları ve Din Felsefesi Projeleri

### *İlahiyat · Kademe 03 Ders ve Uygulama Modülü*

> *“Geleneği taklit etmek ataların küllerini saklamak değil, o küllerin içindeki canlı ateşi bugünün sorularına taşımaktır.”* — **Muhammed İkbal (uyarlama)**

---

## 1. İleri Uzmanlaşma Odakları

| Uzmanlaşma Alanı | Problem Uzayı | Araç Seti | Beklenen Çıktı |
| :--- | :--- | :--- | :--- |
| **Dijital İsnâd & Tabakât Ağları** | Binlerce râvî arasındaki hoca-talebe zincirlerinin graf analizi | `NetworkX`, `Gephi`, `Shamela / OpenITI` | Merkezilik ve kesinti analizli isnâd grafı |
| **Çağdaş Din Felsefesi** | Kötülük problemi, ilahi sıfatlar ve bilim-din epistemolojisi | `Modal Mantık`, `Bayesçi İstidlal` | Analitik din felsefesi tartışma raporu |
| **İslam İktisadı ve Fıkıh** | Katılım finansı akitleri (Murâbaha, Mudârebe, Sukuk) ve etik denetim | `AAOIFI Standartları`, `Klasik Fıkıh` | Finansal ürün fıkhî uygunluk incelemesi |
| **Karşılaştırmalı Mistisizm & Sanat** | Tasavvuf estetiği, hat/mimarî sembolizmi ve Doğu-Batı mistik metinleri | `Metin Karşılaştırma`, `TEI` | Tematik şerh ve karşılaştırma dosyası |

---

## 2. Açık Kaynak Dijital İlahiyat Araç Yığını

- **Dijital Külliyat & Arşiv:** `OpenITI`, `Al-Maktaba al-Shamela`, `TDV İslâm Ansiklopedisi`, `Kur'ân Corpus (corpus.quran.com)`
- **Ağ & Metin Analizi:** `Python (NetworkX, NLTK)`, `Gephi`, `Zotero` (İSNAD eklentisi)

---

## 3. Bitirme Projesi: Bir Hadis Külliyatı Bâbı İçin Dijital İsnâd Grafiği ve Metin Varyantı Analizi

Öğrenci; seçtiği bir temel konudaki (ör. adalet veya emanet hadisleri) en az 25 tarik/rivayeti dijital ortamda modelleyerek *medâr* (ortak râvî) analizini gerçekleştirir:

```mermaid
flowchart LR
    RAW["Birincil Hadis Kaynakları\n(Buhârî, Müslim, Ahmed b. Hanbel)"] --> PARSE["Râvî & Tarih Çıkarımı\n(Tekrîb / Tehzîb)"]
    PARSE --> NET["Yönlü İsnâd Grafiği\n(Ortak Halka / Medâr Tespiti)"]
    NET --> VAR["Metin Varyantları ile\nÇapraz Doğrulama"]
    VAR --> REP["İsnâd-Metin Bütünleşik\nAraştırma Raporu"]
```

### Değerlendirme Rubriği
1. **Tarihî & Râvî Tutarlılığı:** Her râvînin vefat tarihi ve tabakası arasında *münkatı‘* (kopuk) veya anakronik bağlantı bulunmamalıdır.
2. **Metin-İsnâd Eşleşmesi:** Râvî kollarındaki lafız farkları stemma ağacı üzerinde gösterilmelidir.
3. **Kaynak Disiplini:** Tüm ikincil ve birincil atıflar eksiksiz İSNAD 2. edisyon standardında verilmelidir.
