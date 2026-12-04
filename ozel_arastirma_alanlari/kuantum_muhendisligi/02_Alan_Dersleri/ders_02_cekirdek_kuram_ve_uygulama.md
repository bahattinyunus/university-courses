[← Kademe](./README.md) · [📚 Bölüm](../README.md) · [🌌 UAOS Ana Sayfa](../../../readme.md)

# ⚙️ Çekirdek Kuram ve Uygulama: Kuantum Kapıları, Bell Durumları ve Temel Algoritmalar

### *Kuantum Mühendisliği · Kademe 02 Ders ve Uygulama Modülü*

> *“Kuantum hesaplama, doğanın paralel genlik girişimini programlanabilir bir mühendislik aracına dönüştürme sanatıdır.”* — **Isaac Chuang**

---

## 📅 Haftalık Çekirdek Müfredat Planı (12 Hafta)

| Hafta | Ana Tema | Biçimsel Kavramlar | Laboratuvar / Teslimat |
| :--- | :--- | :--- | :--- |
| **1–2** | Evrensel Kapı Kümeleri | Clifford + $T$ kümesi, Solovay–Kitaev teoremi, CNOT ayrıştırması | 2-kübit üniter sentezi |
| **3–4** | Dolanıklık ve Bell Durumları | $\lvert \Phi^\pm \rangle, \lvert \Psi^\pm \rangle$, CHSH eşitsizliği, ışınlama (teleportation) | Kuantum ışınlama devresi |
| **5–6** | Sorgu Algoritmaları | Deutsch–Jozsa, Bernstein–Vazirani, faz geri tepmesi | Oracle devre uygulaması |
| **7–8** | Grover Arama Algoritması | Genlik büyütme, $O(\sqrt{N})$ optimal iterasyon sayısı | 4-kübit Grover arama simülasyonu |
| **9–10** | Kuantum Fourier Dönüşümü (QFT) | Faz kestirimi (QPE), kontrollü $R_k$ dönüşleri | QFT ve ters QFT modülü |
| **11–12** | Shor Çarpanlara Ayırma ve Donanım | Periyot bulma, modüler üs alma, Transmon Hamiltonyeni | Küçük $N$ için periyot bulma demosu |

---

## 📐 Biçimsel Algoritmik Modeller

### 1. Maksimal Dolanık Bell Durumu
Hadamard ve CNOT kapılarının ardışık uygulanmasıyla oluşturulan $\lvert \Phi^+ \rangle$ durumu:

$$\lvert \Phi^+ \rangle = \text{CNOT}(H \otimes I)\lvert 00 \rangle = \frac{\lvert 00 \rangle + \lvert 11 \rangle}{\sqrt{2}}$$

Bu durumda herhangi bir kübitin indirgenmiş yoğunluk matrisi $\rho_A = \text{Tr}_B(\lvert \Phi^+ \rangle\langle \Phi^+ \rvert) = \frac{1}{2}I$ olup Von Neumann entropisi $S(\rho_A) = 1\text{ bit}$ ile maksimaldir.

### 2. Kuantum Fourier Dönüşümü (QFT)
$N = 2^n$ boyutlu uzayda bir hesaplamalı taban durumuna etki eden QFT operatörü:

$$\text{QFT}\lvert x \rangle = \frac{1}{\sqrt{N}} \sum_{k=0}^{N-1} e^{2\pi i x k / N} \lvert k \rangle$$

Klasik FFT $O(n 2^n)$ işlem gerektirirken, QFT yalnızca $O(n^2)$ temel kuantum kapısı ile uygulanır ve **Kuantum Faz Kestirimi (QPE)** ile **Shor algoritmasının** çekirdeğini oluşturur.

### 3. Grover Genlik Büyütme Operatörü
$N$ elemanlı yapılandırılmamış veritabanında işaretli $w$ hedefini bulmak için Oracle ($O_w = I - 2\lvert w \rangle\langle w \rvert$) ve Difüzyon ($D = 2\lvert s \rangle\langle s \rvert - I$) operatörleri $k \approx \frac{\pi}{4}\sqrt{N}$ kez uygulanır.

---

## 🏗️ Kuantum Devre Derleme ve Yürütme Mimarisi

```mermaid
flowchart LR
    A["Algoritma (QFT / Grover / Shor)"] --> B["Soyut Kuantum Devresi"]
    B --> C["Derleyici / Transpiler (Optimizasyon)"]
    C --> D["Doğal Kapı Seti + Topoloji Eşleme (SWAP)"]
    D --> E["OpenQASM 3.0 / Darbe Çizelgesi"]
    E --> F["Simülatör (Aer) veya Fiziksel QPU"]
    F --> G["Ölçüm Histogramı ve Klasik Son-İşleme"]
```

---

## 💻 Python Laboratuvarı: NumPy ile Bell Durumu ve Grover İterasyonu Simülatörü

Aşağıdaki saf Python/NumPy betiği, harici SDK olmadan $\lvert \Phi^+ \rangle$ Bell durumunu ve 2-kübit ($N=4$) Grover aramasını durum vektörü düzeyinde doğrular:

```python
import numpy as np

# Temel tek-kübit ve iki-kübit matrisleri
I = np.eye(2, dtype=complex)
H = np.array([[1, 1], [1, -1]], dtype=complex) / np.sqrt(2)
CNOT = np.array([[1, 0, 0, 0],
                 [0, 1, 0, 0],
                 [0, 0, 0, 1],
                 [0, 0, 1, 0]], dtype=complex)

# 1) Bell Durumu |Phi+> = CNOT (H x I) |00>
ket_00 = np.array([1, 0, 0, 0], dtype=complex)
phi_plus = CNOT @ np.kron(H, I) @ ket_00
print("Bell |Phi+> olasılıkları:", np.round(np.abs(phi_plus)**2, 4))

# 2) 2-Kübit Grover Araması (Hedef |11>, 1 iterasyonda %100 başarı)
H2 = np.kron(H, H)
s = H2 @ ket_00
oracle_11 = np.diag([1, 1, 1, -1])
diffusion = 2 * np.outer(s, s.conj()) - np.eye(4)

psi_grover = diffusion @ oracle_11 @ s
print("Grover sonrası olasılıklar [00, 01, 10, 11]:", np.round(np.abs(psi_grover)**2, 4))
```

**Laboratuvar Görevi:** Yukarıdaki kodu Qiskit üzerinde 3-kübitlik ($N=8$) bir Grover devresine genişletin; 1, 2 ve 3 iterasyon sonrası hedef olasılığının sinüzoidal salınımını grafikleyin.

---

## 📚 Kanonik Ders Kitapları

- **Michael A. Nielsen & Isaac L. Chuang** — *Quantum Computation and Quantum Information* (Alan standardı "Mike & Ike").
- **John Preskill** — *Lecture Notes for Ph219/CS219: Quantum Computation* (Caltech).
- **Alexei Yu. Kitaev, Alexander H. Shen & Mikhail N. Vyalyi** — *Classical and Quantum Computation* (AMS).
- **Eleanor Rieffel & Wolfgang Polak** — *Quantum Computing: A Gentle Introduction* (MIT Press).
