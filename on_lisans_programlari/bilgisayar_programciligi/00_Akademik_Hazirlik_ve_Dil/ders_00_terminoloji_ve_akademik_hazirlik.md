[← Kademe](./README.md) · [📚 Bölüm](../README.md) · [🌌 UAOS Ana Sayfa](../../../readme.md)

# 💻 Programlama Terminolojisi, Komut Satırı ve Teknik İngilizce Hazırlığı

### *Bilgisayar Programcılığı · Kademe 00 Ders ve Uygulama Modülü*

> *“Programlar önce insanların okuması için, ancak tesadüfen makinelerin çalıştırması için yazılmalıdır.”* — **Harold Abelson**

---

## 1. Modülün Amacı ve Kapsamı

Bu hazırlık modülü; ön lisans programcılık eğitimine başlamadan önce **bilgisayar mimarisi**, **komut satırı (Linux/Bash)**, **sürüm kontrolü (Git)** ve **yazılım geliştirme terminolojisini** iki dilli olarak kazandırır. Amaç, öğrenciyi "kopyala-yapıştır" alışkanlığından, hata mesajını okuyup kök nedeni bulabilen **sistematik geliştirici disiplinine** taşımaktır.

---

## 2. Çekirdek Programlama Terminolojisi (TR / EN Sözlük)

| Türkçe Terim | İngilizce Karşılık | Sembol / Örnek | Kavramsal Açıklama |
| :--- | :--- | :--- | :--- |
| **Değişken** | Variable | `x = 42` | Bellekte adlandırılmış ve değeri değişebilen veri alanı |
| **Veri Türü** | Data Type | `int, float, str, bool` | Değerin bellekte nasıl temsil edileceğini ve hangi işlemlerin yapılabileceğini belirler |
| **Algoritma** | Algorithm | Sözde kod / Akış şeması | Bir problemi sonlu adımda çözen kesin ve sıralı talimat dizisi |
| **Zaman Karmaşıklığı** | Time Complexity | $O(n), O(n \log n)$ | Girdi büyüdükçe çalışma süresinin asimptotik büyüme hızı |
| **Yığın / Öbek Bellek** | Stack / Heap | `call stack`, `malloc` | Fonksiyon çağrı çerçeveleri ile dinamik ayrılan bellek bölgeleri |
| **Derleyici / Yorumlayıcı** | Compiler / Interpreter | `gcc`, `rustc`, `python` | Kaynak kodu makine koduna önceden çeviren veya satır satır yürüten araç |
| **Sürüm Kontrolü** | Version Control | `git commit / branch` | Kod değişikliklerinin geçmişini, dallanmayı ve birleştirmeyi yöneten sistem |
| **Hata Ayıklama** | Debugging | `breakpoint`, `pdb`, `gdb` | Programın beklenmeyen davranışının kök nedenini sistematik bulma |
| **Birim Testi** | Unit Test | `pytest`, `assert` | Kodun en küçük işlevsel parçasının izole doğrulanması |
| **Uygulama Programlama Arayüzü** | API | `GET /users/42` | Yazılım bileşenlerinin birbirleriyle konuştuğu sözleşmeli arayüz |
| **İlişkisel Veritabanı** | Relational Database | `SQL`, `PRIMARY KEY` | Tablolar, satırlar ve ilişkilerle yapılandırılmış veri saklama |
| **Konteyner** | Container | `Docker image` | Uygulamayı bağımlılıklarıyla birlikte taşınabilir biçimde paketleme |

---

## 3. Komut Satırı ve Kod Yazım Konvansiyonları

- **Temel Bash Komutları:** `ls`, `cd`, `pwd`, `mkdir`, `cp`, `mv`, `grep`, `find`, `chmod`, `|` (pipe) ve `>` (yönlendirme).
- **Adlandırma Standartları:** Python'da `snake_case` (PEP 8), Java/JS'de `camelCase`, sınıflarda `PascalCase`, sabitlerde `UPPER_SNAKE_CASE`.
- **Anlamlı Commit Mesajı (Conventional Commits):** `feat: kullanıcı girişi eklendi`, `fix: boş liste hatası giderildi`.

---

## 4. Teknik Dokümantasyon ve Hata Mesajı Okuma Protokolü

1. **Hata Yığınını Aşağıdan Yukarı Okuyun:** `Traceback` çıktısında en alttaki satır hatanın türünü, üstteki satırlar çağrı zincirini gösterir.
2. **Minimal Tekrar Üretimi (MRE):** Hatayı 10 satırlık en küçük koda indirgeyin; çoğu hata bu süreçte kendiliğinden çözülür.
3. **Resmi Dokümantasyon Önceliği:** Stack Overflow'dan önce dilin resmi belgelerine (`docs.python.org`, MDN) bakın.

---

## 5. Kademe 01'e Geçiş Önkoşul Kontrol Listesi

- [ ] İkilik (binary), onaltılık (hex) ve onluk sayı sistemleri arasında dönüşüm yapabiliyorum.
- [ ] Linux terminalinde dosya oluşturup düzenleyebiliyor, izinleri (`chmod 755`) yönetebiliyorum.
- [ ] Bir GitHub deposunu `clone`, `commit`, `push` ve `pull request` akışıyla yönetebiliyorum.
- [ ] Koşul, döngü ve fonksiyon içeren basit bir algoritmayı akış şemasıyla çizebiliyorum.
- [ ] İngilizce hata mesajlarını ve API belgelerini sözlük desteğiyle anlayabiliyorum.

---

## 6. Önerilen Hazırlık Kaynakları

- **Charles Petzold**, *Code: The Hidden Language of Computer Hardware and Software* — Bilgisayarın ilk ilkelerden inşası.
- **William Shotts**, *The Linux Command Line* (Açık Erişim) — Terminal ve Bash betik yazımı.
- **Scott Chacon & Ben Straub**, *Pro Git* (Açık Erişim) — Sürüm kontrolünün eksiksiz rehberi.
