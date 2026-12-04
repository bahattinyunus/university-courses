[← Kademe](./README.md) · [📚 Bölüm](../README.md) · [🌌 UAOS Ana Sayfa](../../../readme.md)

# 📐 Kuantum Mekaniğinin Postulatları, Bloch Küresi ve Üniter Evrim

### *Kuantum Mühendisliği · Kademe 01 Ders ve Uygulama Modülü*

> *“Kuantum mekaniği anlaşılmaz değildir; yalnızca klasik dünyanın alışkanlıklarını bırakıp Hilbert uzayının geometrisine güvenmeyi gerektirir.”* — **Leonard Susskind**

---

## 🎯 Modül Amacı

Bu modül, kuantum mühendisliğinin dört temel fiziksel postulatını eksiksiz matematiksel biçimselliğiyle sunar. Saf durum vektörleri, Bloch küresi geometrisi, üniter zaman evrimi (Schrödinger denklemi), Born ölçüm kuralı ve açık/karışık sistemler için yoğunluk matrisi formalizmi bu kademenin çekirdeğini oluşturur.

---

## 🏛️ Kuantum Mekaniğinin Dört Çekirdek Postulatı

### Postulat 1 — Durum Uzayı (Hilbert Uzayı)
İzole her fiziksel sisteme bir karmaşık Hilbert uzayı $\mathcal{H}$ eşlenir. Sistemin herhangi bir andaki durumu, birim norma sahip bir durum vektörü $\lvert \psi \rangle \in \mathcal{H}$ ile tam olarak tanımlanır ($\langle \psi \mid \psi \rangle = 1$). Tek bir kübit, küresel koordinatlarla **Bloch küresi** üzerinde parametrelenir:

$$\lvert \psi \rangle = \cos\left(\frac{\theta}{2}\right)\lvert 0 \rangle + e^{i\phi}\sin\left(\frac{\theta}{2}\right)\lvert 1 \rangle, \quad \theta \in [0, \pi],\; \phi \in [0, 2\pi)$$

Burada küresel faz $e^{i\gamma}$ gözlemlenebilir fiziksel fark yaratmaz; yalnızca göreli faz $e^{i\phi}$ girişim sonuçlarını belirler.

### Postulat 2 — Üniter Zaman Evrimi
Kapalı bir kuantum sistemin zaman evrimi, zamandan bağımsız bir Hamiltonyen $H = H^\dagger$ altında Schrödinger denklemiyle yönetilir:

$$i\hbar \frac{d}{dt}\lvert \psi(t) \rangle = H \lvert \psi(t) \rangle \implies \lvert \psi(t) \rangle = U(t)\lvert \psi(0) \rangle, \quad U(t) = e^{-iHt/\hbar}$$

$U(t)$ üniterdir ($U^\dagger U = I$); dolayısıyla olasılık toplamı zaman boyunca korunur ve tüm kuantum mantık kapıları fiziksel olarak tersinirdir.

### Postulat 3 — Kuantum Ölçümü ve Born Kuralı
Bir ölçüm, $\sum_m M_m^\dagger M_m = I$ tamlık bağıntısını sağlayan $\{M_m\}$ ölçüm operatörleri kümesiyle tanımlanır. Sistem $\lvert \psi \rangle$ durumundayken $m$ sonucunun elde edilme olasılığı (**Born Kuralı**) ve ölçüm sonrası çöken durum:

$$p(m) = \langle \psi \rvert M_m^\dagger M_m \lvert \psi \rangle, \qquad \lvert \psi_{\text{son}} \rangle = \frac{M_m \lvert \psi \rangle}{\sqrt{p(m)}}$$

### Postulat 4 — Bileşik Sistemler ve Yoğunluk Matrisi
İki alt sistemin birleşik durum uzayı tensör çarpımıdır: $\mathcal{H}_{AB} = \mathcal{H}_A \otimes \mathcal{H}_B$. Çevreyle etkileşen veya klasik olasılık dağılımı içeren karışık durumlar için **yoğunluk matrisi** kullanılır:

$$\rho = \sum_k p_k \lvert \psi_k \rangle\langle \psi_k \rvert, \quad \text{Tr}(\rho) = 1, \quad \rho = \rho^\dagger, \quad \text{Tr}(\rho^2) \le 1$$

Saf durumlar için $\text{Tr}(\rho^2) = 1$, tamamen karışık (maksimal entropili) durumlar için $\text{Tr}(\rho^2) = 1/d$ olur.

---

## 🧭 Tek Kübit Evrim ve Ölçüm Akışı

```mermaid
flowchart LR
    A["Başlangıç Durumu |0⟩"] --> B["Üniter Kapı U = exp(-iHt/ħ)"]
    B --> C["Süperpozisyon |ψ⟩ (Bloch Küresi)"]
    C --> D["Gürültü / Dekoherens Kanalı (T1, T2)"]
    D --> E["Yoğunluk Matrisi ρ"]
    E --> F["Projektif Ölçüm (Born Kuralı)"]
    F --> G["Klasik Bit Çıktısı {0, 1}"]
```

---

## 🧮 Çözümlü Uygulama Örneği: Hadamard ve Faz Kapısı Girişimi

**Problem:** $\lvert 0 \rangle$ durumundaki bir kübite sırasıyla $H$, $Z$ ve tekrar $H$ kapıları uygulanıyor. Son durum nedir ve $\lvert 1 \rangle$ ölçme olasılığı kaçtır?

**Çözüm:**
1. İlk Hadamard kapısı ($H = \frac{1}{\sqrt{2}}\begin{pmatrix} 1 & 1 \\ 1 & -1 \end{pmatrix}$):
   $$H\lvert 0 \rangle = \frac{\lvert 0 \rangle + \lvert 1 \rangle}{\sqrt{2}} = \lvert + \rangle$$
2. Pauli-$Z$ faz çevirme kapısı ($Z\lvert 0 \rangle = \lvert 0 \rangle,\; Z\lvert 1 \rangle = -\lvert 1 \rangle$):
   $$Z\lvert + \rangle = \frac{\lvert 0 \rangle - \lvert 1 \rangle}{\sqrt{2}} = \lvert - \rangle$$
3. İkinci Hadamard kapısı (yapıcı/yıkıcı girişim):
   $$H\lvert - \rangle = \frac{1}{\sqrt{2}}\left(\frac{\lvert 0 \rangle + \lvert 1 \rangle}{\sqrt{2}} - \frac{\lvert 0 \rangle - \lvert 1 \rangle}{\sqrt{2}}\right) = \lvert 1 \rangle$$
4. **Born Kuralı:** $p(1) = \lvert\langle 1 \mid 1 \rangle\rvert^2 = 1$. Bu özdeşlik ($HZH = X$), kuantum algoritmalarındaki faz geri tepmesi (phase kickback) mekanizmasının temelidir.

---

## 📚 Temel Kaynaklar

1. **Michael A. Nielsen & Isaac L. Chuang** — *Quantum Computation and Quantum Information*, Bölüm 2 (Cambridge University Press, 2010).
2. **J. J. Sakurai & Jim Napolitano** — *Modern Quantum Mechanics* (Cambridge University Press, 2020).
3. **David J. Griffiths & Darrell F. Schroeter** — *Introduction to Quantum Mechanics* (Cambridge University Press, 2018).
4. **Phillip Kaye, Raymond Laflamme & Michele Mosca** — *An Introduction to Quantum Computing* (Oxford University Press, 2007).
