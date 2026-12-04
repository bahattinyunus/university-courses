[← Kademe](./README.md) · [📚 Bölüm](../README.md) · [🌌 UAOS Ana Sayfa](../../../readme.md)

# ⚡ Çekirdek Fizik Kuramları: Elektromanyetizma, Kuantum ve İstatistiksel Mekanik

### *Fizik · Kademe 02 Ders ve Uygulama Modülü*

> *“Kuantum mekaniği derin bir hayranlık uyandırmıyorsa, henüz onu gerçekten anlamamışsınız demektir.”* — **Niels Bohr**

---

## 1. Haftalık Çekirdek Müfredat Planı

Kademe 02, modern fiziğin üç temel direğini (**Elektrodinamik**, **Kuantum Mekaniği** ve **İstatistiksel Mekanik**) 14 haftalık yoğun bir kuram + hesaplama planında birleştirir:

| Hafta | Ana Disiplin | İşlenecek Çekirdek Konular | Temel Denklem / Teorem |
| :---: | :--- | :--- | :--- |
| **1–2** | Elektromanyetizma | Elektrostatik, Gauss yasası, Laplace/Poisson denklemleri, çokkutup açılımı | $\nabla \cdot \mathbf{E} = \rho/\varepsilon_0$, Teklik Teoremi |
| **3–4** | Elektromanyetizma | Manyetostatik, Biot–Savart, Ampère–Maxwell, Faraday indüksiyonu | Maxwell Denklemleri & Poynting Teoremi |
| **5–6** | Elektromanyetizma | Elektromanyetik dalgalar, dalga kılavuzları, gecikmiş potansiyeller | Dalga Denklemi ($\Box A^\mu = \mu_0 J^\mu$) |
| **7–8** | Kuantum Mekaniği | Hilbert uzayı, Dirac bra–ket notasyonu, belirsizlik ilkesi | $\Delta x \, \Delta p \ge \hbar/2$, Schrödinger Denklemi |
| **9–10** | Kuantum Mekaniği | Harmonik salınıcı (merdiven operatörleri), hidrojen atomu, spin-1/2 | Pauli Matrisleri & Açısal Momentum Cebiri |
| **11–12** | Kuantum Mekaniği | Zamandan bağımsız pertürbasyon kuramı, WKB, saçılma kuramı | Fermi Altın Kuralı & Stark/Zeeman Etkisi |
| **13–14** | İstatistiksel Mekanik | Mikrokanonik, kanonik ve büyük kanonik topluluklar; kuantum gazları | Boltzmann, Fermi–Dirac & Bose–Einstein Dağılımları |

---

## 2. Çekirdek Denklemler ve Kuramlar Arası Bağlantı

### 2.1 Maxwell Denklemleri (Vakumda Diferansiyel Form)

$$\nabla \cdot \mathbf{E} = \frac{\rho}{\varepsilon_0}, \qquad \nabla \cdot \mathbf{B} = 0$$

$$\nabla \times \mathbf{E} = -\frac{\partial \mathbf{B}}{\partial t}, \qquad \nabla \times \mathbf{B} = \mu_0 \mathbf{J} + \mu_0 \varepsilon_0 \frac{\partial \mathbf{E}}{\partial t}$$

### 2.2 Zamana Bağlı Schrödinger Denklemi ve Kanonik Bölüşüm Fonksiyonu

$$i\hbar \frac{\partial}{\partial t}|\psi(t)\rangle = \hat{H}|\psi(t)\rangle, \qquad Z(\beta) = \operatorname{Tr}\!\left(e^{-\beta \hat{H}}\right), \qquad F = -k_B T \ln Z$$

```mermaid
flowchart LR
    M["Klasik Alanlar<br/>Maxwell Denklemleri"] -->|"Kuantizasyon"| Q["Kuantum Mekaniği<br/>Ĥ|ψ⟩ = E|ψ⟩"]
    Q -->|"Çok Parçacıklı Topluluk<br/>Z = Tr(e⁻ᵝᴴ)"| S["İstatistiksel Mekanik<br/>F = -k_B T ln Z"]
    S -->|"Makroskopik Limit<br/>N → ∞"| T["Termodinamik Yasaları<br/>dU = TdS - PdV"]
```

---

## 3. Sayısal Doğrulama Laboratuvarı: 1B Schrödinger Özdeğer Çözücüsü (Python)

Aşağıdaki Python betiği, sonlu farklar yöntemiyle 1B kuantum harmonik salınıcı ($V(x) = \frac{1}{2}x^2$, $\hbar = m = \omega = 1$ birimlerinde) için Hamiltonyen matrisini kurar ve sayısal özdeğerlerin teorik $E_n = n + \frac{1}{2}$ spektrumuyla örtüştüğünü doğrular:

```python
import numpy as np
from scipy.linalg import eigh_tridiagonal

# Uzaysal ızgara (x ∈ [-8, 8], N = 800 nokta)
N = 800
x = np.linspace(-8.0, 8.0, N)
dx = x[1] - x[0]

# Kinetik (-1/2 d^2/dx^2) + Potansiyel (1/2 x^2) üç-köşegen Hamiltonyen
V = 0.5 * x**2
diag = (1.0 / dx**2) + V
off_diag = np.full(N - 1, -0.5 / dx**2)

# İlk 5 enerji özdeğerini çöz
eigenvalues, _ = eigh_tridiagonal(diag, off_diag, select='i', select_range=(0, 4))
exact = np.arange(5) + 0.5

for n, (num, ex) in enumerate(zip(eigenvalues, exact)):
    print(f"n={n}: Sayısal E = {num:.6f} | Kuramsal = {ex:.6f} | Hata = {abs(num - ex):.2e}")
```

---

## 4. Kanonik Ders Kitapları

- **David J. Griffiths**, *Introduction to Electrodynamics* & *Introduction to Quantum Mechanics* (Cambridge University Press) — Pedagojik berraklıkta dünya standardı.
- **J. J. Sakurai & Jim Napolitano**, *Modern Quantum Mechanics* (Cambridge University Press) — Dirac formalizmi, simetriler ve saçılma kuramında ileri standart.
- **L. D. Landau & E. M. Lifshitz**, *The Classical Theory of Fields* (Vol. 2) & *Statistical Physics* (Vol. 5) — Teorik fizik derinliği için vazgeçilmez seri.
- **Mehran Kardar**, *Statistical Physics of Particles* (Cambridge University Press) — Modern istatistiksel mekanik yaklaşımı.
