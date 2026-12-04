[← Kademe](./README.md) · [📚 Bölüm](../README.md) · [🌌 UAOS Ana Sayfa](../../../readme.md)

# ⚖️ Çekirdek Hukuk Dalları: Anayasa, Medeni, Ceza ve İdare Hukuku

### *Hukuk · Kademe 02 Ders ve Uygulama Modülü*

> *“Özgürlük, kanunların izin verdiği her şeyi yapabilme hakkıdır.”* — **Montesquieu (Kanunların Ruhu)**

---

## 🎯 Modülün Amacı

Kademe 02, pozitif hukukun dört ana taşıyıcı sütununu (**Anayasa Hukuku**, **Medeni ve Borçlar Hukuku**, **Ceza Hukuku** ve **İdare Hukuku**) hem teorik sistematiği hem de yargısal uyuşmazlık çözüm mekanizmalarıyla bütünleştirir. Öğrencinin bir hukuki olayı çok disiplinli biçimde (kamu hukuku yaptırımı + özel hukuk tazminatı + anayasal hak boyutu) analiz etmesini sağlar.

---

## 📅 12 Haftalık Çekirdek Hukuk Müfredat Tablosu

| Hafta | Hukuk Dalı | Çekirdek Kurum ve İlkeler | Uygulama / Vaka Çıktısı |
| :--- | :--- | :--- | :--- |
| **1–3** | Anayasa Hukuku | Kuvvetler ayrılığı, temel hakların sınırlandırılması (AY m. 13), norm denetimi, bireysel başvuru | Ölçülülük testi (*elverişlilik, gereklilik, orantılılık*) raporu |
| **4–6** | Medeni & Borçlar Hukuku | Hak ve fiil ehliyeti, sözleşmenin kurulması, irade sakatlıkları, borca aykırılık, mülkiyet | Sözleşme geçerlilik ve tazminat sorumluluğu analizi |
| **7–9** | Ceza Hukuku (Genel) | Suçun unsurları (tipiklik, hukuka aykırılık, kusurluluk), kast/taksir, teşebbüs, iştirak, içtima | Suç teorisi basamaklı (*üçlü sistem*) vaka çözümü |
| **10–12** | İdare Hukuku & İYUK | İdari işlemin 5 unsuru (yetki, şekil, sebep, konu, maksat), iptal ve tam yargı davaları, hizmet kusuru | İdari işlemin hukuka uygunluk denetimi ve dava dilekçesi taslağı |

---

## 🔍 Anayasal Hak Sınırlaması ve Ölçülülük Karar Akışı (AY m. 13)

Bir temel hakka yönelik devlet müdahalesinin anayasaya uygunluğu, Anayasa Mahkemesi ve AİHM içtihatlarında şu aşamalı denetim şemasıyla test edilir:

```mermaid
flowchart TD
    A["Temel Hakka Müdahale Tespiti"] --> B{"Müdahale Kanunla\nÖngörülmüş mü? (Kanunilik)"}
    B -->|Hayır| X["ANAYASAYA AYKIRI / İHLAL"]
    B -->|Evet| C{"Anayasada Öngörülen\nMeşru Bir Amaç Var mı?"}
    C -->|Hayır| X
    C -->|Evet| D{"Ölçülülük Testi:\n1. Elverişli mi?\n2. Gerekli (En Hafif Araç) mi?\n3. Orantılı (Adil Denge) mı?"}
    D -->|Herhangi Biri Hayır| X
    D -->|Üçü de Evet| E{"Hakkın Özüne Dokunmama ve\nDemokratik Toplum Düzeni Gereklerine Uygun mu?"}
    E -->|Hayır| X
    E -->|Evet| Y["ANAYASAYA UYGUN MÜDAHALE"]
```

---

## 📋 Yapılandırılmış İçtihat ve Olay Analizi

**Uyuşmazlık Özeti:** Bir belediye encümeni, ruhsatlı bir işletmenin gece müzik yayını yaptığı gerekçesiyle, savunma almadan ve kanunda öngörülen kademeli para cezası yerine doğrudan "süresiz faaliyetten men" kararı vermiştir.

### Çok Katmanlı Hukuki Değerlendirme
1. **İdare Hukuku Boyutu (5 Unsur Denetimi):**
   - *Şekil Unsuru:* İlgilinin savunmasının alınmaması (adil yargılanma ve savunma hakkının idari usule yansıması) ağır şekil sakatlığı oluşturur.
   - *Konu ve Sebep Unsuru:* Kanunda kademeli yaptırım (uyarı → idari para cezası → geçici kapatma) öngörülürken doğrudan süresiz kapatma uygulanması, sebep ile konu arasındaki ölçülülük bağını koparır.
   - *Yargısal Yol:* İşlemin tebliğinden itibaren 60 gün içinde İdare Mahkemesinde **iptal davası** ve telafisi güç zarar nedeniyle **yürütmenin durdurulması** (İYUK m. 27) talep edilir; uğranılan ticari kazanç kaybı için **tam yargı davası** açılabilir.
2. **Anayasa Hukuku Boyutu:** Mülkiyet ve teşebbüs özgürlüğüne yapılan müdahale, daha hafif bir tedbirle (para cezası) amaca ulaşmak mümkünken en ağır yaptırım seçildiği için AY m. 13 kapsamında **gereklilik** ve **orantılılık** ölçütlerini ihlal eder.

---

## 📚 Kanonik Ders Kitapları

- **Gözler, K.**, *Türk Anayasa Hukuku* & *İdare Hukuku* — Sistematik kamu hukuku temel eserleri.
- **Oğuzman, M. K. & Barlas, N.**, *Medeni Hukuk*; **Oğuzman, M. K. & Öz, M. T.**, *Borçlar Hukuku Genel Hükümler* — Özel hukukun klasik referansları.
- **Koca, M. & Üzülmez, İ.**, *Türk Ceza Hukuku Genel Hükümler* — Çağdaş suç teorisi ve ceza hukuku dogmatiği.
- **Günday, M.**, *İdare Hukuku* — İdari teşkilat, işlemler ve yargısal denetim.
