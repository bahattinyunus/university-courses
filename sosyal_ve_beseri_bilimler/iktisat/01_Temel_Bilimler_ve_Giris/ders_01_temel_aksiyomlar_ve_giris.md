[← Kademe](./README.md) · [📚 Bölüm](../README.md) · [🌌 UAOS Ana Sayfa](../../../readme.md)

# ⚖️ İktisadın Temel Aksiyomları: Rasyonel Seçim, Fayda Maksimizasyonu ve Piyasa Dengesi

### *İktisat · Kademe 01 Ders ve Uygulama Modülü*

> *“Bireyler teşviklere tepki verir; gerisi ayrıntıdır.”* — **Steven Landsburg**

---

## 🎯 Modül Hedefi

Bu modül, modern iktisat teorisinin mikro temellerini ilk ilkelerden (*first principles*) türetir. Rasyonel tercih aksiyomları, bütçe kısıtı altında fayda maksimizasyonu, firma kâr maksimizasyonu ve rekabetçi piyasa dengesi (arz-talep) analitik ve geometrik olarak inşa edilir.

---

## 📐 Rasyonel Tercih Aksiyomları ve Tüketici Optimizasyonu

Tüketim kümesi $X \subseteq \mathbb{R}_+^n$ üzerinde tanımlı bir tercih bağıntısının ($\succeq$, "en az onun kadar tercih edilir") **rasyonel** sayılması için iki temel aksiyom gerekir:

1. **Tamlık (Completeness):** Her $x, y \in X$ için ya $x \succeq y$ ya da $y \succeq x$ (veya her ikisi) geçerlidir.
2. **Geçişlilik (Transitivity):** Her $x, y, z \in X$ için $x \succeq y$ ve $y \succeq z$ ise $x \succeq z$ sağlanır.
3. **Süreklilik ve Monotonluk (Debreu Temsil Teoremi):** Bu ek koşullar altında tercihler sürekli bir fayda fonksiyonu $U: \mathbb{R}_+^n \to \mathbb{R}$ ile temsil edilebilir.

### Kısıtlı Fayda Maksimizasyonu (Lagrange Yöntemi)
İki mallı $(x_1, x_2)$ bir ekonomide fiyatları $(p_1, p_2)$ ve geliri $M$ olan rasyonel tüketicinin problemi:

$$\max_{x_1, x_2 \ge 0} U(x_1, x_2) \quad \text{kısıt:} \quad p_1 x_1 + p_2 x_2 \le M$$

Lagrange fonksiyonu $\mathcal{L}(x_1, x_2, \lambda) = U(x_1, x_2) + \lambda(M - p_1 x_1 - p_2 x_2)$ için birinci dereceden koşullar (FOC):

$$MRS_{1,2} = \frac{\partial U / \partial x_1}{\partial U / \partial x_2} = \frac{MU_1}{MU_2} = \frac{p_1}{p_2}$$

Bu denge koşulu, **Marjinal İkame Oranının ($MRS$)** göreli fiyat oranına eşitlendiği noktada tüketicinin harcanan son liranın marjinal faydasını tüm mallar arasında eşitlediğini gösterir ($\frac{MU_1}{p_1} = \frac{MU_2}{p_2} = \lambda$).

---

## 🗺️ Mikroiktisadi Karar ve Piyasa Dengesi Akışı

```mermaid
flowchart TD
    A["Kıtlık ve Tercih Aksiyomları<br/>(Tamlık + Geçişlilik)"] --> B["Tüketici Optimizasyonu<br/>(MRS = p1 / p2)"]
    A --> C["Üretici Optimizasyonu<br/>(MRTS = w / r, P = MC)"]
    B --> D["Marshallgil Talep Eğrisi<br/>Q_d(P)"]
    C --> E["Rekabetçi Arz Eğrisi<br/>Q_s(P)"]
    D --> F{"Piyasa Takası<br/>Q_d(P*) = Q_s(P*)"}
    E --> F
    F --> G["Rekabetçi Denge (P*, Q*)<br/>Toplam Refah Maksimizasyonu"]
```

---

## 🔬 Çözümlü Türetim: Cobb-Douglas Fayda Fonksiyonu ve Piyasa Dengesi

**Problem:** Tüketicinin fayda fonksiyonu $U(x_1, x_2) = x_1^{\alpha} x_2^{1-\alpha}$ ($0 < \alpha < 1$), fiyatları $p_1, p_2$ ve geliri $M$ olsun. Marshallgil talep fonksiyonlarını türetin.

1. **Marjinal Faydalar ve $MRS$:**
   $$MU_1 = \alpha x_1^{\alpha - 1} x_2^{1-\alpha}, \quad MU_2 = (1-\alpha) x_1^{\alpha} x_2^{-\alpha}$$
   $$MRS_{1,2} = \frac{MU_1}{MU_2} = \frac{\alpha}{1-\alpha} \cdot \frac{x_2}{x_1} = \frac{p_1}{p_2} \implies p_2 x_2 = \frac{1-\alpha}{\alpha} p_1 x_1$$
2. **Bütçe Kısıtına Yerleştirme:**
   $$p_1 x_1 + \frac{1-\alpha}{\alpha} p_1 x_1 = M \implies \frac{1}{\alpha} p_1 x_1 = M$$
3. **Optimal Talep Fonksiyonları:**
   $$x_1^*(p_1, M) = \frac{\alpha M}{p_1}, \qquad x_2^*(p_2, M) = \frac{(1-\alpha) M}{p_2}$$

**İktisadi Yorum:** Cobb-Douglas tercihlerinde tüketici, fiyatlardan bağımsız olarak gelirinin sabit $\alpha$ oranını birinci mala, $1-\alpha$ oranını ikinci mala harcar; dolayısıyla kendi fiyat esnekliği daima $\varepsilon_{11} = -1$ (birim esnek) olur.

---

## 📚 Temel Kaynaklar

1. **N. Gregory Mankiw**, *Principles of Economics* — Mikro ve makro iktisadın sezgisel on ilkesi.
2. **Hal R. Varian**, *Intermediate Microeconomics: A Modern Approach* — Matematiksel tüketici, üretici ve piyasa dengesi analizi.
3. **Alpha C. Chiang & Kevin Wainwright**, *Fundamental Methods of Mathematical Economics* — İktisadi optimizasyon ve karşılaştırmalı statik.
4. **Daron Acemoglu, David Laibson & John List**, *Economics* — Modern ampirik örneklerle iktisada giriş.
5. **Mahfi Eğilmez**, *Mikroekonomi & Makroekonomi* — Türkiye ekonomisi bağlamında temel kavramsal başvuru.
