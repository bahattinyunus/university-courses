[← Kademe](./README.md) · [📚 Bölüm](../README.md) · [🌌 UAOS Ana Sayfa](../../../readme.md)

# 🧮 Algoritma Analizi, Bellek Modeli ve Programlamanın Temel Aksiyomları

### *Bilgisayar Programcılığı · Kademe 01 Ders ve Uygulama Modülü*

> *“Algoritmalar + Veri Yapıları = Programlar.”* — **Niklaus Wirth**

---

## 🎯 Modülün Amacı

Kademe 01; programlamanın matematiksel ve donanımsal temellerini kurar: asimptotik karmaşıklık analizi, bellek hiyerarşisi (önbellek → RAM → disk), değer/referans semantiği ve bellek güvenliği ilkeleri.

---

## ⚖️ Programlamanın Temel Aksiyomları

### 1. Asimptotik Karmaşıklık (Big-O)
Bir algoritmanın çalışma süresi $T(n)$ için, yeterince büyük $n$ değerlerinde $T(n) \le c \cdot g(n)$ sağlayan pozitif $c$ ve $n_0$ varsa $T(n) \in O(g(n))$ yazılır. Örneğin ikili arama her adımda arama uzayını yarıya indirdiğinden:

$$T(n) = T\left(\frac{n}{2}\right) + O(1) \implies T(n) = O(\log_2 n)$$

### 2. Bellek Hiyerarşisi ve Yerellik İlkesi
Erişim gecikmeleri katmanlar arasında üstel olarak artar: L1 önbellek ~1 ns, RAM ~100 ns, NVMe SSD ~100 µs. Bu nedenle ardışık bellek erişimi (dizi taraması) rastgele erişime (bağlı liste) göre pratikte katbekat hızlıdır.

### 3. Sahiplik ve Bellek Güvenliği

```mermaid
flowchart LR
    SRC["Kaynak Kod"] --> COMP["Derleyici / Yorumlayıcı"]
    COMP --> STACK["Stack\n(Yerel değişkenler, çağrı çerçevesi)"]
    COMP --> HEAP["Heap\n(Dinamik nesneler)"]
    HEAP --> GC["Çöp Toplayıcı (Python/Java)\nveya Sahiplik Kuralları (Rust)"]
    GC --> SAFE["Bellek Güvenliği\n(Use-after-free / Sızıntı yok)"]
```

C dilinde manuel `malloc/free`, Python/Java'da çöp toplama (GC), Rust'ta derleme zamanında denetlenen **sahiplik ve ödünç alma** kuralları bellek yönetiminin üç temel paradigmasıdır.

---

## 🔬 Çözümlü Uygulama: Doğrusal ve İkili Arama Karşılaştırması

**Problem:** $n = 1.000.000$ elemanlı sıralı bir listede bir öğe aranacaktır. En kötü durumda kaç karşılaştırma yapılır?

1. **Doğrusal Arama:** En kötü durumda tüm elemanlar taranır: $1.000.000$ karşılaştırma.
2. **İkili Arama:** $\lceil \log_2(1.000.000) \rceil = \lceil 19.93 \rceil = 20$ karşılaştırma.
3. **Sonuç:** İkili arama yaklaşık **50.000 kat** daha az işlem yapar; ancak önkoşulu verinin sıralı olmasıdır (sıralama maliyeti $O(n \log n)$).

```python
def ikili_arama(liste, hedef):
    sol, sag, adim = 0, len(liste) - 1, 0
    while sol <= sag:
        adim += 1
        orta = (sol + sag) // 2
        if liste[orta] == hedef:
            return orta, adim
        if liste[orta] < hedef:
            sol = orta + 1
        else:
            sag = orta - 1
    return -1, adim

veri = list(range(1_000_000))
print(ikili_arama(veri, 999_999))  # (999999, 20)
```

---

## 📚 Temel Kaynaklar

- **Thomas H. Cormen vd.**, *Introduction to Algorithms (CLRS)* (MIT Press).
- **Randal E. Bryant & David R. O'Hallaron**, *Computer Systems: A Programmer's Perspective* (Pearson).
- **Steve Klabnik & Carol Nichols**, *The Rust Programming Language* (Açık Erişim).
