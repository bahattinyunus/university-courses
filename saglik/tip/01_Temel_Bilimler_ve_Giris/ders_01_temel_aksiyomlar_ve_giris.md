[← Kademe](./README.md) · [📚 Bölüm](../README.md) · [🌌 UAOS Ana Sayfa](../../../readme.md)

# 🧬 Tıbbın Temel Aksiyomları: Fizyoloji, Biyokimya ve Homeostaz

### *Tıp · Kademe 01 Ders ve Uygulama Modülü*

> *“İç ortamın sabitliği, özgür ve bağımsız bir yaşamın koşuludur.”* — **Claude Bernard**

---

## 🎯 Modülün Amacı

Kademe 01, insan organizmasını organ sistemleri düzeyinde ezberlemek yerine **ilk ilkelerden (first principles)** yola çıkarak anlamayı hedefler. Fizikokimya yasalarının (difüzyon, ozmoz, hidrostatik basınç, asit-baz dengesi ve membran potansiyelleri) hücresel fizyolojiyi nasıl yönettiğini ve bu dengelerin bozulmasının klinik patofizyolojiye nasıl dönüştüğünü matematiksel ve kavramsal modellerle ele alır.

---

## ⚖️ Biyomedikal Fizyolojinin Temel Aksiyomları

### 1. Homeostaz ve Negatif Geribildirim Döngüsü
Vücut sıcaklığı, arteriyel kan basıncı, kan glukozu ve ekstraselüler pH gibi kritik değişkenler dar fizyolojik aralıklarda tutulur. Bir sapma (*error signal*) algılandığında sensörler (baroreseptörler, kemoreseptörler) bilgiyi entegrasyon merkezine (hipotalamus, beyin sapı) iletir ve efektör organlar sapmayı tersine çevirecek yanıtı üretir.

```mermaid
flowchart LR
    S["Fiziksel/Kimyasal Uyaran\n(Örn. Kan Basıncı Düşüşü)"] --> R["Sensör / Reseptör\n(Karotis Sinüs Baroreseptörü)"]
    R --> A["Afferent Yol\n(N. Glossopharyngeus / N. Vagus)"]
    A --> C["Entegrasyon Merkezi\n(Medulla Oblongata - NTS)"]
    C --> E["Efferent Sempatik Yanıt\n(Kalp Hızı ve Vazokonstriksiyon Artışı)"]
    E --> F["Homeostatik Düzeltme\n(Ortalama Arter Basıncı Normalleşir)"]
    F -.->|Negatif Geribildirim| S
```

### 2. Asit-Baz Dengesi: Henderson-Hasselbalch Denklemi
Arteriyel kan pH'ı ($7{,}35 - 7{,}45$) bikarbonat tampon sistemi üzerinden akciğerler ($P_{\text{CO}_2}$) ve böbrekler ($\text{HCO}_3^-$) tarafından eşgüdümlü düzenlenir:

$$\text{pH} = 6{,}1 + \log_{10}\left(\frac{[\text{HCO}_3^-]}{0{,}03 \times P_{\text{aCO}_2}}\right)$$

Bu denklem, solunumsal bozuklukların ($P_{\text{aCO}_2}$ değişimi) renal kompanzasyonla, metabolik bozuklukların ($[\text{HCO}_3^-]$ değişimi) ise dakikalar içinde solunumsal kompanzasyonla dengelendiğini nicel olarak gösterir.

### 3. Mikrodolaşım ve Starling Kuvvetleri
Kapiller duvardan interstisyel alana net sıvı filtrasyonu ($J_v$), hidrostatik ve onkotik basınç gradyanlarının farkıyla belirlenir:

$$J_v = K_f \left[ (P_c - P_i) - \sigma (\pi_c - \pi_i) \right]$$

Burada $K_f$ filtrasyon katsayısı, $P_c$ kapiller hidrostatik basınç, $P_i$ interstisyel hidrostatik basınç, $\sigma$ yansıma katsayısı, $\pi_c$ plazma onkotik basıncı ve $\pi_i$ interstisyel onkotik basınçtır. Kalp yetmezliğinde $P_c$ artışı, nefrotik sendrom veya sirozda ise albümin kaybına bağlı $\pi_c$ düşüşü ödem oluşturur.

### 4. Membran Potansiyeli ve Nernst-Goldman İlkeleri
Uyarılabilir hücrelerin (nöron, kardiyomiyosit) dinlenim potansiyeli başlıca $\text{K}^+$ geçirgenliğine bağlıdır. Tek bir iyonun denge potansiyeli Nernst denklemiyle hesaplanır:

$$E_{\text{ion}} = \frac{RT}{zF} \ln\left(\frac{[\text{ion}]_{\text{dış}}}{[\text{ion}]_{\text{iç}}}\right) \approx \frac{61{,}5}{z} \log_{10}\left(\frac{[\text{ion}]_{\text{dış}}}{[\text{ion}]_{\text{iç}}}\right) \text{ mV } (37^\circ\text{C})$$

---

## 🔬 Çözümlü Klinik Fizyoloji Uygulaması: Arteriyel Kan Gazı (AKG) Analizi

**Vaka Özeti:** 24 yaşında Tip 1 diyabet hastası acil servise kusma, karın ağrısı ve derin-hızlı solunum (*Kussmaul solunumu*) ile başvuruyor.
**Laboratuvar:** $\text{pH} = 7{,}18$, $P_{\text{aCO}_2} = 22\text{ mmHg}$, $[\text{HCO}_3^-] = 8\text{ mEq/L}$, $\text{Na}^+ = 136\text{ mEq/L}$, $\text{Cl}^- = 100\text{ mEq/L}$.

1. **Primer Bozukluk:** $\text{pH} < 7{,}35$ (asidemi) ve $[\text{HCO}_3^-] < 22\text{ mEq/L}$ olduğundan primer tablo **metabolik asidoz**dur.
2. **Anyon Açığı (AG) Hesabı:**
   $$\text{AG} = [\text{Na}^+] - ([\text{Cl}^-] + [\text{HCO}_3^-]) = 136 - (100 + 8) = 28\text{ mEq/L}$$
   Normal aralık $8 - 12\text{ mEq/L}$ olduğundan **yüksek anyon açıklı metabolik asidoz** (diyabetik ketoasidoz kaynaklı $\beta$-hidroksibütirat ve asetoasetat birikimi) saptanır.
3. **Solunumsal Kompanzasyon (Winter Formülü):**
   $$\text{Beklenen } P_{\text{aCO}_2} = 1{,}5 \times [\text{HCO}_3^-] + 8 \pm 2 = 1{,}5(8) + 8 \pm 2 = 20 \pm 2\text{ mmHg}$$
   Ölçülen $P_{\text{aCO}_2} = 22\text{ mmHg}$ beklenen aralıkta ($18-22\text{ mmHg}$) olduğundan solunumsal kompanzasyon uygundur; ek solunumsal bozukluk yoktur.

---

## 📚 Temel Kaynaklar

- **Guyton & Hall**, *Textbook of Medical Physiology* (14. Baskı) — Sistem fizyolojisi ve homeostatik entegrasyon.
- **Boron & Boulpaep**, *Medical Physiology* — Hücresel ve moleküler düzeyde biyofiziksel fizyoloji.
- **Nelson & Cox**, *Lehninger Principles of Biochemistry* — Enzim kinetiği, metabolik yolaklar ve biyoenerjetik.
- **Netter, F. H.**, *Atlas of Human Anatomy* — Topografik ve klinik anatomi görsel referansı.
