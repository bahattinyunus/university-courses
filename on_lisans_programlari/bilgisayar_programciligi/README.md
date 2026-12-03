[← Fakülte Ana Sayfası](../README.md) · [🌌 UAOS Ana Sayfa](../../readme.md) · [🗂️ Müfredat İndeksi](../../SUMMARY.md)

# ⌨️ Bilgisayar Programcılığı

> *“Kötü programcılar kod hakkında endişelenir. İyi programcılar ise veri yapıları ve aralarındaki ilişkiler hakkında endişelenir.”* — **Linus Torvalds**

**Bilgisayar Programcılığı**, soyut problem tanımlarını hızlı, güvenilir, bakımı kolay ve üretime hazır yazılım ürünlerine dönüştüren uygulamalı mühendislik ve zanaat disiplinidir. UAOS çatısı altında bu ön lisans programı; yüksek düzeyli web/veritabanı uygulama geliştirmeden düşük seviyeli bellek güvenliğine, donanım uyumlu veri odaklı tasarımdan modern DevOps otomasyonuna uzanan pratik ve derin teknik omurgayı temsil eder.

---

## 🏛️ Epistemik Çekirdek ve Uygulama İlkeleri

- **Mekanik Sempati (Mechanical Sympathy):** Yazılan her kodun CPU önbellek çizgileri, dallanma öngörüsü ve bellek tahsisi üzerindeki fiziksel etkisini bilerek tasarlamak.
- **Sıfır Maliyetli Bellek Güvenliği:** Derleme zamanı sahiplik (ownership) ve yaşam süresi kurallarıyla veri yarışlarını ve bellek sızıntılarını üretim öncesinde engellemek.
- **Uçtan Uca Üretim Disiplini:** Kaynak kodun yalnızca çalışmasını değil; sürüm kontrolü, otomatik test, konteynerizasyon ve gözlemlenebilirlik ile sürdürülebilir olmasını sağlamak.

---

## 📂 7 Katmanlı Çekirdek Müfredat Mimarisi

| Katman | Çekirdek Konular | Hedeflenen Yetkinlik | Çıktı / Teslimat |
| :--- | :--- | :--- | :--- |
| [00 — Akademik Hazırlık ve Dil](00_Akademik_Hazirlik_ve_Dil/) | Teknik dokümantasyon okuma, Linux CLI, Git/GitHub iş akışı, VS Code/Neovim | Komut satırında akıcı çalışma ve sürüm kontrolüyle takım iş birliği | Git iş akışı & geliştirici ortamı kurulumu |
| [01 — Temel Bilimler ve Giriş](01_Temel_Bilimler_ve_Giris/) | Algoritmalar ve Akış Şemaları, Ayrık Mantık, C ve Python ile Programlama | Temel veri tipleri, bellek adresleme ve yapısal problem çözme | C CLI aracı & Python otomasyon betiği |
| [02 — Alan Dersleri](02_Alan_Dersleri/) | Veri Yapıları, Nesne Yönelimli Programlama, SQL/PostgreSQL, Web (REST/HTTP) | İlişkisel şema normalizasyonu, API tasarımı ve temiz kod mimarisi | Tam yığın (Full-Stack) CRUD web uygulaması |
| [03 — Seçmeli ve İleri Uygulama](03_Secmeli_ve_Ileri_Uygulama/) | Rust Sistem Programlama, Eşzamanlılık, Docker/Konteynerler, Mobil/Arayüz | Güvenli çok iş parçacıklı servisler ve konteynerize dağıtım | Dockerize yüksek performanslı API servisi |
| [04 — Araştırma ve Bitirme](04_Arastirma_ve_Bitirme/) | Afin Tip Sistemleri, Kilitsiz Eşzamanlılık, Önbellek Hizalaması, `io_uring` | Bellek güvenliği ve donanım uyumlu düşük gecikmeli mimari geliştirme | Sistem programlama projesi & araştırma monografı |
| [05 — Lisansüstü ve Akademik Kariyer](05_Lisansustu_ve_Akademik_Kariyer/) | DGS Mühendislik Geçiş Matematiği, Sistem Kıyaslama (Benchmarking), Profilleme | Performans darboğazı ölçümü ve lisans düzeyinde kuramsal geçiş | Flamegraph profil raporu & DGS hazırlık dosyası |
| [06 — Sertifikasyon ve Endüstriyel Standartlar](06_Sertifikasyon_ve_Endustriyel_Standartlar/) | OWASP Top 10, CI/CD (GitHub Actions), Linux LPIC-1, AWS Cloud Practitioner | Güvenli kodlama, otomatik test boru hattı ve bulut dağıtım standartları | CI/CD boru hattı & OWASP güvenlik kontrol listesi |

---

## 🧭 Kademeli Yetkinlik ve Atölye Yol Haritası

