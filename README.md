<div align="center">

# university-courses

> *“İnsan bu dünyaya ilim ve dua vasıtasıyla tekemmül etmek için gelmiştir.”*  
> — **Bediüzzaman Said Nursî**

**ZEHRA (Zihinsel Etkileşim, Hakikat ve Rehberlik Atlası)** web portalının `university-courses` adresindeki otomatik GitHub Pages yayın deposu.

[![Canlı Site](https://img.shields.io/badge/Canl%C4%B1%20Site-bahattinyunus.github.io%2Funiversity--courses-0B1020?style=flat-square&logo=githubpages&logoColor=E8B84B)](https://bahattinyunus.github.io/university-courses/)
[![Kaynak Depo](https://img.shields.io/badge/Kaynak%20Depo-zehra--university-0B1020?style=flat-square&logo=github&logoColor=38BDF8)](https://github.com/bahattinyunus/zehra-university)
[![Yayın Döngüsü](https://img.shields.io/badge/GitHub%20Actions-Saatlik%20Y%C3%B6netilen%20Yay%C4%B1n-0B1020?style=flat-square&logo=githubactions&logoColor=38BDF8)](.github/workflows/deploy-pages.yml)

[Canlı Portalı Aç](https://bahattinyunus.github.io/university-courses/) · [Kaynak Depoyu İncele](https://github.com/bahattinyunus/zehra-university) · [Yayın İş Akışı](.github/workflows/deploy-pages.yml)

</div>

---

## Genel Bakış

Bu depo, [`bahattinyunus/zehra-university`](https://github.com/bahattinyunus/zehra-university) kaynak deposunda tutulan **ZEHRA (Zihinsel Etkileşim, Hakikat ve Rehberlik Atlası)** açık bilgi ve araştırma atlasını derleyip [`https://bahattinyunus.github.io/university-courses/`](https://bahattinyunus.github.io/university-courses/) adresinde statik bir web portalı olarak yayınlamak için yapılandırılmıştır.

İçerik üretimi ve müfredat kaynak dosyaları ana kaynak depoda yaşar; bu depo ise GitHub Actions üzerinden saatlik olarak ve `main` dalına yapılan güncellemelerde kataloğu yeniden üretir, statik siteyi derler, çıktı bütünlüğünü doğrular ve GitHub Pages üzerine dağıtır.

---

## Ekosistem Ölçeği (Sayılarla UAOS)

Aşağıdaki metrikler yerel katalog verisinden (`site/public/data/catalog.json`) doğrulanmıştır:

| Kategori | Sayı | Detay |
| --- | ---: | --- |
| **Akademik Sütun** | `5` | Fen, Sağlık, Sosyal, Sanat/Medeniyet, Mesleki/Polimatik |
| **Kapsayıcı Alan / Fakülte** | `21` | Portalda **13** Lisans Fakültesi + **5** Meslek Yüksekokulu |
| **Toplam Disiplin** | `374` | **237** Lisans · **72** Ön Lisans · **65** Özel Araştırma & Polimatik |
| **Toplam Modül** | `2.618` | **2.558** ders modülü · **60** teknik monografi |
| **Amiral Rehber** | `374` | Her disiplin için çekirdek yönlendirme rehberi |
| **Uzmanlık İzi** | `6` | Disiplinlerarası stratejik odak yolu |
| **Kod Laboratuvarı** | `5` | Uygulamalı algoritmik ve hesaplamalı çalışma ortamı |
| **Zihinsel Model** | `16` | Karar alma ve sistem düşüncesi çerçevesi |
| **Ek Derinlik Dokümanı** | `12` | Hukuk, iktisat, biyoloji ve mimarlık odaklı referanslar |
| **Toplam Sayfa** | `5.796` | `5.789` arşiv dosyası · `2.618` katman sayfası · `66` kod dosyası |
| **Külliyat Kaydı** | `16.686` | Aşağıdaki açık akademik kaynaklardan derlenen kayıtlar |

<details>
<summary><strong>Külliyat Kaynak Dağılımı</strong></summary>

| Açık Kaynak | Kayıt / Öğe Sayısı |
| --- | ---: |
| OpenAlex Konuları | `4.516` |
| OpenAlex Makaleleri | `4.200` |
| OpenLibrary Kitapları | `2.792` |
| MIT OpenCourseWare Dersleri | `2.585` |
| arXiv Makaleleri | `1.794` |
| Külliyat Görselleri | `899` |
| Wikipedia Makaleleri | `669` |
| Teknik Diyagramlar | `180` |
| OpenStax Kitapları | `130` |
| Polimat Profilleri | `66` |

</details>

---

## 5 Akademik Sütun

| Kod | Sütun | Odak Alanı | Disiplin | Modül | Monografi |
| :---: | --- | --- | ---: | ---: | ---: |
| `01` | **Fen, Mühendislik ve Teknoloji** | Temel bilimler, ileri mühendislik, savunma teknolojileri ve sınır Ar-Ge | `121` | `819` | `28` |
| `02` | **Sağlık, Yaşam ve Doğa Bilimleri** | Klinik tıp, sağlık bilimleri, tarım, biyosistem ve spor kinetiği | `46` | `315` | `7` |
| `03` | **Sosyal Bilimler, Hukuk ve Eğitim** | İktisat, hukuk kuramı, siyaset, iletişim ve pedagojik bilimler | `61` | `418` | `9` |
| `04` | **Mimarlık, Sanat, Dil ve Medeniyet** | Mimarlık, güzel sanatlar, dünya edebiyatı, ilahiyat ve gastronomi | `48` | `328` | `8` |
| `05` | **Mesleki Eğitim, Polimatik ve Kariyer** | Ön lisans programları, endüstriyel sertifikalar, epistemik sistemler ve meta-zihin | `98` | `678` | `8` |

---

## 13 Lisans Fakültesi & 5 Meslek Yüksekokulu

<details>
<summary><strong>Fakülte ve MYO Listesini Göster (Toplam 309 Üniversite Disiplini)</strong></summary>

### Lisans Fakülteleri (`F01`–`F13`)

| Kod | Fakülte | Bölüm Sayısı | Modül | Monografi |
| :---: | --- | ---: | ---: | ---: |
| `F01` | Bilişim ve Yapay Zeka Fakültesi | `11` | `73` | `4` |
| `F02` | Mühendislik Fakültesi | `54` | `368` | `10` |
| `F03` | Tıp ve Sağlık Bilimleri Fakültesi | `30` | `207` | `3` |
| `F04` | Fen Bilimleri Fakültesi | `12` | `79` | `5` |
| `F05` | İktisadi ve İdari Bilimler Fakültesi | `19` | `132` | `1` |
| `F06` | Hukuk ve Siyasal Bilgiler Fakültesi | `11` | `74` | `3` |
| `F07` | İnsan ve Toplum Bilimleri Fakültesi | `17` | `115` | `4` |
| `F08` | Eğitim Fakültesi | `16` | `110` | `2` |
| `F09` | Mimarlık ve Tasarım Fakültesi | `15` | `103` | `2` |
| `F10` | Güzel Sanatlar ve İletişim Fakültesi | `12` | `81` | `3` |
| `F11` | Dil ve Edebiyat Fakültesi | `17` | `117` | `2` |
| `F12` | Tarım ve Doğa Bilimleri Fakültesi | `8` | `54` | `2` |
| `F13` | Spor, Turizm ve Gastronomi Fakültesi | `15` | `102` | `3` |

### Meslek Yüksekokulları (`M01`–`M05`)

| Kod | Meslek Yüksekokulu | Program Sayısı | Modül | Monografi |
| :---: | --- | ---: | ---: | ---: |
| `M01` | Sağlık Hizmetleri MYO | `18` | `126` | `0` |
| `M02` | Teknik Bilimler ve Bilişim MYO | `17` | `117` | `2` |
| `M03` | Ulaştırma, Havacılık ve Denizcilik MYO | `9` | `63` | `0` |
| `M04` | Sosyal Bilimler, Adalet ve Güvenlik MYO | `16` | `112` | `0` |
| `M05` | Tarım, Gıda ve Doğa MYO | `12` | `84` | `0` |

</details>

---

## 00–06 Yedi Katmanlı Müfredat Mimarisi

Her disiplin, temelden ustalığa ve endüstriyel standartlara uzanan 7 aşamalı tek tip bir müfredat yapısını izler:

| Katman | Aşama | Kapsam | Çıktı | Modül |
| :---: | --- | --- | --- | ---: |
| `00` | **Akademik Hazırlık ve Dil** | Temel kavramlar, matematiksel ve kavramsal dil, epistemolojik çerçeve | Kavram haritası ve temel terminoloji hakimiyeti | `374` |
| `01` | **Temel Bilimler ve Seminerler** | Giriş düzeyi çekirdek ilkeler, kurucu teoriler ve başlangıç problemleri | Temel problem çözme ve literatüre giriş becerisi | `374` |
| `02` | **Alan Dersleri ve Pratik** | Orta düzey sistem analizi, çekirdek yöntemler ve yapısal modeller | Disiplinin ana araç setiyle bağımsız çözüm üretme | `374` |
| `03` | **Seçmeli ve İleri Uygulama** | İleri uzmanlık alanları, derin kuramsal çerçeveler ve optimizasyon | Karmaşık vakalarda ileri analiz ve mimari tasarım | `374` |
| `04` | **Araştırma ve Bitirme** | Uygulamalı laboratuvarlar, gerçek dünya projeleri, vaka analizleri ve prototipleme | Uçtan uca doğrulanmış uygulama ve proje portföyü | `314` |
| `05` | **Lisansüstü ve Akademik Kariyer** | Güncel araştırma sınırları, makale sentezi, açık problemler ve metodoloji | Özgün araştırma önerisi ve teknik monograf sentezi | `374` |
| `06` | **Sertifikasyon ve Endüstriyel Standartlar** | Bitirme tezi, disiplinlerarası sentez, standartlar ve mesleki ustalık | Savunulabilir kapsamlı sentez çalışması ve referans rehber | `374` |

---

## Uzmanlık İzleri, Kod Laboratuvarları ve Zihinsel Modeller

### 6 Uzmanlık İzi
- Yapay Zeka & Bilişsel Sistemler
- Uzay, Havacılık & İleri Enerji
- Siber Egemenlik & Stratejik Savunma
- Biyoteknoloji & Longevity
- Solopreneur Kaldıraç & Fintek
- Medeniyet, Estetik & Mekân

### 5 Uygulamalı Kod Laboratuvarı
- Algoritma & Arama Laboratuvarı
- Betik Diller, Bash & Otomasyon Laboratuvarı
- Veri Tabanı & SQL Sorgu Laboratuvarı
- Görüntü İşleme & Bilgisayarlı Görü Laboratuvarı
- Fizik Hesaplamaları Kod Laboratuvarı

### 16 Zihinsel Model
`First Principles (İlk İlkeler)` · `Second-Order Thinking` · `Inversion (Tersine Çevirme)` · `Systems Thinking` · `Occam's Razor` · `Antifragility (Antikırılganlık)` · `Pareto İlkesi (80/20)` · `Circle of Competence` · `Bayesian Updating` · `Game Theory & Nash Dengesi` · `Entropi & Termodinamik` · `Lindy Etkisi` · `Harita Bölge Değildir` · `Chesterton'ın Çiti` · `Kaldıraç & Bileşik Etki` · `Yanlışlanabilirlik`

---

## Otomatik Yayın Hattı (GitHub Pages CI/CD)

[`.github/workflows/deploy-pages.yml`](.github/workflows/deploy-pages.yml) iş akışı aşağıdaki hattı uçtan uca otomatik çalıştırır:

```mermaid
flowchart LR
    A["Kaynak Depo\nzehra-university"] --> B["Python 3.11\napps/web/scripts/generate-catalog.py"]
    B --> C["Node 22 + Bun 1.4.5\nbun run build"]
    C --> D["Görseller + Doğrulama\n3.200+ / 2.500+ sayfa"]
    D --> E["GitHub Pages\n/university-courses/"]
```

- **Tetikleyiciler:** `main` dalına push, manuel `workflow_dispatch` ve saatlik zamanlayıcı (`cron: '23 * * * *'`).
- **Kaynak Alma:** `actions/checkout@v4` ile `bahattinyunus/zehra-university` deposunun `main` dalı çekilir.
- **Katalog Üretimi:** Python `3.11` ile `apps/web/scripts/generate-catalog.py` çalıştırılır.
- **Derleme:** Node.js `22` ve Bun `1.4.5` ile `apps/web/` dizininde `bun install --frozen-lockfile` ardından `GITHUB_PAGES_BASE=/university-courses/ bun run build` çalıştırılır.
- **Ders Görselleri:** `assets/lessons/*.webp` dosyaları `apps/web/dist/client/gorsel/` dizinine kopyalanır.
- **Statik Çıktı Doğrulaması (`apps/web/dist/client`):**
  - `index.html`, `404.html` ve `fakulteler/index.html` dosyalarının varlığı
  - En az `1.000` adet ders görseli (`gorsel/`)
  - En az `3.200` adet `index.html` sayfası
  - En az `2.500` adet `oku/.../index.html` okuma sayfası
- **Site Haritası & Dağıtım:** `apps/web/scripts/generate-sitemap.py` ile `sitemap.xml` ve `robots.txt` üretilir; ardından `actions/configure-pages@v5`, `actions/upload-pages-artifact@v3` ve `actions/deploy-pages@v4` ile GitHub Pages üzerinde yayınlanır.

---

## Depo Yapısı

Git tarafından izlenen temel dosya ağacı:

```text
university-courses/
├── .github/
│   └── workflows/
│       └── deploy-pages.yml   # Saatlik ve push tetiklemeli GitHub Pages yayın hattı
├── README.md                  # Depo ve UAOS portal dokümantasyonu
└── test.txt                   # Açılış notu
```

> **Not:** Müfredatın tamamı ve web arayüzü kaynak kodu [`bahattinyunus/zehra-university`](https://github.com/bahattinyunus/zehra-university) deposunda tutulmaktadır.

---

<p align="center">
  <em>“İnsan bu dünyaya ilim ve dua vasıtasıyla tekemmül etmek için gelmiştir.”</em><br>
  <sub>— Bediüzzaman Said Nursî</sub>
</p>
