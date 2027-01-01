<div align="center">

# university-courses

**ZEHRA (Zihinsel Etkileşim, Hakikat ve Rehberlik Atlası)** web portalının `university-courses` adresindeki otomatik GitHub Pages yayın deposu.

[![Canlı Site](https://img.shields.io/badge/Canl%C4%B1%20Site-bahattinyunus.github.io%2Funiversity--courses-0B1020?style=flat-square&logo=githubpages&logoColor=E8B84B)](https://bahattinyunus.github.io/university-courses/)
[![Kaynak Depo](https://img.shields.io/badge/Kaynak%20Depo-zehra--university-0B1020?style=flat-square&logo=github&logoColor=38BDF8)](https://github.com/bahattinyunus/zehra-university)
[![Yayın Döngüsü](https://img.shields.io/badge/GitHub%20Actions-Saatlik%20Y%C3%B6netilen%20Yay%C4%B1n-0B1020?style=flat-square&logo=githubactions&logoColor=38BDF8)](.github/workflows/deploy-pages.yml)
[![Dalga 5](https://img.shields.io/badge/Dalga%205-2.464%20Ders%20%C2%B7%20100%20Test-0B1020?style=flat-square&color=7fd1c6&labelColor=0B1020)](https://github.com/bahattinyunus/zehra-university/blob/main/CHANGELOG.md)

[Canlı Portalı Aç](https://bahattinyunus.github.io/university-courses/) · [Kaynak Depoyu İncele](https://github.com/bahattinyunus/zehra-university) · [Yayın İş Akışı](.github/workflows/deploy-pages.yml)

</div>

---

## Genel Bakış

Bu depo, [`bahattinyunus/zehra-university`](https://github.com/bahattinyunus/zehra-university) kaynak deposunda tutulan **ZEHRA (Zihinsel Etkileşim, Hakikat ve Rehberlik Atlası)** açık bilgi ve araştırma atlasını derleyip [`https://bahattinyunus.github.io/university-courses/`](https://bahattinyunus.github.io/university-courses/) adresinde statik bir web portalı olarak yayınlar.

İçerik üretimi, doğrulama testleri ve web/mobil uygulama kaynak kodu ana kaynak depoda yaşar; bu depo ise GitHub Actions üzerinden saatlik olarak ve `main` dalına yapılan güncellemelerde kataloğu yeniden üretir, statik siteyi derler, tüm çıktı ve sayfa bütünlüğü eşiklerini doğrular ve GitHub Pages üzerine dağıtır.

---

## Ekosistem Ölçeği (Sayılarla ZEHRA)

Aşağıdaki metrikler [`bahattinyunus/zehra-university`](https://github.com/bahattinyunus/zehra-university) (`assets/curriculum_index.json`, `CHANGELOG.md` ve Dalga 5 CI doğrulamaları) üzerinden doğrulanmıştır:

| Kategori | Sayı | Detay |
| --- | ---: | --- |
| **Fakülte ve Birim** | `19` | Tüm birimlerde tam `7/7` kademe ve araştırma monografı kapsamı |
| **Bölüm ve Alan** | `360` | Tamamı `00–06` yedi kademeli standart müfredat düzeninde |
| **Toplam Kademe** | `2.520` | `2.520` kademe `README.md` dizini |
| **Ders Modülü** | `2.464` | **450 kelime altı: `0`** (min `451` kelime) · **`0` yapısal hata / `0` editoryal öneri** |
| **Araştırma Monografı** | `60` | 19 birimin tamamında en az 1 ileri teknik monograf |
| **İnteraktif Bilgi Testi** | `100` | **`400` çoktan seçmeli soru** · **`19/19` birimde aktif kapsam** (Hukuk, Fen, Mimarlık, İletişim, İlahiyat `%100`) |
| **Görsel Atlas** | `1.295` | Derslere yerleştirilmiş `1.386` kavram görseli ve künyeli odak notu |
| **Kavram Dosyası & Sözlük** | `360` | Her bölüm için `KAVRAM_DOSYASI.md` · `1.295` kavram sözlüğü maddesi |
| **Güncel Literatür (2020+)** | `3.316` | `332` bölüm için en çok atıf alan güncel çalışmalar (OpenAlex, CC0) |
| **Kurucu Çalışmalar** | `3.318` | `332` bölüm için 2020 öncesi en çok atıf alan temel çalışmalar |
| **Açık Erişimli Derlemeler** | `2.248` | `296` bölüm için 2015+ açık erişimli derleme makaleler |
| **Bağlantı & Birim Testi** | `46.363` | `6.221` Markdown dosyasında **`0` kırık link** · `92/92` Python birim testi `OK` |

---

## 19 Fakülte ve Birim Dağılımı

<details open>
<summary><strong>Birim Bazlı Bölüm, Modül ve Monograf Tablosu (360 Bölüm · 2.464 Modül · 60 Monograf)</strong></summary>

| Birim / Fakülte | Bölüm | Ders Modülü | Monograf |
| --- | ---: | ---: | ---: |
| **Mühendislik Fakültesi** (`muhendislik_fakultesi`) | `47` | `315` | `14` |
| **Fen Fakültesi** (`fen_fakultesi`) | `11` | `71` | `6` |
| **Edebiyat Fakültesi** (`edebiyat_fakultesi`) | `30` | `205` | `5` |
| **İktisadi ve İdari Bilimler Fakültesi** (`iktisadi_ve_idari_bilimler_fakultesi`) | `20` | `139` | `2` |
| **Hukuk Fakültesi** (`hukuk_fakultesi`) | `2` | `13` | `1` |
| **Eğitim Fakültesi** (`egitim_fakultesi`) | `16` | `110` | `2` |
| **Tıp ve Sağlık Bilimleri Fakülteleri** (`tip_ve_saglik_bilimleri`) | `18` | `124` | `3` |
| **Mimarlık Fakültesi** (`mimarlik_fakultesi`) | `6` | `40` | `2` |
| **Güzel Sanatlar Fakültesi ve Konservatuvar** (`guzel_sanatlar_fakultesi`) | `16` | `110` | `2` |
| **İletişim Fakültesi** (`iletisim_fakultesi`) | `5` | `34` | `1` |
| **İlahiyat Fakültesi** (`ilahiyat_fakultesi`) | `1` | `6` | `1` |
| **Ziraat Fakültesi** (`ziraat_fakultesi`) | `12` | `82` | `2` |
| **Spor Bilimleri Fakültesi** (`spor_bilimleri_fakultesi`) | `8` | `54` | `2` |
| **Turizm Fakültesi** (`turizm_fakultesi`) | `7` | `48` | `1` |
| **Meslek Yüksekokulları (Ön Lisans)** (`meslek_yuksekokullari`) | `73` | `509` | `2` |
| **Savunma ve Güvenlik Bilimleri** (`savunma_ve_guvenlik_bilimleri`) | `14` | `97` | `1` |
| **Disiplinlerarası Alanlar ve Yeni Teknolojiler** (`disiplinlerarasi_alanlar`) | `48` | `330` | `8` |
| **Sertifika Programları** (`sertifika_programlari`) | `12` | `82` | `2` |
| **Ortak Dersler ve Yetkinlikler** (`ortak_dersler_ve_yetkinlikler`) | `14` | `95` | `3` |
| **Toplam** | **`360`** | **`2.464`** | **`60`** |

</details>

---

## 00–06 Yedi Kademeli Müfredat Mimarisi

Her bölüm, temelden ustalığa ve endüstriyel standartlara uzanan 7 kademeli tek tip bir müfredat yapısını izler:

| Katman | Aşama | Kapsam | Çıktı |
| :---: | --- | --- | --- |
| `00` | **Akademik Hazırlık ve Dil** | Temel kavramlar, matematiksel ve kavramsal dil, epistemolojik çerçeve | Kavram haritası ve temel terminoloji hakimiyeti |
| `01` | **Temel Bilimler ve Seminerler** | Giriş düzeyi çekirdek ilkeler, kurucu teoriler ve başlangıç problemleri | Temel problem çözme ve literatüre giriş becerisi |
| `02` | **Alan Dersleri ve Pratik** | Orta düzey sistem analizi, çekirdek yöntemler, kod/hesap laboratuvarları ve interaktif bilgi testleri | Disiplinin ana araç setiyle bağımsız çözüm üretme |
| `03` | **Seçmeli ve İleri Uygulama** | İleri uzmanlık alanları, ödünleşim analizi ve proje tasarımı | Karmaşık vakalarda ileri analiz ve mimari tasarım |
| `04` | **Araştırma ve Bitirme** | Araştırma metodolojisi, deney/vaka tasarımı ve bitirme projesi | Uçtan uca doğrulanmış uygulama ve proje portföyü |
| `05` | **Lisansüstü ve Akademik Kariyer** | Güncel araştırma sınırları, makale sentezi ve açık problemler | Özgün araştırma önerisi ve teknik monograf sentezi |
| `06` | **Sertifikasyon ve Endüstriyel Standartlar** | Uluslararası standartlar, uyum, denetim ve kariyer merdiveni | Savunulabilir kapsamlı sentez ve mesleki referans rehber |

---

## Öğrenme Rotaları ve Zihinsel Modeller

### 6 Disiplinlerarası Öğrenme Rotası
- Yapay Zeka & Bilişsel Sistemler
- Uzay, Havacılık & İleri Enerji
- Siber Egemenlik & Stratejik Savunma
- Biyoteknoloji & Longevity
- Solopreneur Kaldıraç & Fintek
- Medeniyet, Estetik & Mekân

### 16 Zihinsel Model
`İlk İlkeler` · `İkinci Derece Düşünme` · `Tersine Çevirme` · `Sistem Düşüncesi` · `Ockham'ın Usturası` · `Antikırılganlık` · `Pareto İlkesi (80/20)` · `Yetkinlik Çemberi` · `Bayesci Güncelleme` · `Oyun Kuramı & Nash Dengesi` · `Entropi & Termodinamik Sınır` · `Lindy Etkisi` · `Harita Bölge Değildir` · `Chesterton'ın Çiti` · `Kaldıraç ve Bileşik Etki` · `Yanlışlanabilirlik`

---

## Dalga 2–5 İçerik ve Portal Geliştirmeleri

- **Dalga 2:** 201 ders modülü genişletildi (`0` editoryal öneri) ve 24 yeni interaktif bilgi testi eklendi.
- **Dalga 3:** En kısa 200 ders uzun makale biçimine çıkarıldı (`400 kelime altı: 0`).
- **Dalga 4:** 208 ders uzun makale biçimine çıkarıldı (`430 kelime altı: 0`) ve 25 yeni test eklendi (`60 bölüm / 240 soru`).
- **Dalga 5 (Güncel):** En kısa 210 ders disipline özgü tarihsel/yöntemsel/kurumsal çerçeve, çözümlü örnek, kavram yanılgıları ve ipuçlu öz değerlendirme sorularıyla genişletildi (**`450 kelime altı: 0`**, min `451`, genişletilenlerde ort. `887` kelime). **40 yeni interaktif bilgi testi** eklenerek toplam **`100 bölüm / 400 soru` (`19/19` birim)** kapsamına ulaşıldı.

---

## Otomatik Yayın Hattı (GitHub Pages CI/CD)

[`.github/workflows/deploy-pages.yml`](.github/workflows/deploy-pages.yml) iş akışı aşağıdaki hattı `zehra-university` kaynak deposuyla tam doğrulama paritesinde çalıştırır:

```mermaid
flowchart LR
    A["Kaynak Depo\nzehra-university"] --> B["Python 3.11\napps/web/scripts/generate-catalog.py"]
    B --> C["Node 22 + Bun 1.4.5\nbun run build"]
    C --> D["Görseller + Tam Doğrulama\n3.200+ sayfa · 2.500+ ders · ≤50k dosya"]
    D --> E["Sitemap & Robots\nGitHub Pages /university-courses/"]
```

- **Tetikleyiciler:** `main` dalına push, manuel `workflow_dispatch` ve saatlik zamanlayıcı (`cron: '23 * * * *'`).
- **Kaynak Alma:** `actions/checkout@v4` ile `bahattinyunus/zehra-university` deposunun `main` dalı çekilir.
- **Katalog Üretimi:** Python `3.11` ile `apps/web/scripts/generate-catalog.py` çalıştırılır.
- **Derleme:** Node.js `22` ve Bun `1.4.5` ile `apps/web/` dizininde `bun install --frozen-lockfile` ardından `GITHUB_PAGES_BASE=/university-courses/ bun run build` çalıştırılır.
- **Ders Görselleri:** `assets/lessons/*.webp` dosyaları `apps/web/dist/client/gorsel/` dizinine kopyalanır.
- **Statik Çıktı Doğrulaması (`apps/web/dist/client`):**
  - Temel rotalar ve varlıklar: `index.html`, `404.html`, `atlas/index.html`, `arastirma/index.html`, `fakulteler/index.html`, `bolumler/index.html`, `rotalar/index.html`, `masam/index.html`, `yardimci/index.html`, `sozluk/index.html`, `tekrar/index.html`, `gizlilik/index.html`, `uygulama/index.html`, `panel/index.html`, `manifest.webmanifest`, `app-icon-512.png`
  - Eşik kontrolleri: en az `1.000` ders görseli (`gorsel/`), en az `3.200` `index.html` sayfası, en az `2.500` `oku/.../index.html` okuma sayfası
  - Bütçe kontrolleri: toplam dosya sayısı `<= 50.000`, toplam çıktı boyutu `<= 3 GiB` (`3.221.225.472` bayt)
- **Site Haritası & Dağıtım:** `apps/web/scripts/generate-sitemap.py` ile `sitemap.xml` ve `robots.txt` üretilir; ardından `actions/configure-pages@v5`, `actions/upload-pages-artifact@v3` ve `actions/deploy-pages@v4` ile GitHub Pages üzerinde yayınlanır.

---

## Depo Yapısı

Git tarafından izlenen temel dosya ağacı:

```text
university-courses/
├── .github/
│   └── workflows/
│       └── deploy-pages.yml   # Saatlik ve push tetiklemeli GitHub Pages yayın hattı
├── README.md                  # Depo ve ZEHRA ekosistem dokümantasyonu
└── test.txt                   # Açılış notu
```

> **Not:** Müfredatın tamamı ve web/mobil arayüz kaynak kodu [`bahattinyunus/zehra-university`](https://github.com/bahattinyunus/zehra-university) deposunda tutulmaktadır.

---

<p align="center">
  <em>“İnsan bu dünyaya ilim ve dua vasıtasıyla tekemmül etmek için gelmiştir.”</em><br>
  <sub>— Bediüzzaman Said Nursî</sub>
</p>
