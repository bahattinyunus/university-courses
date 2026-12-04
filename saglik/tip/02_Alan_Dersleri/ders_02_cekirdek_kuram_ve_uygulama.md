[← Kademe](./README.md) · [📚 Bölüm](../README.md) · [🌌 UAOS Ana Sayfa](../../../readme.md)

# 🏥 Klinik Çekirdek: Patoloji, Farmakoloji ve İç Hastalıkları Entegrasyonu

### *Tıp · Kademe 02 Ders ve Uygulama Modülü*

> *“İyi hekim hastalığı tedavi eder; büyük hekim ise hastalığa sahip olan insanı tedavi eder.”* — **William Osler**

---

## 🎯 Modülün Amacı

Kademe 02, preklinik bilimlerle klinik tıp arasındaki köprüyü kurar. Hücresel hasar mekanizmalarını (**Patoloji**), reseptör-ilaç etkileşimlerini (**Farmakoloji**) ve yatak başı tanı-tedavi algoritmalarını (**İç Hastalıkları, Cerrahi ve Pediatri çekirdeği**) bütüncül bir klinik muhakeme çerçevesinde birleştirir.

---

## 📅 12 Haftalık Entegre Klinik Müfredat Planı

| Hafta | Ana Modül | Çekirdek Konular | Klinik / Laboratuvar Çıktısı |
| :--- | :--- | :--- | :--- |
| **1–2** | Genel Patoloji | Hücre zedelenmesi, akut/kronik enflamasyon, doku onarımı | Histopatolojik preparat ve enflamasyon belirteçleri analizi |
| **3–4** | Neoplazi & İmmünopatoloji | Karsinogenez, TNM evreleme, aşırı duyarlılık (Tip I–IV) | Biyopsi raporlama ve otoimmün panel yorumlama |
| **5–6** | Temel & Otonom Farmakoloji | Farmakokinetik ($ADME$), farmakodinamik, kolinerjik/adrenerjik ajanlar | Doz-yanıt eğrisi, yarı ömür ($t_{1/2}$) ve yükleme dozu hesabı |
| **7–8** | Kardiyopulmoner Klinik | Akut koroner sendromlar, kalp yetmezliği, KOAH, astım, pnömoni | 12 derivasyonlu EKG, akciğer grafisi ve spirometri değerlendirmesi |
| **9–10** | Endokrin & Nefroloji | Diyabet, tiroid patolojileri, akut böbrek hasarı, glomerülonefritler | Glomerüler filtrasyon hızı (eGFR) ve elektrolit yönetimi |
| **11–12** | Enfeksiyon & Gastrointestinal | Sepsis (SOFA skoru), antibiyotik yönetimi, siroz, GİS kanamaları | Ampirik antimikrobiyal seçimi ve akut batın ayırıcı tanısı |

---

## 🩺 Klinik Karar Verme ve Ayırıcı Tanı Akışı

Klinik pratikte akut göğüs ağrısı gibi yüksek riskli bir semptom, olasılık temelli (*Bayesyen*) triage ve hayati tehditlerin dışlanması (*rule-out*) ilkesiyle yönetilir:

```mermaid
flowchart TD
    A["Akut Göğüs Ağrısı ile Başvuru"] --> B["İlk 10 Dakika: Vital Bulgular, 12-Derivasyon EKG ve Troponin"]
    B --> C{"EKG'de ST Elevasyonu\nveya Yeni LBBB?"}
    C -->|Evet| D["STEMI Protokolü:\nAcil Primer PKG (<90 dk) + Dual Antiplatelet"]
    C -->|Hayır| E{"Yüksek Duyarlıklı\nTroponin Pozitif mi?"}
    E -->|Evet| F["NSTEMI:\nGRACE Skoru, Antikoagülasyon, Erken İnvaziv Strateji"]
    E -->|Hayır| G["Kritik Dışlamalar:\nAort Diseksiyonu (BT Anjiyo), Pulmoner Emboli (Wells/D-Dimer), Pnömotoraks"]
    G --> H["Düşük Riskli Stabil Tablo:\nEfor Testi / Stres Görüntüleme ve Ayaktan İzlem"]
```

---

## 📋 Yapılandırılmış Klinik Vaka Analizi

**Hasta:** 62 yaşında erkek, 35 paket-yıl sigara öyküsü ve kontrolsüz hipertansiyon mevcut. 45 dakikadır süren, sol kola ve çeneye yayılan baskı tarzında retrosternal ağrı ve soğuk terleme ile başvuruyor.
- **Fizik Muayene:** KB $155/95\text{ mmHg}$, Nabız $104/\text{dk}$, $\text{SpO}_2$ %96, akciğer oskültasyonu normal.
- **EKG:** V1–V4 derivasyonlarında $3\text{ mm}$ ST segment elevasyonu; DII, DIII, aVF'de resiprokal ST depresyonu.

### Patofizyoloji ve Farmakolojik Yönetim
1. **Patolojik Mekanizma:** Sol ön inen koroner arter (*LAD*) proksimalinde aterosklerotik plağın rüptürü, doku faktörü maruziyeti ve oklüzif trombüs gelişimi sonucu transmural miyokard iskemisi (anterior STEMI).
2. **Akut Farmakoterapi:**
   - **Asetilsalisilik Asit (300 mg çiğneme):** Siklooksijenaz-1 (COX-1) irreversibl inhibisyonu ile $\text{TXA}_2$ sentezini bloke eder.
   - **$\text{P2Y}_{12}$ İnhibitörü (Tikagrelor veya Prasugrel):** Trombosit agregasyonunu ikincil yolaktan durdurur.
   - **Anfraksiyone Heparin:** Antitrombin III aktivasyonunu artırarak trombin (Faktör IIa) ve Faktör Xa'yı inhibe eder.
   - **Yüksek Yoğunluklu Statin (Atorvastatin 80 mg):** HMG-CoA redüktaz inhibisyonu ve pleiotropik plak stabilizasyonu sağlar.
3. **Kesin Tedavi:** Kapı-balon süresi 90 dakikanın altında olacak şekilde primer perkütan koroner girişim (PKG) uygulanır; taburculukta beta-bloker ve ACE inhibitörü ile ventriküler yeniden şekillenme (*remodeling*) önlenir.

---

## 📚 Kanonik Ders Kitapları

- **Kumar, Abbas & Aster**, *Robbins & Cotran Pathologic Basis of Disease* — Genel ve sistemik patolojinin temel referansı.
- **Loscalzo, Fauci, Kasper et al.**, *Harrison's Principles of Internal Medicine* — İç hastalıkları klinik yaklaşım ve patofizyoloji ansiklopedisi.
- **Brunton & Knollmann**, *Goodman & Gilman's The Pharmacological Basis of Therapeutics* — Moleküler ve klinik farmakoloji standardı.
- **Katzung & Vanderah**, *Basic & Clinical Pharmacology* — İlaç sınıfları ve klinik uygulamalar.
