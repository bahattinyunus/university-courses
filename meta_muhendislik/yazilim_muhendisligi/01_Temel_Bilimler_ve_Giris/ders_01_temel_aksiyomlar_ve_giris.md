[← Kademe](./README.md) · [📚 Bölüm](../README.md) · [🌌 UAOS Ana Sayfa](../../../readme.md)

# 🧱 Yazılım Mühendisliğinin Temel Aksiyomları ve İlk İlkeler Girişi
### *Yazılım Mühendisliği · Kademe 01 Ders ve Uygulama Modülü*

> *“Özsel karmaşıklığı (essential complexity) ortadan kaldıracak gümüş bir kurşun yoktur; mühendislik, arızi karmaşıklığı (accidental complexity) sistematik biçimde azaltma sanatıdır.”* — **Frederick P. Brooks Jr.**

Bu modül, **Yazılım Mühendisliği** disiplininin kuramsal ve ilk-ilkeler temellerini ortaya koyar: Hoare mantığı ile program doğruluğu, sonlu durum makineleriyle davranış modelleme, Brooks ve Conway yasalarıyla sosyo-teknik karmaşıklık ve güvenilirlik matematiği.

---

## 1. İlk İlkeler ve Temel Aksiyomlar

1. **Özsel ve Arızi Karmaşıklık Ayrımı (Brooks Aksiyomu):** Bir yazılım sisteminin toplam karmaşıklığı, problemin doğasından gelen *özsel karmaşıklık* ile araçlar, diller ve kötü soyutlamalardan kaynaklanan *arızi karmaşıklığın* toplamıdır.
2. **Hoare Doğruluk Aksiyomu:** Bir $C$ komutunun $P$ önkoşulu altında başlayıp sonlandığında $Q$ sonkoşulunu sağladığı kısmi doğruluk $\{P\}\; C \;\{Q\}$ biçiminde ifade edilir. Sıralı bileşim kuralı:
   $$\frac{\{P\}\; C_1 \;\{R\} \qquad \{R\}\; C_2 \;\{Q\}}{\{P\}\; C_1 ; C_2 \;\{Q\}}$$
3. **Conway Yasası (Sosyo-Teknik Eşyapılılık):** Sistem tasarlayan her organizasyon, kaçınılmaz olarak kendi iletişim yapısının bir kopyası olan mimariler üretir; bu nedenle takım topolojisi mimari bir karar değişkenidir.
4. **Seri ve Paralel Bileşen Güvenilirliği:** Bağımsız çalışan $n$ bileşenin her birinin güvenilirliği $R_i \in [0,1]$ ise:
   $$R_{\text{seri}} = \prod_{i=1}^{n} R_i, \qquad R_{\text{paralel}} = 1 - \prod_{i=1}^{n} (1 - R_i)$$
5. **Döngüsel Karmaşıklık (McCabe Metriği):** Bir kontrol akış çizgesinde $E$ kenar, $N$ düğüm ve $P$ bağlı bileşen olmak üzere doğrusal olarak bağımsız yol sayısı:
   $$M = E - N + 2P$$

---

## 2. Yazılım Yaşam Döngüsü ve Doğrulama Kavram Diyagramı

```mermaid
flowchart TD
    A["Paydaş İhtiyaçları & Alan Modeli"] --> B["Biçimsel Spesifikasyon (Ön/Son Koşullar & Değişmezler)"]
    B --> C["Mimari Tasarım (Sınırlı Bağlamlar & Arayüz Sözleşmeleri)"]
    C --> D["Uygulama (Temiz Kod & Tip Güvenliği)"]
    D --> E["Çok Katmanlı Doğrulama (Birim, Özellik Tabanlı, Sözleşme Testi)"]
    E --> F["Üretim Telemetrisi & Evrimsel Geri Bildirim"]
    F -.->|Sürekli İyileştirme| B
```

---

## 3. Çözümlü Temel Problem: Güvenilirlik ve Erişilebilirlik Hesabı

**Problem:** Bir e-ticaret ödeme akışı, birbirine seri bağlı 3 mikroservisten (Kimlik Doğrulama, Bakiye Kontrolü, Ödeme Ağ Geçidi) oluşmaktadır. Her servisin yıllık tekil erişilebilirliği $\%99.9$ ($R = 0.999$) düzeyindedir.
1. Tekil kurulumda bu seri akışın bileşik erişilebilirliği ($R_{\text{seri}}$) ve yıllık beklenen kesinti süresi (dakika cinsinden, 1 yıl = $525\,600$ dk) nedir?
2. En kritik bileşen olan Ödeme Ağ Geçidi aktif-aktif yedekli (2 paralel örnek) hale getirilirse yeni bileşik erişilebilirlik ne olur?

**Çözüm:**
1. Seri bağlı 3 servisin bileşik erişilebilirliği:
   $$R_{\text{seri}} = 0.999^3 \approx 0.997003 \quad (\%99.7003)$$
   Yıllık beklenen kesinti süresi:
   $$D_{\text{seri}} = (1 - 0.997003) \times 525\,600 \approx 1\,575.2 \text{ dakika } (\approx 26.25 \text{ saat})$$
2. Ödeme Ağ Geçidi 2 paralel bağımsız örnekle yedeklendiğinde bu katmanın erişilebilirliği:
   $$R_{\text{geçit}} = 1 - (1 - 0.999)^2 = 1 - 10^{-6} = 0.999999$$
   Yeni seri bileşik erişilebilirlik:
   $$R_{\text{yeni}} = 0.999 \times 0.999 \times 0.999999 \approx 0.998000 \quad (\%99.80)$$
   Kesinti süresi yaklaşık $1\,051$ dakikaya düşmüştür; ancak diğer iki seri servis hâlâ baskın darboğazdır.

---

## 4. Çekirdek Başvuru Kaynakları

- **Frederick P. Brooks Jr.** — *The Mythical Man-Month*: Yazılım projelerinde karmaşıklık, iletişim maliyeti ve kavramsal bütünlük.
- **Michael Sipser** — *Introduction to the Theory of Computation*: Sonlu otomatlar, düzenli diller ve karar verilebilirlik temelleri.
- **Ian Sommerville** — *Software Engineering*: Gereksinim analizi, sistem modelleme ve güvenilirlik mühendisliği.
- **Robert C. Martin** — *Clean Architecture*: Bağımlılık kuralı, SOLID ilkeleri ve bileşen sınırları.
