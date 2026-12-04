[← Kademe](./README.md) · [📚 Bölüm](../README.md) · [🌌 UAOS Ana Sayfa](../../../readme.md)

# 🧩 Mantığın Temel Aksiyomları, Çıkarım Kuralları ve Felsefeye Giriş

### *Felsefe · Kademe 01 Ders ve Uygulama Modülü*

> *“Mantık, felsefenin özüdür.”* — **Bertrand Russell**

---

## 🎯 Modül Hedefi

Bu modül, felsefi akıl yürütmenin omurgasını oluşturan klasik önermeler mantığı, birinci dereceden yüklem mantığı, Aristotelesçi tasım (kıyas) teorisi ve temel doğruluk fonksiyonlarını ilk ilkelerden (*first principles*) başlayarak inşa eder. Öğrenci, doğal dildeki argümanları biçimsel dile çevirebilmeli, doğruluk tabloları ve doğal tümdengelim kurallarıyla geçerlilik denetimi yapabilmelidir.

---

## 📐 Klasik Mantığın İlk İlkeleri ve Biçimsel Aksiyomlar

Klasik iki-değerli mantık ($V: \mathcal{L} \to \{1, 0\}$) üç temel düşünme yasası üzerine kurulur:

1. **Özdeşlik İlkesi:** Her önerme kendisine eşdeğerdir:
   $$P \leftrightarrow P$$
2. **Çelişmezlik İlkesi:** Bir önerme ve onun değillemesi aynı anda doğru olamaz:
   $$\neg (P \land \neg P)$$
3. **Üçüncü Halin İmkânsızlığı:** Bir önerme ya doğrudur ya da değillemesi doğrudur:
   $$P \lor \neg P$$

### Önermeler Mantığı Doğruluk Tablosu

| $P$ | $Q$ | $\neg P$ | $P \land Q$ | $P \lor Q$ | $P \to Q$ | $P \leftrightarrow Q$ |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| 1 | 1 | 0 | 1 | 1 | 1 | 1 |
| 1 | 0 | 0 | 0 | 1 | 0 | 0 |
| 0 | 1 | 1 | 0 | 1 | 1 | 0 |
| 0 | 0 | 1 | 0 | 0 | 1 | 1 |

### Temel Geçerli Çıkarım Kuralları ve Yüklem Mantığı

- **Modus Ponens (MP):** $\{P \to Q,\; P\} \vdash Q$
- **Modus Tollens (MT):** $\{P \to Q,\; \neg Q\} \vdash \neg P$
- **Hipotetik Tasım (HS):** $\{P \to Q,\; Q \to R\} \vdash P \to R$
- **De Morgan Yasaları:** $\neg(P \land Q) \equiv (\neg P \lor \neg Q)$ ve $\neg(P \lor Q) \equiv (\neg P \land \neg Q)$
- **Birinci Dereceden Yüklem Mantığı (FOL) Niceleyicileri:**
  $$\forall x (Fx \to Gx) \quad \text{(Tümel Olumlu: Tüm } F\text{'ler } G\text{'dir)}$$
  $$\exists x (Fx \land Gx) \quad \text{(Tikel Olumlu: Bazı } F\text{'ler } G\text{'dir)}$$
  $$\neg \forall x\, Fx \equiv \exists x\, \neg Fx$$

---

## 🗺️ Argüman Değerlendirme ve Geçerlilik Akışı

```mermaid
flowchart TD
    A["Doğal Dil Argümanı"] --> B["Öncül (P) ve Sonuç (C) Ayrıştırma"]
    B --> C["Biçimsel Dille Sembolleştirme (PL / FOL)"]
    C --> D{"Mantıksal Geçerlilik Testi<br/>(Doğruluk Tablosu / Ağaç / Tümdengelim)"}
    D -- "Karşı-örnek var (P=1, C=0)" --> E["Geçersiz Argüman (Biçimsel Safsata)"]
    D -- "Karşı-örnek yok" --> F["Geçerli Argüman"]
    F --> G{"Öncüller Gerçekte Doğru mu?"}
    G -- "Evet" --> H["Sağlam Argüman (Sound)"]
    G -- "Hayır" --> I["Geçerli Fakat Sağlam Değil"]
```

---

## 🔬 Çözümlü Argüman Analizi: Aristotelesçi Tasım ve FOL Çevirisi

**Doğal Dil Argümanı (Barbara Kipi - AAA-1):**
- *(P1)* Bütün rasyonel varlıklar ahlaki sorumluluk taşır.
- *(P2)* Bütün insanlar rasyonel varlıklardır.
- *(C)* O halde, bütün insanlar ahlaki sorumluluk taşır.

**1. Yüklem Mantığına Çeviri:**
$Rx$: $x$ rasyonel bir varlıktır; $Mx$: $x$ ahlaki sorumluluk taşır; $Hx$: $x$ insandır.
- $(1)\; \forall x (Rx \to Mx)$ — Öncül
- $(2)\; \forall x (Hx \to Rx)$ — Öncül

**2. Doğal Tümdengelim Kanıtı:**
- $(3)\; Ha \to Ra$ — Evrensel Özelleme ($\forall E$), (2)'den keyfi $a$ bireyi için
- $(4)\; Ra \to Ma$ — Evrensel Özelleme ($\forall E$), (1)'den $a$ bireyi için
- $(5)\; Ha \to Ma$ — Hipotetik Tasım (HS), (3) ve (4)'ten
- $(6)\; \forall x (Hx \to Mx)$ — Evrensel Genelleme ($\forall I$), (5)'ten (keyfi $a$ üzerinde kısıtlama yok) $\blacksquare$

**Değerlendirme:** Argüman biçimsel olarak **geçerlidir**. Ancak **sağlamlık** tartışması felsefi düzeyde (P1) ve (P2)'nin doğruluğuna (örneğin, rasyonalite tanımı ve bebekler/bilişsel engelli bireylerin durumu gibi sınır vakalara) odaklanır.

---

## 📚 Temel Kaynaklar

1. **Aristoteles**, *Organon I–III (Kategoriler, Önerme Üzerine, Birinci Analitikler)* — Klasik tasım kuramının kurucu metinleri.
2. **Irving M. Copi, Carl Cohen & Victor Rodych**, *Introduction to Logic* (15. Baskı) — Argüman analizi, safsatalar ve sembolik mantık.
3. **Paul Teller**, *A Modern Formal Logic Primer* — Önermeler ve yüklem mantığında doğal tümdengelim.
4. **Teo Grünberg**, *Sembolik Mantık El Kitabı* — Türkçe literatürde biçimsel mantık standardı.
5. **Bertrand Russell**, *Felsefe Sorunları (The Problems of Philosophy)* — Bilgi, görünüş-gerçeklik ve tümevarım üzerine giriş.
