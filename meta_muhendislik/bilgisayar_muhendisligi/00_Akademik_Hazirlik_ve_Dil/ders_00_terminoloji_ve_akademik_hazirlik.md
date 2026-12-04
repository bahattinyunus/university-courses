[← Kademe](./README.md) · [📚 Bölüm](../README.md) · [🌌 UAOS Ana Sayfa](../../../readme.md)

# 🌐 Bilgisayar Mühendisliği Terminolojisi ve Akademik Hazırlık Modülü
### *Bilgisayar Mühendisliği · Kademe 00 Ders ve Uygulama Modülü*

> *“Bilgisayar bilimindeki her problem, bir başka soyutlama katmanı eklenerek çözülebilir; gereğinden fazla soyutlama katmanı problemi hariç.”* — **David Wheeler**

Bu modül, **Bilgisayar Mühendisliği** lisans ve ileri araştırma müfredatına giriş yapan öğrencinin teknik İngilizce literatürü akıcı biçimde okuyabilmesi, matematiksel-algoritmik notasyonlara hâkim olması ve tekrarlanabilir (reproducible) bir sistem geliştirme ortamı kurabilmesi için tasarlanmıştır.

---

## 1. Çekirdek TR / EN Terminoloji Sözlüğü

| Türkçe Terim | İngilizce Karşılık | Epistemik ve Teknik Tanım |
| :--- | :--- | :--- |
| **Soyutlama Katmanı** | Abstraction Layer | Donanım veya yazılım karmaşıklığını gizleyerek alt sistemleri standart arayüzlerle sunan mimari katman. |
| **Komut Kümesi Mimarisi** | Instruction Set Architecture (ISA) | Yazılım ile donanım arasındaki resmi sözleşme; yazmaçlar, adresleme modları ve makine komutları kümesi. |
| **Asimptotik Karmaşıklık** | Asymptotic Complexity | Girdi boyutu $n \to \infty$ iken bir algoritmanın zaman veya bellek tüketiminin büyüme hızı. |
| **Sanal Bellek** | Virtual Memory | Fiziksel RAM'i sayfalama (paging) yoluyla yalıtarak her sürece kesintisiz adres uzayı sunan çekirdek mekanizması. |
| **Eşzamanlılık** | Concurrency | Birden fazla hesaplama akışının çakışan zaman aralıklarında mantıksal olarak birlikte ilerlemesi. |
| **Paralellik** | Parallelism | Çoklu işlemci çekirdeği veya SIMD birimleri üzerinde birden fazla görevin fiziksel olarak aynı anda yürütülmesi. |
| **Yarış Koşulu** | Race Condition | Paylaşılan duruma eşzamanlı erişimlerin yürütme sırasına bağlı olarak deterministik olmayan hatalar üretmesi. |
| **Kilitlenme** | Deadlock | İki veya daha fazla sürecin birbirlerinin tuttuğu kaynakları döngüsel olarak bekleyip sonsuza dek bloke olması. |
| **Boru Hattı** | Pipeline | Komut getirme, çözme ve yürütme aşamalarının çakıştırılarak saat çevrimi başına verimin (throughput) artırılması. |
| **Önbellek Yerelliği** | Cache Locality | Programların yakın zamanda erişilen (zamansal) veya komşu adreslerdeki (uzamsal) verilere yeniden erişme eğilimi. |
| **Bağlam Değiştirme** | Context Switch | İşletim sisteminin bir sürecin yazmaç ve yığın durumunu kaydedip başka bir süreci işlemciye yüklemesi. |
| **Tutarlılık Modeli** | Consistency Model | Çok çekirdekli bellek veya dağıtık sistemlerde okuma/yazma işlemlerinin gözlemlenebilir sıralama kuralları. |
| **Determinizm** | Determinism | Aynı girdi ve başlangıç durumu için bir sistemin her çalıştırmada özdeş çıktı üretmesi özelliği. |
| **Durum Makinesi** | State Machine | Sonlu sayıda durum, girdi alfabesi ve geçiş fonksiyonuyla sistem davranışını modelleyen matematiksel yapı. |

---

## 2. Notasyonel ve Biçimsel Konvansiyonlar

