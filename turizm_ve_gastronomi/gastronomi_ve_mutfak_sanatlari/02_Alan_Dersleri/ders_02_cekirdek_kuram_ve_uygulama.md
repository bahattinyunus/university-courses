[← Kademe](./README.md) · [📚 Bölüm](../README.md) · [🌌 UAOS Ana Sayfa](../../../readme.md)

# 🧪 Klasik ve Modern Mutfak Teknikleri, Fermantasyon ve Duyusal Analiz

### *Gastronomi ve Mutfak Sanatları · Kademe 02 Ders ve Uygulama Modülü*

> *“Gelenek, külleri korumak değil; ateşi canlı tutmaktır.”* — **Gustav Mahler (mutfak yorumu)**

---

## 1. Haftalık Çekirdek Müfredat Planı (14 Hafta)

| Hafta | Alan | İşlenecek Çekirdek Konular | Uygulama Çıktısı |
| :---: | :--- | :--- | :--- |
| **1–2** | Klasik Fond & Soslar | Fond blanc/brun, demi-glace, emülsiyon soslar | 5 ana sos ve 10 türev sos |
| **3–4** | Et, Balık & Kümes Hayvanı | Kesim, olgunlaştırma (*dry aging*), pişirme dereceleri | Karkas parçalama ve porsiyonlama |
| **5–6** | Pastacılık & Fırıncılık | Gluten ağı, maya/ekşi maya, laminasyon (kruvasan), şeker evreleri | Ekşi maya ekmek ve viennoiserie |
| **7–8** | Türk Mutfağı & Bölgesel Mirası | Osmanlı saray mutfağı, coğrafi işaretli ürünler, yöresel teknikler | Bölgesel menü araştırma projesi |
| **9–10** | Fermantasyon | Laktik (turşu, kimchi), alkolik, koji, kombucha kinetiği | Kontrollü fermantasyon günlüğü |
| **11–12** | Modern Teknikler | Sous-vide, sferifikasyon (aljinat/kalsiyum), jeller, köpükler | Moleküler tabak tasarımı |
| **13–14** | Duyusal Analiz & Menü | Üçgen testi, hedonik ölçek, menü mühendisliği ve maliyet | Tadım paneli raporu ve menü |

---

## 2. Kuramsal Yapı: Fermantasyon Kinetiği ve Duyusal Test İstatistiği

### 2.1 Monod Mikrobiyal Büyüme Kinetiği
Fermantasyonda mikroorganizmaların özgül büyüme hızı, sınırlayıcı substrat derişimi $S$'ye bağlıdır:

$$\mu = \mu_{\max} \frac{S}{K_s + S}$$

Sıcaklık, tuz oranı ve pH kontrolüyle istenen laktik asit bakterileri baskın hale getirilir, bozulma etkenleri baskılanır.

### 2.2 Duyusal Fark Testi
Üçgen testinde panelist üç örnekten farklı olanı bulmaya çalışır; şans eseri doğru tahmin olasılığı $p_0 = 1/3$'tür. Doğru yanıt sayısı binom dağılımıyla test edilir.

```mermaid
flowchart LR
    IDEA["Konsept &\nMevsimsel Malzeme"] --> R_D["Ar-Ge Denemesi\n(Tek Değişkenli)"]
    R_D --> SENS["Duyusal Panel\n(Üçgen + Hedonik Test)"]
    SENS --> STD["Standart Reçete\n(Gramaj & Maliyet)"]
    STD --> MENU["Menü Mühendisliği\n(Popülerlik × Kârlılık)"]
```

---

## 3. Laboratuvar: Python ile Üçgen Testi Anlamlılık Analizi

Aşağıdaki betik, yeni bir tarif ile eski tarif arasında panelistlerin gerçekten fark algılayıp algılamadığını binom testiyle değerlendirir:

```python
from math import comb

def ucgen_testi_p_degeri(panelist, dogru, p0=1/3):
    # P(X >= dogru) — tek yönlü binom testi
    return sum(comb(panelist, k) * p0**k * (1 - p0)**(panelist - k)
               for k in range(dogru, panelist + 1))

panelist, dogru = 30, 16
p = ucgen_testi_p_degeri(panelist, dogru)
print(f"{panelist} panelistten {dogru} doğru tespit -> p = {p:.4f}")
print("Sonuç:", "Anlamlı fark VAR (α=0.05)" if p < 0.05 else "Anlamlı fark YOK")
```

---

## 4. Kanonik Ders Kitapları

- **The Culinary Institute of America**, *The Professional Chef* (Wiley).
- **Sandor Ellix Katz**, *The Art of Fermentation* (Chelsea Green).
- **Harry T. Lawless & Hildegarde Heymann**, *Sensory Evaluation of Food* (Springer).
