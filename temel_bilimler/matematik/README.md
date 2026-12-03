[← Fakülte Ana Sayfası](../README.md) · [🌌 UAOS Ana Sayfa](../../readme.md) · [🗂️ Müfredat İndeksi](../../SUMMARY.md)

# 📐 Matematik

> *“Matematik, nesnelerin kendisinden ziyade nesneler arasındaki ilişkilerin bilimidir; başka şeylere aynı adı verme sanatıdır.”* — **Henri Poincaré**

**Matematik**, tüm doğa bilimlerinin ve hesaplama kuramlarının ortak aksiyomatik dilidir. UAOS ekosisteminde Matematik bölümü; yalnızca hesaplama tekniklerini değil, soyut cebirsel yapılardan topolojik değişmezlere, kategori teorisinden bilgisayar destekli biçimsel ispat sistemlerine (Lean 4 / Coq) uzanan saf düşünsel mimariyi inşa eder.

---

## 🏛️ Epistemik Çekirdek ve Düşünce İlkeleri

- **Aksiyomatik Kesinlik ve Yapısal Soyutlama:** Belirli örneklerin ötesine geçip ortak örüntüleri tanımlar, lemmalar ve teoremler halinde genelleştirmek.
- **Yapıcı ve Biçimsel Doğrulama:** Bir teoremin yalnızca sezgisel ikna ediciliğini değil, tip teorisi ve ispat asistanları içinde makine tarafından denetlenebilir kesinliğini kurmak.
- **Çift Yönlü Sezgi (Geometri ↔ Cebir):** Topolojik ve geometrik sezgileri cebirsel ve kategorik nesnelere, cebirsel yapıları da görsel değişmezlere tercüme etmek.

---

## 📂 7 Katmanlı Çekirdek Müfredat Mimarisi

| Katman | Çekirdek Konular | Hedeflenen Yetkinlik | Çıktı / Teslimat |
| :--- | :--- | :--- | :--- |
| [00 — Akademik Hazırlık ve Dil](00_Akademik_Hazirlik_ve_Dil/) | Matematiksel mantık, ispat teknikleri, LaTeX/TikZ dizgi, bilimsel İngilizce/Fransızca | Tümevarım, çelişki ve yapısal ispat stratejilerini hatasız yazma | İspat portfolyosu & LaTeX şablonu |
| [01 — Temel Bilimler ve Giriş](01_Temel_Bilimler_ve_Giris/) | Analiz I–II, Lineer Cebir (Soyut Vektör Uzayları), Ayrık Matematik, Sayılar Teorisi | Epsilon-delta kesinliği, lineer operatör spektrumları ve modüler yapılar | Problem çözüm defteri & Python/SymPy doğrulaması |
| [02 — Alan Dersleri](02_Alan_Dersleri/) | Soyut Cebir (Grup/Halka/Cisim), Gerçel ve Karmaşık Analiz, Genel Topoloji, Diferansiyel Denklemler | Galois teorisi, ölçü ve Lebesgue integrali, kompaktlık/bağlantılılık analizleri | İspat derlemesi & analiz seminer notları |
| [03 — Seçmeli ve İleri Uygulama](03_Secmeli_ve_Ileri_Uygulama/) | Cebirsel Topoloji, Diferansiyel Geometri (Manifoldlar), Fonksiyonel Analiz, Kısmi Türevli Denklemler | Homoloji/homotopi grupları, tensör hesabı, Hilbert/Banach uzayları | Manifold & spektral analiz projesi |
| [04 — Araştırma ve Bitirme](04_Arastirma_ve_Bitirme/) | Kategori Teorisi, Homotopi Tip Teorisi (HoTT), Biçimsel İspat Mimarisi (Lean 4) | Funktorlar, doğal dönüşümler, Univalence aksiyomu ve Lean 4 taktikleri | Araştırma monografı & Lean 4 formalizasyon deposu |
| [05 — Lisansüstü ve Akademik Kariyer](05_Lisansustu_ve_Akademik_Kariyer/) | Cebirsel Geometri (Şemalar), Temsil Teorisi, Analitik Sayılar Teorisi, Tez Semineri | Güncel Annals/Inventiones makalelerini deşifre etme ve özgün teorem üretme | Seminer sunumu & arXiv ön-baskı taslağı |
| [06 — Sertifikasyon ve Endüstriyel Standartlar](06_Sertifikasyon_ve_Endustriyel_Standartlar/) | Kriptografik Standart Matematiği, Finansal Stokastik Modelleme, Biçimsel Doğrulama (DO-178C) | Soyut matematiği kriptografi, optimizasyon ve güvenlik-kritik doğrulamaya aktarma | Biçimsel doğrulama raporu & nicel model |

---

## 🧭 Kademeli Yetkinlik ve İspat Yol Haritası

