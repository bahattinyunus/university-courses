[← Kademe](./README.md) · [📚 Bölüm](../README.md) · [🌌 UAOS Ana Sayfa](../../../readme.md)

# 🔐 Siber Güvenliğin Temel Aksiyomları, Sayılar Kuramı ve Kriptografi İlkeleri

### *Siber Güvenlik Mühendisliği · Kademe 01 Ders ve Uygulama Modülü*

> *“Bir şifreleme sistemi, anahtar dışındaki tüm bileşenleri kamuya açık olsa bile güvenli kalmalıdır.”* — **Auguste Kerckhoffs (1883)**

---

## 1. İlk İlkeler (First-Principles) Güvenlik Modeli

Siber güvenlik araç ezberlemek değil; **bilgi güvenliği aksiyomları (CIA + AAA)**, **Kerckhoffs İlkesi**, **sayılar kuramı** ve **hesaplamalı karmaşıklık** üzerine kurulu matematiksel bir mühendislik disiplinidir. Bir savunma mekanizmasının güvenliği, saldırganın algoritmayı bilmediği varsayımına (*security through obscurity*) değil, iyi tanımlanmış zor problemlere dayanmalıdır.

---

## 2. Kurucu Matematiksel ve Kriptografik Sütunlar

### 2.1 Bilgi-Kuramsal Gizlilik (Shannon Kusursuz Gizliliği)
Bir şifreleme şeması, şifreli metin $C$ gözlemlendiğinde düz metin $M$ hakkındaki sonsal olasılık dağılımı önsel dağılımla özdeşse kusursuz gizliliğe sahiptir:

$$\Pr[M = m \mid C = c] = \Pr[M = m] \quad \forall m \in \mathcal{M},\; \forall c \in \mathcal{C}$$

Bu koşul, anahtar uzayının en az mesaj uzayı kadar büyük olmasını ($|\mathcal{K}| \ge |\mathcal{M}|$) ve tek kullanımlık şeritte (One-Time Pad) $H(K) \ge H(M)$ şartını zorunlu kılar.

### 2.2 Sayılar Kuramı: Euler Teoremi ve RSA Temeli
$n = p \cdot q$ iki büyük asal sayının çarpımı ve $\varphi(n) = (p-1)(q-1)$ Euler totient fonksiyonu olmak üzere, $\gcd(m, n) = 1$ için:

$$m^{\varphi(n)} \equiv 1 \pmod{n}$$

$e \cdot d \equiv 1 \pmod{\varphi(n)}$ koşulunu sağlayan açık üs $e$ ve gizli üs $d$ ile ders kitaplarındaki RSA ilişkisi kurulur:

$$c \equiv m^e \pmod{n}, \qquad m \equiv c^d \equiv m^{e \cdot d} \equiv m^{1 + k\varphi(n)} \equiv m \pmod{n}$$

*(Not: Üretim sistemlerinde düz RSA yerine OAEP/PSS dolgulama ve modern olarak eliptik eğri kriptografisi — Ed25519 / X25519 — veya kuantum-sonrası ML-KEM kullanılır.)*

### 2.3 Kriptografik Özet ve Çakışma Direnci (Doğum Günü Sınırı)
$b$-bit çıktı üreten ideal bir özet fonksiyonunda ($H: \{0,1\}^* \to \{0,1\}^b$) ön-görüntü bulma maliyeti $O(2^b)$, çakışma ($H(x_1) = H(x_2),\; x_1 \neq x_2$) bulma maliyeti ise Doğum Günü Paradoksu gereği yaklaşık $O(2^{b/2})$ düzeyindedir. Bu nedenle SHA-256 ($b=256$) için çakışma güvenliği $128$ bittir.

---

## 3. Güvenlik Özellikleri ve Kriptografik İlkel Eşlemesi

```mermaid
flowchart LR
    CIA["Güvenlik Hedefleri"] --> C["Gizlilik (Confidentiality)"]
    CIA --> I["Bütünlük (Integrity)"]
    CIA --> A["Erişilebilirlik (Availability)"]
    C --> SYM["Simetrik Şifreleme (AES-GCM, ChaCha20)"]
    I --> MAC["MAC & Dijital İmza (HMAC, Ed25519)"]
    C --> KEX["Anahtar Değişimi (ECDH, ML-KEM)"]
    A --> RES["Yedeklilik, Hız Sınırlama, DDoS Savunması"]
```

---

## 4. Çözümlü Uygulama Problemi

**Problem:** Küçük örnek parametrelerle $p = 11$, $q = 13$ ve açık üs $e = 7$ seçilsin.
1. $n$ ve $\varphi(n)$ değerlerini hesaplayınız.
2. $e \cdot d \equiv 1 \pmod{\varphi(n)}$ denklemini sağlayan gizli anahtar $d$'yi bulunuz.
3. $m = 9$ mesajını şifreleyip tekrar deşifre ederek doğruluğunu gösteriniz.

**Çözüm:**
1. $n = 11 \times 13 = 143$ ve $\varphi(n) = (11 - 1)(13 - 1) = 10 \times 12 = 120$. $\gcd(7, 120) = 1$ olduğundan $e = 7$ geçerlidir.
2. Genişletilmiş Öklid Algoritması ile $7d \equiv 1 \pmod{120}$ çözülür: $7 \times 103 = 721 = 6 \times 120 + 1 \implies d = 103$.
3. **Şifreleme:** $c \equiv 9^7 \pmod{143}$. Tekrarlı kare alma ile $9^2 = 81$, $9^4 \equiv 6561 \equiv 126 \equiv -17 \pmod{143}$, $9^7 \equiv 9 \cdot 81 \cdot (-17) \equiv 729 \cdot (-17) \equiv 14 \cdot (-17) = -238 \equiv 48 \pmod{143}$.
4. **Deşifreleme:** $48^{103} \equiv 9 \pmod{143}$ elde edilerek özgün mesaj doğrulanır.

---

## 5. Temel Referans Kaynakları

1. **Jonathan Katz & Yehuda Lindell**, *Introduction to Modern Cryptography* (3rd Ed.), CRC Press, 2020.
2. **Ross Anderson**, *Security Engineering: A Guide to Building Dependable Distributed Systems* (3rd Ed.), Wiley, 2020.
3. **Christof Paar & Jan Pelzl**, *Understanding Cryptography*, Springer, 2010.
4. **Jean-Philippe Aumasson**, *Serious Cryptography* (2nd Ed.), No Starch Press, 2024.
