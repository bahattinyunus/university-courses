[← Kademe](./README.md) · [📚 Bölüm](../README.md) · [🌌 UAOS Ana Sayfa](../../../readme.md)

# ⚛️ Kuantum Mühendisliği Terminolojisi, Dirac Notasyonu ve Akademik Hazırlık

### *Kuantum Mühendisliği · Kademe 00 Ders ve Uygulama Modülü*

> *“Kuantum mekaniğinin dili lineer cebirdir; Dirac notasyonu ise bu dilin en berrak şiiridir.”* — **John Preskill**

---

## 🎯 Modül Amacı ve Kapsamı

Bu hazırlık modülü, **Kuantum Mühendisliği** öğrencisini karmaşık değerli Hilbert uzayları, Dirac bra-ket notasyonu, temel kuantum bilgi terminolojisi ve açık kaynak simülasyon araçlarıyla (Python, Qiskit, QuTiP) tanıştırır. Klasik bit/mantık sezgisinden kuantum genlik ve girişim (interference) sezgisine sağlıklı bir geçiş yapabilmek için kavramsal ve notasyonel zemin bu aşamada kurulur.

---

## 📖 Çekirdek Terminoloji Sözlüğü (TR / EN)

| Türkçe Terim | İngilizce Karşılığı | Tanım ve Fiziksel / Matematiksel İşlev |
| :--- | :--- | :--- |
| **Kübit** | Qubit (Quantum Bit) | İki düzeyli kuantum sisteminin birim vektörü: $\lvert \psi \rangle = \alpha\lvert 0 \rangle + \beta\lvert 1 \rangle$, $\lvert\alpha\rvert^2 + \lvert\beta\rvert^2 = 1$. |
| **Dirac Bra-Ket Notasyonu** | Dirac Bra-Ket Notation | Sütun vektörlerini $\lvert \psi \rangle$ (ket), bunların eşlenik devrik satır vektörlerini $\langle \psi \rvert$ (bra) ile gösteren standart yazım. |
| **Hilbert Uzayı** | Hilbert Space | İç çarpımla donatılmış tam karmaşık vektör uzayı ($\mathcal{H}$); $n$ kübit için boyutu $2^n$'dir. |
| **Süperpozisyon** | Superposition | Bir kuantum durumunun taban durumlarının karmaşık genlikli doğrusal bileşimi olarak var olabilme ilkesi. |
| **Dolanıklık** | Entanglement | Çok parçacıklı bir durumun tekil alt sistem durumlarının tensör çarpımı olarak yazılamaması ($\lvert \Psi \rangle \neq \lvert \psi_A \rangle \otimes \lvert \psi_B \rangle$). |
| **Dekoherens (Faz Bozulumu)** | Decoherence | Kuantum sistemin çevreyle istenmeyen etkileşimi sonucu faz bilgisini ve süperpozisyon niteliğini kaybetmesi. |
| **Enerji Gevşeme Süresi ($T_1$)** | Energy Relaxation Time | Uyarılmış $\lvert 1 \rangle$ durumunun temel $\lvert 0 \rangle$ durumuna sönümlenmesi için geçen karakteristik süre. |
| **Faz Korunum Süresi ($T_2$)** | Dephasing / Coherence Time | Süperpozisyon durumundaki göreli fazın korunduğu süre ($T_2 \le 2T_1$ sınırı geçerlidir). |
| **Üniter Operatör** | Unitary Operator | Kapalı kuantum sistemlerin norm koruyan tersinir evrimini temsil eden matris: $U^\dagger U = U U^\dagger = I$. |
| **Hermitik Gözlenebilir** | Hermitian Observable | Gerçek özdeğerlere sahip fiziksel ölçüm operatörü: $A = A^\dagger$. |
| **Bloch Küresi** | Bloch Sphere | Saf tek-kübit durumlarının $\mathbb{R}^3$'teki birim küre yüzeyi üzerindeki geometrik temsili. |
| **Kapı Sadakati** | Gate Fidelity | Fiziksel bir kuantum kapısının ideal üniter dönüşüme ne kadar yaklaştığını ölçen $[0, 1]$ aralığındaki metrik. |
| **Transmon Kübit** | Transmon Qubit | Josephson eklemi tabanlı, yük gürültüsüne duyarsızlaştırılmış süperiletken anharmonik osilatör kübiti. |
| **NISQ Çağı** | Noisy Intermediate-Scale Quantum | Tam hata düzeltmesiz, $50\text{–}1000$ gürültülü fiziksel kübit ölçeğindeki güncel kuantum işlemci dönemi. |

