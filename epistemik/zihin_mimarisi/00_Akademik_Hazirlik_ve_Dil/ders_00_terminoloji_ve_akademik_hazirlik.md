[← Kademe](./README.md) · [📚 Bölüm](../README.md) · [🌌 UAOS Ana Sayfa](../../../readme.md)

# 🧠 Zihin Mimarisi Terminolojisi, Bilişsel Ergonomi ve Akademik Hazırlık

### *Zihin Mimarisi · Kademe 00 Ders ve Uygulama Modülü*

> *“Bilgiyi işleme biçiminiz, düşüncenizin tavanını belirler; dağınık bir girdi akışından berrak bir mimari doğmaz.”* — **Sönke Ahrens**

---

## 🎯 Modül Amacı ve Kapsamı

Bu hazırlık modülü, **Zihin Mimarisi** disiplininde kullanılacak bilişsel bilim, kişisel bilgi yönetimi (PKM) ve üstbiliş (metacognition) terminolojisini standartlaştırmak, akademik notasyon ve okuma protokollerini kurmak ve dikkat ekonomisinde bilişsel hijyen temellerini oluşturmak için tasarlanmıştır. İlerleyen kademelerde kurulacak olan Zettelkasten bilgi çizgeleri, FSRS bellek takvimleri ve hibrit İkinci Beyin sistemleri, bu aşamada edinilen kavramsal berraklık üzerine inşa edilir.

---

## 📖 Çekirdek Terminoloji Sözlüğü (TR / EN)

| Türkçe Terim | İngilizce Karşılığı | Tanım ve Bilişsel İşlev |
| :--- | :--- | :--- |
| **Kişisel Bilgi Yönetimi** | Personal Knowledge Management (PKM) | Bireyin bilgiyi yakalama, damıtma, bağlama ve yeniden üretime dönüştürme amaçlı sistemler bütünü. |
| **Zettelkasten** | Slip-Box / Zettelkasten | Niklas Luhmann tarafından geliştirilen, atomik notların çift yönlü bağlantılarla organik bir kavram ağı oluşturduğu yöntem. |
| **Üstbiliş** | Metacognition | Kişinin kendi düşünme, öğrenme ve karar alma süreçlerini gözlemleyip düzenleyebilme kapasitesi ("düşünme üzerine düşünme"). |
| **Bilişsel Yük** | Cognitive Load | Çalışma belleğinin bir görev sırasında işlemek zorunda olduğu toplam zihinsel çaba (içsel, dışsal ve üretken bileşenler). |
| **Çalışma Belleği** | Working Memory | Kısa süreli aktif işlemleme ve manipülasyon alanı; kapasitesi yaklaşık $4 \pm 1$ anlamlı öbek (chunk) ile sınırlıdır. |
| **Atomik Not** | Atomic Note | Tek bir çekirdek fikri kendi bağlamı içinde eksiksiz, özerk ve yeniden bağlanabilir biçimde ifade eden kalıcı not birimi. |
| **Aralıklı Tekrar** | Spaced Repetition (SRS) | Unutma eğrisine karşı bilginin tam unutulma eşiğinde aktif olarak geri çağrılmasını zamanlayan bellek algoritması. |
| **Aktif Geri Çağırma** | Active Recall / Retrieval Practice | Pasif yeniden okuma yerine bilgiyi bellekten çaba harcayarak çekip çıkarma; nöral pekişmeyi maksimize eder. |
| **Bilişsel Boşaltma** | Cognitive Offloading | Çalışma belleğindeki geçici yükü dışsal ortamlara (kağıt, Markdown kasa, diyagram) aktararak sentez kapasitesi açma. |
| **İçerik Haritası** | Map of Content (MOC) | Bir konu alanındaki atomik notları esnek ve çoklu hiyerarşilere izin verecek biçimde organize eden yapısal indeks notu. |
| **Dikkat Kalıntısı** | Attention Residue | Bir görevden diğerine geçiş yapıldığında zihnin bir kısmının önceki görevde takılı kalmasıyla oluşan verimlilik kaybı. |
| **Genişletilmiş Zihin** | Extended Mind | Bilişsel süreçlerin yalnızca kafatası içinde değil, güvenilir dışsal araçlarla bütünleşik yürütüldüğünü savunan epistemik tez. |
| **Kalıcı Not (Evergreen)** | Evergreen Note | Zamanla çürümek yerine yeni kaynaklar ve bağlantılar eklendikçe değeri artan, kavram odaklı yaşayan not. |
| **Bilişsel Öbekleme** | Chunking | Dağınık veri parçalarını zihinsel şemalar altında tek bir anlamlı birime sıkıştırarak çalışma belleği verimini artırma. |

---

## 📐 Notasyon, Dosyalama ve Akademik Konvansiyonlar

Zihin Mimarisi kasalarında (vault) sürdürülebilirlik, araç bağımsız (plain-text / Markdown) standartlara bağlı kalmakla sağlanır:

1. **Zaman Damgalı Kimlikler (UID):** Atomik notlar için `YYYYMMDDHHMM` (örn. `202612040830`) veya anlamlı slug (`bilissel-yuk-teorisi.md`) konvansiyonu tutarlı biçimde seçilir.
2. **YAML Üstverisi (Frontmatter):** Her kalıcı not; `id`, `title`, `created`, `tags`, `type` (`fleeting | literature | permanent | moc`) ve `sources` alanlarını içerir.
3. **Çift Yönlü Bağlantı Sözdizimi:** Kavramsal ilişkiler `[[hedef-not]]` (wikilink) veya göreli Markdown bağlantılarıyla kurulur; her bağlantı **neden bağlandığını** açıklayan kısa bir gerekçe cümlesi taşır.
4. **Aktif Okuma Protokolü (SQ3R + Feynman):**
   - **Survey & Question:** Metni baştan sona tarayıp 3 temel soru çıkarma.
   - **Read & Recite:** Bölüm sonunda kitabı kapatıp kendi cümlelerinle literatür notu yazma.
   - **Review & Atomize:** Ham literatür notlarını atomik kalıcı notlara bölüp mevcut bilgi grafiğine bağlama.

---

## ✅ Önkoşul ve Hazırlık Kontrol Listesi

Kademe 01'e geçmeden önce aşağıdaki temel hazırlık adımlarının tamamlanmış olması gerekir:

- [ ] **Araç Bağımsız Çalışma Ortamı:** Yerel bir Markdown kasası (Obsidian, Logseq veya VS Code + Foam) ve Git tabanlı yedekleme kuruldu.
- [ ] **Kaynakça Altyapısı:** Zotero + Better BibTeX kurulumu yapılarak BibTeX anahtarlama (`yazar2024anahtar`) standardı benimsendi.
- [ ] **Dikkat Hijyeni Denetimi:** Bildirimler kapatıldı; günlük en az 90 dakikalık kesintisiz odaklanma penceresi (Deep Work bloğu) takvime işlendi.
- [ ] **Yakalama Kutusu (Inbox) Protokolü:** Gün içi geçici fikirlerin (fleeting notes) toplandığı tek bir giriş noktası tanımlandı ve haftalık işleme ritmi belirlendi.
- [ ] **İlk 10 Atomik Not:** Bu modüldeki terminolojiden seçilen 10 kavram kendi cümlelerinle yazılarak aralarında en az 15 çift yönlü bağlantı kuruldu.