1. **Aşama 1 — İspat Dili ve Lineer/Analitik Temel (`00–01`):** Kümeler ve fonksiyonlardan epsilon-delta limit ispatlarına, soyut vektör uzaylarından spektral teoreme geçiş.
2. **Aşama 2 — Yapısal Cebir ve Topoloji (`02`):** Homomorfizma ve izomorfizma teoremleri, cisim genişlemeleri, ölçülebilir uzaylar ve metrik/topolojik değişmezlerin kurulumu.
3. **Aşama 3 — Geometri, Analiz ve Kategori Çatısı (`03–04`):** Diferansiyel formlar, temel grup/homoloji, Yoneda Lemması, eklemler (adjunctions) ve Lean 4 üzerinde tip-teorik ispat doğrulama.
4. **Aşama 4 — Araştırma Sınırı ve Biçimselleştirme (`05–06`):** Şema teorisi veya temsil teorisi seminerleri, Mathlib4 katkıları ve güvenlik/kriptografi uygulamalarında matematiksel denetim.

---

## 🔬 Öne Çıkan Araştırma Monografı

> [!IMPORTANT]
> **Ana Araştırma Raporu:** [📐 Kategori Teorisi, Homotopi Tip Teorisi (HoTT) ve Lean 4 ile Biçimsel İspat Mimarisi](./04_Arastirma_ve_Bitirme/arastirma_kategori_teorisi_ve_formal_ispat_sistemleri.md)
>
> Eilenberg–Mac Lane kategori aksiyomlarından funktor/eklem (adjunction) ve Yoneda Lemması'na, Curry–Howard–Lambek izomorfizmasından Voevodsky'nin Univalence aksiyomuna ve Lean 4 / Mathlib ekosistemine uzanan tam çerçeveyi sunar.

---

## 📚 Kanonik Kaynaklar ve Açık Kaynak Araç Seti

### Temel Ders Kitapları ve Başvuru Eserleri
- **Walter Rudin** — *Principles of Mathematical Analysis* & *Real and Complex Analysis*: Gerçel, karmaşık ve ölçü analizinin klasik standardı.
- **Sheldon Axler** — *Linear Algebra Done Right*: Determinanta dayanmayan kavramsal lineer cebir yaklaşımı.
- **David S. Dummit & Richard M. Foote** — *Abstract Algebra*: Grup, halka, modül ve Galois teorisi başvuru kitabı.
- **James R. Munkres** — *Topology*: Genel ve cebirsel topolojiye giriş kanonu.
- **Saunders Mac Lane** — *Categories for the Working Mathematician*: Kategori teorisinin kurucu başyapıtı.
- **The Univalent Foundations Program** — *Homotopy Type Theory: Univalent Foundations of Mathematics*: Tip teorisi ve homotopi sentezi.

### Açık Kaynak Laboratuvar ve Araç Yığını
- **Biçimsel İspat Asistanları:** `Lean 4 + Mathlib4`, `Coq (Rocq)`, `Isabelle/HOL`, `Agda`
- **Sembolik & Hesaplamalı Matematik:** `SageMath`, `SymPy`, `Julia`, `GAP` (Grup teorisi)
- **Bilimsel Dizgi & Görselleştirme:** `LaTeX (LuaLaTeX / TikZ-cd)`, `Manim`, `Typst`

---

## 🎯 İleri Uzmanlaşma Odakları (Specialization Tracks)

| Odak Alanı | Çekirdek Problem Uzayı | Hedeflenen Başyapıt Çıktısı |
| :--- | :--- | :--- |
| **Kategori & Homotopi Tip Teorisi** | Eklemler, toposlar, Univalence ve yüksek endüktif tipler | Lean 4 / Mathlib4 üzerinde doğrulanmış kategorik ispat modülü |
| **Soyut Cebir & Sayılar Teorisi** | Galois grupları, eliptik eğriler, kafes yapıları | Kriptografik eğriler ve sonlu cisimler üzerine SageMath incelemesi |
| **Analiz, PDE & Spektral Teori** | Banach/Hilbert operatörleri, Sobolev uzayları, harmonik analiz | Kısmi türevli denklemler için varlık-teklik ve spektral analiz |
| **Diferansiyel & Cebirsel Topoloji** | Homoloji, kohomoloji, lif demetleri ve Riemann manifoldları | Değişmez hesaplama ve geometrik akış seminer monografı |

---

## 🌉 Disiplinlerarası UAOS Köprüleri

- [💻 Bilgisayar Mühendisliği](../../meta_muhendislik/bilgisayar_muhendisligi/README.md) — Tip teorisi, lambda kalkülüs ve algoritma karmaşıklığı
- [🏛️ Felsefe](../../sosyal_ve_beseri_bilimler/felsefe/README.md) — Matematik felsefesi, Gödel eksiklik teoremleri ve biçimsel mantık
- [⚛️ Kuantum Mühendisliği](../../ozel_arastirma_alanlari/kuantum_muhendisligi/README.md) — Hilbert uzayları, üniter operatörler ve topolojik kübitler

---

> [!TIP]
> Bu bölüm altına yeni bir ders veya çalışma notu eklerken kök dizindeki [templates/COURSE_TEMPLATE.md](../../templates/COURSE_TEMPLATE.md) şablonunu kopyalayıp ilgili katman klasörüne yerleştirin.