1. **Aşama 1 — Zanaat ve Temel Mantık (`00–01`):** Linux kabuğu, Git dallanma modelleri, C ile işaretçiler/bellek düzeni ve Python ile hızlı prototipleme alışkanlığının kazanılması.
2. **Aşama 2 — Uygulama ve Veri Omurgası (`02`):** PostgreSQL indeksleme ve sorgu optimizasyonu, HTTP/REST sözleşmeleri, birim/entegrasyon testleri ve temiz katmanlı kod mimarisi.
3. **Aşama 3 — Bellek Güvenliği ve Donanım Uyumluluğu (`03–04`):** Rust sahiplik modeli ile sıfır maliyetli bellek güvenliği, atomik/kilitsiz kuyruklar, veri odaklı tasarım (DOD) ve asenkron `io_uring` G/Ç mimarisi.
4. **Aşama 4 — Üretim Sertleştirme ve Kariyer (`05–06`):** `perf`/Valgrind ile mikro-kıyaslama, OWASP açıklarının kapatılması, Docker + CI/CD otomasyonu ve DGS/endüstriyel sertifikasyon hazırlığı.

---

## 🔬 Öne Çıkan Araştırma Monografı

> [!TIP]
> **Ana Araştırma Raporu:** [⚡ Yüksek Verimli Sistem Programlama, Bellek Güvenliği ve Donanım Uyumlu Mimariler](./04_Arastirma_ve_Bitirme/arastirma_yuksek_verimli_sistem_programlama_ve_bellek_guvenligi.md)
>
> Afin tip sistemleri ve sahiplik (ownership) kanıtlarını, Use-After-Free/Data Race elimine eden derleme zamanı garantilerini, L1/L2 önbellek çizgisi hizalamasını, kilitsiz (lock-free) yapıları ve `io_uring` G/Ç modelini inceler.

---

## 📚 Kanonik Kaynaklar ve Açık Kaynak Araç Seti

### Temel Ders Kitapları ve Başvuru Eserleri
- **Brian W. Kernighan & Dennis M. Ritchie** — *The C Programming Language (K&R)*: Düşük seviyeli programlama, işaretçiler ve sistem arayüzünün klasiği.
- **Steve Klabnik & Carol Nichols** — *The Rust Programming Language*: Sahiplik, ödünç alma (borrowing) ve güvenli eşzamanlılık rehberi.
- **Robert C. Martin** — *Clean Code*: Okunabilir, modüler ve bakımı kolay yazılım zanaatı ilkeleri.
- **Andrew Hunt & David Thomas** — *The Pragmatic Programmer*: Profesyonel yazılım geliştirme alışkanlıkları ve mimari sezgi.
- **Alex Petrov** — *Database Internals*: B-Tree, LSM-Tree ve modern veritabanı depolama motorlarının iç yapısı.
- **Brendan Gregg** — *Systems Performance*: Linux çekirdeği, CPU, bellek ve G/Ç performans analizi.

### Açık Kaynak Geliştirme ve Profilleme Araç Yığını
- **Diller & Çatılar:** `Rust (cargo, clippy)`, `C (GCC/Clang)`, `Python`, `TypeScript`, `Go`
- **Veri & Altyapı:** `PostgreSQL`, `Redis`, `SQLite`, `Docker / Podman`, `Nginx`
- **Test, CI/CD & Profilleme:** `GitHub Actions`, `pytest / cargo test`, `Valgrind / AddressSanitizer`, `perf / cargo-flamegraph`

---

## 🎯 İleri Uzmanlaşma Odakları (Specialization Tracks)

| Odak Alanı | Çekirdek Problem Uzayı | Hedeflenen Başyapıt Çıktısı |
| :--- | :--- | :--- |
| **Sistem & CLI Araçları** | Düşük bellek izi, sıfır kopyalama (zero-copy) G/Ç | Rust ile yazılmış çok iş parçacıklı dosya/ağ aracı |
| **Backend & Veri Mühendisliği** | Bağlantı havuzlama, sorgu gecikmesi, idempotency | PostgreSQL + Redis destekli Dockerize REST/gRPC servisi |
| **Otomasyon & DevOps** | Tekrarlanabilir derleme, konteyner güvenliği, izleme | Çok aşamalı Docker + GitHub Actions + Prometheus hattı |
| **Web Uygulama Mimarisi** | Durum yönetimi, API sözleşmesi, OWASP güvenliği | Tam kapsamlı test edilmiş erişilebilir tam yığın uygulama |

---

## 🌉 Disiplinlerarası UAOS Köprüleri

- [💻 Bilgisayar Mühendisliği](../../meta_muhendislik/bilgisayar_muhendisligi/README.md) — İşletim sistemleri, bilgisayar mimarisi ve dağıtık konsensüs kuramı
- [🛡️ Yazılım Mühendisliği](../../meta_muhendislik/yazilim_muhendisligi/README.md) — Yazılım mimarisi, biçimsel doğrulama ve büyük ölçekli yaşam döngüsü yönetimi
- [🔐 CompTIA A+ & Security+](../../kariyer_ve_sertifikasyonlar/comptia_a_plus_sec_plus/README.md) — Donanım arıza giderme, ağ güvenliği ve sistem sertleştirme standartları

---

> [!NOTE]
> Bu bölüm altına yeni bir ders veya çalışma notu eklerken kök dizindeki [templates/COURSE_TEMPLATE.md](../../templates/COURSE_TEMPLATE.md) şablonunu kopyalayıp ilgili katman klasörüne yerleştirin.
