[← Kademe](./README.md) · [📚 Bölüm](../README.md) · [🌌 UAOS Ana Sayfa](../../../readme.md)

# 🧩 Çekirdek Matematik Kuramları: Analiz, Soyut Cebir ve Topoloji

### *Matematik · Kademe 02 Ders ve Uygulama Modülü*

> *“Matematik, farklı şeylere aynı adı verme sanatıdır.”* — **Henri Poincaré**

---

## 1. Haftalık Çekirdek Müfredat Planı

Kademe 02, lisans matematik eğitiminin üç ana sütununu (**Gerçel/Karmaşık Analiz**, **Soyut Cebir** ve **Genel Topoloji**) bütüncül bir 14 haftalık programda birleştirir:

| Hafta | Ana Disiplin | İşlenecek Çekirdek Konular | Temel Teorem / Sonuç |
| :---: | :--- | :--- | :--- |
| **1–2** | Gerçel Analiz | Metrik uzaylar, tamlık, tıkızlık (kompaktlık), bağlantılılık | Heine–Borel & Bolzano–Weierstrass Teoremleri |
| **3–4** | Gerçel Analiz | Fonksiyon dizileri, düzgün yakınsaklık, güç serileri | Weierstrass M-Testi, Arzelà–Ascoli Teoremi |
| **5–6** | Soyut Cebir | Gruplar, alt gruplar, devirli gruplar, Lagrange teoremi | Birinci Grup İzomorfizma Teoremi |
| **7–8** | Soyut Cebir | Normal alt gruplar, bölüm grupları, grup etkileri | Sylow Teoremleri & Orbit–Stabilizer |
| **9–10** | Soyut Cebir | Halkalar, idealler, asal/maksimal idealler, cisim genişlemeleri | Temel Galois Kuramı & PID/UFD Hiyerarşisi |
| **11–12** | Genel Topoloji | Topolojik uzaylar, bazlar, çarpım/bölüm topolojisi, ayrılma aksiyomları | Tychonoff Teoremi & Urysohn Lemması |
| **13–14** | Karmaşık Analiz | Holomorf fonksiyonlar, Cauchy–Riemann denklemleri, rezidü hesabı | Cauchy İntegral Formülü & Liouville Teoremi |

---

## 2. Kuramsal Denklemler ve Yapısal İlişkiler

### 2.1 Cauchy–Riemann Denklemleri ve Cauchy İntegral Formülü
Karmaşık düzlemde $f(z) = u(x,y) + i v(x,y)$ fonksiyonunun holomorf olması için:

$$\frac{\partial u}{\partial x} = \frac{\partial v}{\partial y}, \qquad \frac{\partial u}{\partial y} = -\frac{\partial v}{\partial x}$$

Kapalı ve basit bir $\gamma$ eğrisi içindeki her $z_0$ noktası için holomorf $f$'nin değeri sınır integraliyle tamamen belirlenir:

$$f(z_0) = \frac{1}{2\pi i} \oint_{\gamma} \frac{f(z)}{z - z_0} \, dz$$

### 2.2 Birinci İzomorfizma Teoremi
Her $\varphi: G \to H$ grup homomorfizması için $\ker(\varphi) \trianglelefteq G$ normal alt gruptur ve:

$$G / \ker(\varphi) \cong \operatorname{im}(\varphi)$$

```mermaid
flowchart LR
    G["Grup G"] -->|"φ (Homomorfizma)"| H["Grup H"]
    G -->|"π (Doğal İzdüşüm)"| Q["Bölüm Grubu G / ker(φ)"]
    Q -->|"φ̄ (İzomorfizma)"| Im["Görüntü im(φ) ⊆ H"]
    Im -->|"ι (Dahil Etme)"| H
```

---

## 3. Sayısal ve Sembolik Doğrulama Laboratuvarı (Python / SymPy)

Soyut teoremlerin somut örnekler üzerinde sembolik olarak doğrulanması kavrayışı derinleştirir. Aşağıdaki Python betiği, **Cauchy Rezidü Teoremi** ile $\int_{-\infty}^{\infty} \frac{dx}{x^2 + 1} = \pi$ integralini ve $S_3$ simetrik grubunun alt grup mertebelerini (**Lagrange Teoremi**) doğrular:

```python
import sympy as sp
from sympy.combinatorics.named_groups import SymmetricGroup

# 1. Karmaşık Analiz: Rezidü Teoremi ile Gerçel İntegral Doğrulaması
z = sp.Symbol('z')
f = 1 / (z**2 + 1)
poles = sp.solve(z**2 + 1, z)
upper_poles = [p for p in poles if sp.im(p) > 0]
res_sum = sum(sp.residue(f, z, p) for p in upper_poles)
integral_via_residue = sp.simplify(2 * sp.pi * sp.I * res_sum)
print(f"Üst yarı düzlem kutupları: {upper_poles}")
print(f"2πi * ΣRes = {integral_via_residue}")

# 2. Soyut Cebir: S_3 Grubu ve Lagrange Teoremi Kontrolü
S3 = SymmetricGroup(3)
order_G = S3.order()
elements = list(S3.generate())
element_orders = sorted({g.order() for g in elements})
assert all(order_G % k == 0 for k in element_orders), "Lagrange ihlali!"
print(f"|S_3| = {order_G}, eleman mertebeleri = {element_orders} (hepsi {order_G}'yı böler)")
```

---

## 4. Kanonik Ders Kitapları

- **Walter Rudin**, *Principles of Mathematical Analysis* ("Baby Rudin", McGraw-Hill) — Gerçel analizde yoğun ve özlü klasik standart.
- **David S. Dummit & Richard M. Foote**, *Abstract Algebra* (Wiley) — Grup, halka, modül ve Galois kuramında ansiklopedik temel kaynak.
- **James R. Munkres**, *Topology* (Pearson) — Genel topoloji ve cebirsel topolojiye girişin evrensel referansı.
- **Elias M. Stein & Rami Shakarchi**, *Complex Analysis* (Princeton Lectures in Analysis) — Modern karmaşık analiz yaklaşımı.