---

## 📐 Standart Notasyon ve Cebirsel Konvansiyonlar

Kuantum mühendisliği literatüründe ve devre tasarımında tutarlılık için aşağıdaki kurallar geçerlidir:

1. **Hesaplamalı Taban (Computational Basis):**
   $$\lvert 0 \rangle = \begin{pmatrix} 1 \\ 0 \end{pmatrix}, \quad \lvert 1 \rangle = \begin{pmatrix} 0 \\ 1 \end{pmatrix}, \quad \lvert + \rangle = \frac{\lvert 0 \rangle + \lvert 1 \rangle}{\sqrt{2}}, \quad \lvert - \rangle = \frac{\lvert 0 \rangle - \lvert 1 \rangle}{\sqrt{2}}$$
2. **İç Çarpım ve Dış Çarpım:**
   - İç çarpım (skaler): $\langle \phi \mid \psi \rangle = \sum_i \phi_i^* \psi_i \in \mathbb{C}$.
   - Dış çarpım (operatör / projektör): $\lvert \psi \rangle\langle \phi \rvert$.
3. **Tensör Çarpımı Kısaltması:** Çoklu kübit durumlarında $\lvert 0 \rangle \otimes \lvert 1 \rangle \equiv \lvert 01 \rangle$ yazılır.
4. **Pauli Matrisleri:** $I, X (\sigma_x), Y (\sigma_y), Z (\sigma_z)$ tek-kübit operatör uzayının ortogonal tabanını oluşturur; $X^2 = Y^2 = Z^2 = I$.
5. **Devre Okuma Yönü:** Kuantum devreleri soldan sağa zaman akışıyla okunur; ancak matris çarpımı sağdan sola uygulanır ($U_2 U_1 \lvert \psi \rangle$).

---

## ✅ Önkoşul ve Laboratuvar Hazırlık Kontrol Listesi

Kademe 01'e geçmeden önce aşağıdaki matematiksel ve yazılımsal hazırlıkların tamamlanması beklenir:

- [ ] **Lineer Cebir Temeli:** Karmaşık sayılar, Euler formülü ($e^{i\theta} = \cos\theta + i\sin\theta$), matris özdeğer/özvektör hesabı ve eşlenik devrik ($A^\dagger$) işlemleri akıcı biçimde yapılabiliyor.
- [ ] **Olasılık Temeli:** Ayrık olasılık dağılımları, beklenen değer ve varyans kavramları tazelendi.
- [ ] **Python & Kuantum SDK Ortamı:** Python 3.10+, `numpy`, `scipy`, `qiskit`, `qiskit-aer` ve `matplotlib` izole bir sanal ortamda (`venv` veya `conda`) kuruldu.
- [ ] **İlk Devre Doğrulaması:** Qiskit üzerinde Hadamard ($H$) + ölçüm devresi kurularak $1024$ atışta (shots) yaklaşık $\%50$ `0` / $\%50$ `1` dağılımı gözlemlendi.
- [ ] **Kriyojenik ve RF Güvenlik Farkındalığı:** Seyreltme buzdolabı (10 mK), sıvı helyum/azot ve mikrodalga (4–8 GHz) laboratuvar güvenlik kuralları incelendi.