Bilgisayar mühendisliği literatüründe (CLRS, Patterson & Hennessy, SOSP/OSDI bildirileri) aşağıdaki notasyon standartları benimsenir:

- **Asimptotik Sınırlar:** Üst sınır için $\mathcal{O}(f(n))$, alt sınır için $\Omega(f(n))$, sıkı sınır için $\Theta(f(n))$ kullanılır. Logaritma tabanı açıkça belirtilmedikçe $\log n \equiv \log_2 n$ kabul edilir.
- **Sayı Sistemleri ve Bit İşlemleri:** İkilik taban `0b1010`, onaltılık taban `0xDEADBEEF` biçiminde yazılır. Bit düzeyinde VE (`&`), VEYA (`|`), XOR (`^`), sola/sağa kaydırma (`<<`, `>>`) operatörleri C/RISC-V konvansiyonunu izler.
- **Bellek ve Birim Ayrımı:** SI onluk birimleri (`KB` = $10^3$, `MB` = $10^6$) ile IEC ikilik birimleri (`KiB` = $2^{10}$, `MiB` = $2^{20}$, `GiB` = $2^{30}$) bellek mimarisi hesaplarında kesin biçimde ayrılır.
- **Sözde Kod (Pseudocode) Disiplini:** Diziler kuramsal metinlerde 1-tabanlı, sistem uygulamalarında 0-tabanlı indekslenir; her algoritmada başlangıç koşulu (precondition) ve döngü değişmezi (loop invariant) açıkça belirtilir.

---

## 3. Teknik Literatür Okuma Stratejisi (Üç Geçişli Yöntem)

S. Keshav'ın *How to Read a Paper* metodolojisi, bilgisayar mühendisliği makaleleri ve RFC dokümanları için üç aşamalı olarak uygulanır:

1. **Birinci Geçiş (5–10 dk — Kuşbakışı):** Başlık, özet (abstract), giriş, bölüm başlıkları ve sonuç okunur. Amaç *5C* sorularını yanıtlamaktır: Kategori (Category), Bağlam (Context), Doğruluk (Correctness), Katkı (Contributions) ve Açıklık (Clarity).
2. **İkinci Geçiş (30–60 dk — Yapısal Kavrama):** Şekiller, mimari diyagramlar ve başarım (benchmark) grafikleri dikkatle incelenir; ana teoremlerin ispatları atlanarak kenar notları alınır ve bilinmeyen atıflar işaretlenir.
3. **Üçüncü Geçiş (2–4 saat — Sanal Yeniden İnşa):** Yazarların varsayımları sorgulanır, sistemin kritik bileşenleri veya algoritmaları zihinde ya da küçük bir prototip üzerinde yeniden kurulur; gizli darboğazlar ve tehdit modelleri (threat model) tespit edilir.

---

## 4. Kademe 00 Önkoşul ve Ortam Hazırlık Kontrol Listesi

- [ ] **Linux / POSIX Kabuk Yetkinliği:** `bash`/`zsh` üzerinde borulama (`|`), yönlendirme (`>`, `2>&1`), `grep`, `awk`, `sed`, `find`, `chmod` ve süreç yönetimi (`ps`, `top`, `kill`) komutlarını akıcı kullanabilme.
- [ ] **Sürüm Kontrolü (Git):** `init`, `branch`, `rebase`, `bisect`, `cherry-pick` ve anlamlı commit geçmişi (Conventional Commits) oluşturma.
- [ ] **Derleme ve Hata Ayıklama Araç Zinciri:** `gcc`/`clang`, `make`/`cmake`, `gdb` ve `valgrind` (veya AddressSanitizer) kurulumunu yapıp basit bir C programını derleyip adım adım izleme.
- [ ] **Akademik Yazım (LaTeX & Markdown):** Matematiksel denklemler, algoritmik sözde kod blokları ve BibTeX kaynakçası içeren derlenebilir bir teknik rapor şablonu hazırlama.
- [ ] **Teknik İngilizce Okuma Rutini:** Haftada en az bir RFC (ör. RFC 793 / RFC 9293 TCP) veya klasik sistem makalesini İngilizce orijinalinden özetleyebilme.
