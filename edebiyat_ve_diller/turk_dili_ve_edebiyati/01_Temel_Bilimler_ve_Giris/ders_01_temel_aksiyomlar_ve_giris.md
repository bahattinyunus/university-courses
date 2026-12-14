[← Kademe](./README.md) · [📚 Bölüm](../README.md) · [🌌 UAOS Ana Sayfa](../../../readme.md)

# 📖 Türkçenin Ses ve Biçim Aksiyomları, Tarihsel Gramer ve Edebiyat Kuramı

### *Türk Dili ve Edebiyatı · Kademe 01 Ders ve Uygulama Modülü*

> *“Edebiyat tarihi sadece isim ve eser listesi değildir; bir uygarlığın düşünce ve duyarlılık biçimlerinin metinlerdeki iz düşümüdür.”* — **Ahmet Hamdi Tanpınar**

---

## 🎯 Modülün Amacı

Kademe 01; Türk dilinin fonolojik ve morfolojik yapı yasalarını, cümle dizimi ilkelerini ve edebiyat biliminin temel kuramsal yaklaşımlarını (biçimcilik, yapısalcılık, hermeneutik) sistemli bir zemine oturtur.

---

## ⚖️ Dilbilim ve Edebiyat Kuramının Temel İlkeleri

### 1. Biçimbilimsel Üretkenlik ve Sonlu Durum Morfolojisi
Türkçe, sondan eklemeli (bitişken) yapısıyla tek bir kökten katmanlı çekim ve yapım zincirleri türetir. Biçimlerin diziliş sırası katı bir sonlu durum dönüştürücüsü (*Finite-State Transducer*) gibi işler:

$$\text{Kök} \longrightarrow \text{Yapım Ekleri}^* \longrightarrow \text{Çoğul} \longrightarrow \text{İyelik} \longrightarrow \text{Hâl}$$

Örneğin `göz-lük-çü-ler-imiz-den` diziliminde her ek bir önceki gövdeye ses uyumu (artlık-önlük, düzlük-yuvarlaklık) kısıtlarıyla bağlanır.

### 2. Tarihsel Türk Dili Evrimi ve Lehçe Aileleri

```mermaid
flowchart TB
    PT["Ana Türkçe / Eski Türkçe\n(Göktürk - Uygur - Karahanlı)"] --> B["Bulgar / Çuvaş Kolu"]
    PT --> K["Kıpçak Grubu\n(Tatar, Kazak, Kırgız)"]
    PT --> U["Karluk Grubu\n(Çağatay → Özbek, Uygur)"]
    PT --> O["Oğuz Grubu\n(Eski Anadolu Türkçesi)"]
    O --> OSM["Osmanlı Türkçesi"]
    OSM --> TT["Türkiye Türkçesi & Azerbaycan & Türkmen"]
```

### 3. Edebiyat Bilimi Yöntemleri (Wellek & Warren Çerçevesi)
- **Dışsal (Ekstrinsik) Yaklaşım:** Eseri yazarın biyografisi, sosyoloji, tarih ve psikoloji bağlamında açıklar.
- **İçsel (İntrinsik) Yaklaşım:** Metni özerk bir dilsel yapı olarak ele alır (Rus Biçimciliği — *ostranenie* / yadırgatma, Yeni Eleştiri, Yapısalcı anlatıbilim).

---

## 🔬 Çözümlü Filolojik Uygulama: Köktürkçe Metin Çözümlemesi

**Örnek Cümle (Kül Tigin Anıtı, Güney Yüzü 9):**
`Ölümde ozmışça saķınur men.` / Klasik okunuş: *“Kişi oglı kop ölgeli törümiş.”*

1. **Sözcük Çözümlemesi:**
   - `kişi`: İnsan (isim kökü)
   - `ogl-ı`: Oğul + 3. tekil şahıs iyelik eki (`-ı`, ünlü düşmesi: `oğul > oğlı`)
   - `kop`: Hep, bütün (zarf)
   - `öl-geli`: Öl- fiil kökü + `-geli` amaç bildiren zarf-fiil eki (*ölmek üzere / ölmek için*)
   - `törü-miş`: Türe-, yaratıl- fiili + `-miş` öğrenilen geçmiş zaman/sıfat-fiil eki
2. **Anlamsal Aktarım:** *“İnsanoğlu hep ölümlü (ölmek üzere) yaratılmıştır.”*
3. **Edebi Değer:** Orhun Yazıtları yalnızca siyasi bir söylev değil, paralelizm ve aliterasyonlarla örülü erken dönem Türk hitabet ve felsefe metnidir.

---

## 📚 Temel Kaynaklar

- **Talat Tekin**, *Orhon Türkçesi Grameri* (Türk Dilleri Araştırmaları Dizisi).
- **René Wellek & Austin Warren**, *Edebiyat Teorisi* (Dergâh Yayınları).
- **Zeynep Korkmaz**, *Türkiye Türkçesi Grameri: Şekil Bilgisi* (TDK Yayınları).
