#!/usr/bin/env python3
"""
University Courses (UC) - Encyclopedic README Generator
Evrensel Akademik İşletim Sistemi & Solopreneur Bilgi Mimarisi
"""
import os
import sys

# Safe UTF-8 encoding for Windows
if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8', errors='replace')

SCRIPTS_DIR = os.path.dirname(os.path.abspath(__file__))
if SCRIPTS_DIR not in sys.path:
    sys.path.insert(0, SCRIPTS_DIR)

from common_metadata import (
    ROOT_DIR,
    CANONICAL_CONTAINERS,
    CONTAINER_META,
    format_dept_name,
    discover_all_monographs,
)

def generate_encyclopedic_readme():
    total_containers = 0
    total_depts = 0
    total_tiers = 0
    total_course_modules = 0
    full_tier_depts = 0

    # Pre-calculate container, department, and tier counts deterministically
    for folder in CANONICAL_CONTAINERS:
        c_path = os.path.join(ROOT_DIR, folder)
        if os.path.exists(c_path):
            total_containers += 1
            depts = [
                d for d in os.listdir(c_path)
                if os.path.isdir(os.path.join(c_path, d)) and not d.startswith('.')
            ]
            total_depts += len(depts)
            for d in depts:
                dp = os.path.join(c_path, d)
                tiers = [
                    t for t in os.listdir(dp)
                    if os.path.isdir(os.path.join(dp, t))
                    and t.startswith(('00_', '01_', '02_', '03_', '04_', '05_', '06_'))
                ]
                total_tiers += len(tiers)
                covered_codes = set()
                for t in tiers:
                    tp = os.path.join(dp, t)
                    for fname in os.listdir(tp):
                        if (
                            fname.endswith('.md')
                            and fname.lower() != 'readme.md'
                            and os.path.isfile(os.path.join(tp, fname))
                        ):
                            covered_codes.add(t[:2])
                            if not fname.startswith('arastirma_'):
                                total_course_modules += 1
                if len(covered_codes) == 7:
                    full_tier_depts += 1

    monographs = discover_all_monographs()
    total_monographs = len(monographs)

    monograph_rows = []
    for idx, m in enumerate(monographs, 1):
        monograph_rows.append(
            f"| **{idx:02d}** | [{m['title']}](./{m['rel_path']}) | {m['dept_name']} ({m['container_short']}) | {m['focus']} |"
        )
    monographs_table = "\n".join(monograph_rows)

    header = f"""<div align="center">

![UAOS Banner](assets/uaos_hero_banner.png)

# 🌌 UNIVERSITY COURSES (UC)
### *Evrensel Akademik İşletim Sistemi & Solopreneur Bilgi Mimarisi* 🌐🧬🏗️

🇹🇷 **Türkçe** · [🇬🇧 English Overview](./README.en.md) · [🚀 Canlı Astro Starlight Portalı](https://bahattinyunus.github.io/university-courses/) ([Yedek Giriş](./docs/index.html))

[![Canlı Portal](https://img.shields.io/badge/CANLI_PORTAL-Astro_Starlight-12b8c4?style=for-the-badge&logo=astro&logoColor=white)](https://bahattinyunus.github.io/university-courses/)
[![Versiyon](https://img.shields.io/badge/%C3%87EK%C4%B0RDEK-v5.5--POLYMATH-00A9E0?style=for-the-badge&logo=target)](./)
[![Mimar](https://img.shields.io/badge/M%C4%B0MAR-Yunus_%C3%87etin-D4AF37?style=for-the-badge&logo=codeforces&logoColor=white)](https://github.com/arch-yunus)
[![Repo](https://img.shields.io/badge/REPO-university--courses-black?style=for-the-badge&logo=github)](https://github.com/bahattinyunus/university-courses)
[![Kapsam](https://img.shields.io/badge/KAPSAM-{total_depts}_Disiplin-18453B?style=for-the-badge&logo=rocket)](./SUMMARY.md)
[![Kademeler](https://img.shields.io/badge/KADEMELER-{total_tiers}_Mod%C3%BCl-6f42c1?style=for-the-badge&logo=diagram)](./SUMMARY.md)
[![Ders Modülleri](https://img.shields.io/badge/DERS_MOD%C3%9CLLER%C4%B0-{total_course_modules}_Ders_Mod%C3%BCl%C3%BC-0e7490?style=for-the-badge&logo=bookstack&logoColor=white)](https://bahattinyunus.github.io/university-courses/)
[![Monograflar](https://img.shields.io/badge/MONOGRAFLAR-{total_monographs}_Derin_Arastirma-ff69b4?style=for-the-badge&logo=googlescholar&logoColor=white)](./assets/curriculum_index.json)
[![Lisans](https://img.shields.io/badge/L%C4%B0SANS-MIT-2ea44f?style=for-the-badge&logo=open-source-initiative&logoColor=white)](./LICENSE)

<br/>

| 🏛️ Tematik Fakülte | 📚 Akademik Disiplin | ⚙️ Modüler Kademe | 📘 Ders Modülü | 🔬 Araştırma Monografı |
| :---: | :---: | :---: | :---: | :---: |
| **`{total_containers}` Konteyner** | **`{total_depts}` Bölüm** | **`{total_tiers}` Kademe (`00–06`)** | **`{total_course_modules}` Modül (`21/21` Fakülte)** | **`{total_monographs}` Master Eser** |

---

> *“Eğer daha uzağı görebildiysem, bu benden önceki devlerin omuzlarında durduğum içindir.”*  
> — **Sir Isaac Newton**

> *“İlim cesaret ister; cehaletin karanlığını sadece hakikatin sarsılmaz ışığı dağıtabilir.”*  
> — **El-Farabi**

> *“Basitlik, en üst düzeydeki gelişmişliktir.”*  
> — **Leonardo da Vinci**

> *“Bilim ve sanat, takdir edilmediği yerden göç eder.”*  
> — **İbn-i Sînâ**

> *“Evren her an gözlemimize açıktır; fakat onun dilini ve yazıldığı harfleri öğrenmeden anlaşılamaz. O dil matematiktir.”*  
> — **Galileo Galilei**

---

## 🧭 HIZLI ERİŞİM HARİTASI (İÇİNDEKİLER)

| Bölüm | Odak Alanı | Bölüm | Odak Alanı |
| :--- | :--- | :--- | :--- |
| 📜 [Manifesto](#-evrensel-akil-ve-bireysel-egemenlik-manifestosu) | Epistemik vizyon & bireysel egemenlik | 📚 [Akademik Atıf & Katkı](#-akademik-atif-citation) | BibTeX, katkı & MIT lisansı |
| 🏛️ [Polimatlar Panteonu](#%EF%B8%8F-büyük-düşünürler-ve-polimatlar-panteonu-the-polymath-pantheon) | 9 alanda büyük düşünürlerden seçkiler | ⏳ [Medeniyet Kronolojisi](#-epistemik-medeniyet-ve-bilim-kronolojisi) | Antik Çağ'dan Yapay Zeka Çağı'na |
| 🧠 [Zihinsel Modeller](#-zihinsel-modeller-ve-polimatik-düşünce-alet-çantasi) | 16 temel akıl yürütme ve karar modeli | 📜 [10 Epistemik Aksiyom](#-polimatin-10-epistemik-aksiyomu) | Polimatik düşünce ilkeleri |
| 🌟 [Polimat İlkeleri](#-tarihin-büyük-polimatlarinin-zihinsel-ilkeleri) | 6 tarihsel sentez ve düşünce modeli | 🛤️ [Öğrenme Rotaları](#%EF%B8%8F-disiplinlerarasi-polimatik-öğrenme-rotalari) | 6 yüksek kaldıraçlı sentez yolu |
| 📖 [Evrensel Disiplin Matrisi](#-the-universal-discipline-matrix-{total_depts}-bölüm--{total_tiers}-kademe) | 3 sütunlu açık erişim arşivi | 🔬 [{total_monographs} Master Monograf](#-uaos-ileri-akademik-ve-teknolojik-araştirma-monograflari-{total_monographs}-master-eser) | İleri düzey bilimsel araştırmalar |
| ⏱️ [Çalışma Metodolojisi](#-sistematik-öğrenme--bilişsel-kaldiraç-metodolojileri) | Deep Work, PKM, Feynman & haftalık ritim | 🗺️ [Yol Haritası & SSS](#%EF%B8%8F-proje-yol-haritasi-roadmap) | Fazlar, atıf (BibTeX) & katkı |
| 🌐 [Canlı Web Portalı](#-canli-web-portali-astro-starlight) | Astro Starlight, Pagefind & KaTeX | — | — |

---

## 🌐 CANLI WEB PORTALI (ASTRO STARLIGHT)

<div align="center">
  <a href="https://bahattinyunus.github.io/university-courses/">
    <img src="assets/uaos_portal_hero_v6.png" alt="UAOS v5.5 Canlı Astro Starlight Portalı" width="100%" />
  </a>
  <sub><i>Resmi Astro Starlight altyapısı ile yayında: 268+ senkronize akademik sayfa, Pagefind anlık arama ve KaTeX matematik motoru.</i></sub>
</div>

> [!TIP]
> **Canlı Akademik Portal:** **[https://bahattinyunus.github.io/university-courses/](https://bahattinyunus.github.io/university-courses/)**
> GitHub Actions (`.github/workflows/deploy-pages.yml`) her `main` güncellemesinde tüm müfredatı otomatik olarak **Astro 7 + Starlight** ile derleyip GitHub Pages üzerinde yayınlar.

| Portal Bölümü | Canlı Bağlantı | İçerik Kapsamı |
| :--- | :--- | :--- |
| 🏠 **Ana Vitrin & Gözlemevi** | [Portalı Aç →](https://bahattinyunus.github.io/university-courses/) | Etkileşimli başlangıç kartları & genel mimari |
| ⚙️ **UAOS Mimarisi & 7 Kademe** | [Genel Bakış →](https://bahattinyunus.github.io/university-courses/genel-bakis/) | `00–06` protokolü, canlı istatistikler & CLI |
| 🏛️ **21 Tematik Fakülte** | [Fakülteler →](https://bahattinyunus.github.io/university-courses/fakulteler/) | Tüm fakülte portalları & bağlı bölümler |
| 📚 **374 Disiplin Kataloğu** | [Disiplinler →](https://bahattinyunus.github.io/university-courses/disiplinler/) | Tüm akademik disiplinler & amiral işaretleri |
| 📘 **156 Ders Modülü** | [Modüller →](https://bahattinyunus.github.io/university-courses/moduller/) | KaTeX formüllü & Expressive Code'lu dersler |
| 🔬 **50 Araştırma Monografı** | [Monograflar →](https://bahattinyunus.github.io/university-courses/monograflar/) | 21/21 fakülteden ileri araştırma raporları |
| 🛤️ **6 Polimatik Rota** | [Rotalar →](https://bahattinyunus.github.io/university-courses/rotalar/) | Fakülteler arası sentez & uzmanlaşma yolları |
| 🧠 **16 Zihinsel Model & Panteon** | [Modeller →](https://bahattinyunus.github.io/university-courses/zihinsel-modeller/) | Epistemik düşünce araçları & düşünür özdeyişleri |

*Yerel geliştirme için: `python scripts/sync_starlight_site.py` sonrasında `site/` klasöründe `npm install && npm run dev`.*

---

## 📜 EVRENSEL AKIL VE BİREYSEL EGEMENLİK MANİFESTOSU

**University Courses (UC)**; sıradan bir ders notu arşivi veya pasif bir dokümantasyon havuzu değildir. **Yüksek Kaldıraçlı Bireyin (Solopreneur Polymath) Zihinsel Karargâhı, Bilişsel İşletim Sistemi ve Epistemik Sermaye Mimarisi**dir.

Bilginin hızla çoğaldığı ama derinliğin, odaklanmanın ve sentez gücünün aşındığı modern bilgi çağında, asıl üstünlük bilginin ham hacminde değil; onun **bütüncül kavranışında, felsefi temellendirilişinde, zihinsel modellerle sentezlenmesinde ve somut katma değere dönüştürülme mimarisindedir.**

Eğitimi tek tip kalıpların, hantal bürokratik duvarların ve dar uzmanlaşma tuzaklarının ötesine taşıyarak; **İslam Altın Çağı'nın polimatik dehasını, Rönesans'ın evrensel araştırma merakını ve modern bilişim çağının yüksek teknoloji disiplinini** tek bir epistemik çatı altında birleştiriyoruz.

> [!IMPORTANT]
> **Neden Bir "Akademik İşletim Sistemi"?**  
> Geleneksel eğitim modeli bireyi dar bir dikey koridora hapseder. UAOS ise her disiplini aynı 7-kademeli arayüzle (`00-06`) standartlaştırır; böylece bir yazılım mühendisi biyoinformatik veya hukuk teorisine, bir hekim makine öğrenmesi veya sistem mühendisliğine sıfır sürtünmeyle geçiş yapabilir.

---

## 🏛️ BÜYÜK DÜŞÜNÜRLER VE POLİMATLAR PANTEONU (THE POLYMATH PANTHEON)

<div align="center">
  <img src="assets/uaos_polymath_pantheon.jpg" alt="Büyük Düşünürler ve Polimatlar Panteonu" width="100%" />
  <sub><i>Büyük Düşünürler ve Polimatlar Panteonu: Tarihin evrensel dehalarından 9 epistemik alanda seçkin özdeyişler.</i></sub>
</div>

> *“Bütün bilimler birbirine bağlıdır; biri tam kavranmadan diğeri hakkıyla anlaşılamaz.”* — **Roger Bacon**

### 1. 🧪 Bilim, Matematik ve Doğa Felsefesi
*   > *“Matematik, doğanın gizli kalmış armonisini insan aklına tercüme eden ilahi dildir.”* — **Leonhard Euler**
*   > *“Matematik bilimlerin kraliçesi, sayılar teorisi ise matematiğin kraliçesidir.”* — **Carl Friedrich Gauss**
*   > *“Doğa kanunları öylesine kusursuz bir simetriye sahiptir ki, onları keşfetmek adeta bir ibadettir.”* — **Johannes Kepler**
*   > *“Fizikte önemli olan gerçeği bulmaktır, popüler olanı değil.”* — **Richard Feynman**
*   > *“Evren, matematiksel bir düşünceden ibarettir.”* — **Sir James Jeans**
*   > *“Bir kuramın güzelliği, onun doğruluğunun en güçlü kanıtıdır.”* — **Paul Dirac**
*   > *“Matematik esas olarak sabır olayıdır. Ezberleyerek değil, keşfederek anlamak gerekir.”* — **Cahit Arf**
*   > *“Bilim yapmak sadece zeka işi değildir; bilakis büyük bir tutku, disiplin ve fedakarlık gerektirir.”* — **Aziz Sancar**
*   > *“Hayatta hiçbir şeyden korkmayın, yalnızca anlamaya çalışın. Şimdi daha fazlasını anlama ve daha az korkma zamanıdır.”* — **Marie Curie**
*   > *“Bana bir dayanak noktası verin, dünyayı yerinden oynatayım.”* — **Arşimet (Archimedes)**
*   > *“Hakikati arayan kişi, okuduklarına hemen inanmamalı; aksine onları kendi aklı ve deneyiyle acımasızca sınamalıdır.”* — **İbn-i Heysem (Alhazen)**
*   > *“Doğadaki her simetri, arkasında bir korunum yasası gizler.”* — **Emmy Noether**

### 2. 👁️ Epistemoloji, Mantık ve Zihin Mimarisi
*   > *“Zihin doldurulacak bir kap değil, tutuşturulacak bir meşaledir.”* — **Plutarkhos**
*   > *“Mantık, aklı hataya düşmekten koruyan bir terazi ve hakikatin mihenk taşıdır.”* — **İbn-i Sînâ**
*   > *“Aklını kullanma cesaretini göster! (Sapere Aude!)”* — **Immanuel Kant**
*   > *“Şüphe etmek düşünmektir; düşünmek ise var olmaktır.”* — **René Descartes**
*   > *“Dilimin sınırları, zihnimin evrenidir.”* — **Ludwig Wittgenstein**
*   > *“Hakikat arayışı, insanın kendi aklına ve vicdanına borçlu olduğu en asil vazifedir.”* — **İbn Rüşd (Averroes)**
*   > *“Özgürlük, aklın zorunlulukları kavraması ve ona göre eylemesidir.”* — **Baruch Spinoza**
*   > *“Bilim yanılabilir teorilerin cesurca öne sürülmesi ve onların acımasızca sınanması sürecidir.”* — **Karl Popper**
*   > *“Bildiğim tek şey, hiçbir şey bilmediğimdir.”* — **Sokrates**
*   > *“İlim, ilim bilmektir; ilim kendin bilmektir. Sen kendini bilmezsin, ya nice okumaktır.”* — **Yunus Emre**
*   > *“Hayatta en hakiki mürşit ilimdir, fendir.”* — **Mustafa Kemal Atatürk**

### 3. ⚙️ Mühendislik, Sibernetik ve Hesaplama Zekası
*   > *“Makineler düşünebilir mi sorusu, denizaltılar yüzebilir mi sorusu kadar anlamsızdır.”* — **Edsger W. Dijkstra**
*   > *“Geleceği tahmin etmeye çalışma; geleceği kodla ve inşa et.”* — **Alan Kay**
*   > *“Entelektüel bir problemi çözmenin ilk adımı, onu çözülebilir alt bileşenlerine ayırmaktır.”* — **Claude Shannon**
*   > *“Mükemmellik, eklenecek bir şey kalmadığında değil, çıkarılacak bir şey kalmadığında elde edilir.”* — **Antoine de Saint-Exupéry**
*   > *“Bilgisayar bilimi, teleskopun astronomiyle ilişkisi neyse bilgisayarlarla o kadar ilgilidir; asıl mesele hesaplamanın doğasıdır.”* — **Hal Abelson**
*   > *“Yalnızca kısa bir mesafe ilerisini görebiliriz, ama orada yapılması gereken ne çok iş olduğunu açıkça fark ederiz.”* — **Alan Turing**
*   > *“Basit bir mekanizma tasarlamak karmaşık bir mekanizma tasarlamaktan yüz kat daha fazla zeka ister.”* — **El-Cezerî**
*   > *“Mühendislik, kaynakların sınırlı olduğu bir dünyada hayal gücünü gerçeğe dönüştürme disiplinidir.”* — **John von Neumann**
*   > *“Biz makineleri biçimlendiririz, sonra da makineler bizi biçimlendirir.”* — **Norbert Wiener**
*   > *“Analitik Motor, cebirin dokuma tezgahının çiçek ve yaprakları dokuduğu gibi, cebirsel örüntüleri dokur.”* — **Ada Lovelace**
*   > *“Hesaplama sanatının amacı sayılar değil, içgörüdür.”* — **Richard Hamming**
*   > *“Şu an benim zamanım geldiyse, insanlık için tasarladığım her şeyi gerçeğe dönüştüreceğim; gelecek benimdir.”* — **Nikola Tesla**

### 4. ⚔️ Strateji, İrade ve Bilişsel Disiplin (Stoic & Strategic Mastery)
*   > *“Dış olayları kontrol edemezsin, ama kendi zihnini ve tepkilerini her an kontrol edebilirsin.”* — **Marcus Aurelius**
*   > *“Zorluklar olmasaydı, insanın büyüklüğü ve iradesi nasıl ortaya çıkardı?”* — **Epiktetos**
*   > *“Planlar hiçbir şeydir, lakin planlama her şeydir.”* — **Dwight D. Eisenhower**
*   > *“Stratejisi olmayan taktik, yenilgiden önceki son gürültüdür.”* — **Sun Tzu**
*   > *“Kendine hakim olan, tüm dünyaya hakim olur.”* — **Lao Tzu**
*   > *“Bin günlük eğitimle başlarsın, on bin günlük disiplinle ustalaşırsın.”* — **Miyamoto Musashi**
*   > *“Zihni sakinleştirmeden dünyayı fethedemezsiniz; en büyük savaş kendi dürtülerinizle yapılandır.”* — **Seneca**
*   > *“Beni öldürmeyen şey, beni daha güçlü kılar.”* — **Friedrich Nietzsche**
*   > *“Savaşta kuvvetten çok muhakeme, hırstan çok sükunet kazandırır.”* — **Carl von Clausewitz**
*   > *“İmkanın sınırını görmek için imkansızı denemek gerekir.”* — **Fatih Sultan Mehmet**
*   > *“Rüzgar mumu söndürür ama yangını körükler; kırılgan olmayan sistemler kaostan beslenir.”* — **Nassim Nicholas Taleb**

### 5. 🌌 Kozmoloji, Evren ve Varlık Düzeni
*   > *“Bir yerlerde inanılmaz bir şey keşfedilmeyi bekliyor.”* — **Carl Sagan**
*   > *“Evren hakkındaki en anlaşılmaz şey, onun anlaşılabilir olmasıdır.”* — **Albert Einstein**
*   > *“Ayaklarınızın altına değil, yıldızlara bakın. Gördüğünüz şeylerin mantığını anlamaya ve evrenin neden var olduğunu kavramaya çalışın.”* — **Stephen Hawking**
*   > *“Göklerin ilmi aklın kanatlarıdır; insan yıldızlara baktıkça kendi hakiki yerini idrak eder.”* — **Ali Kuşçu**
*   > *“Hakikat zamanın kızıdır; otoritenin değil.”* — **Giordano Bruno**
*   > *“Düşünce, bir kıvılcımdan ibarettir sonsuz karanlıkta; lakin her şeyi aydınlatan da o kıvılcımdır.”* — **Henri Poincaré**
*   > *“Sen okyanusta bir damla değil, bir damlanın içindeki koca okyanussun.”* — **Mevlânâ Celâleddîn-i Rûmî**

### 6. 🎨 Estetik, Sanat ve Yaratıcı Deha
*   > *“Sanat, doğanın gizemlerini keşfetme ve görünmeyeni görünür kılma çabasıdır.”* — **Leonardo da Vinci**
*   > *“Sanat, ruhlarımızdaki günlük hayatın tozunu silip süpürür.”* — **Pablo Picasso**
*   > *“Güzellik, hakikatin parıltısıdır.”* — **Platon**
*   > *“Taşın içindeki heykeli görüyorum; tek yapmam gereken fazlalıkları yontup onu özgür bırakmak.”* — **Michelangelo**
*   > *“Bilmek yetmez, uygulamalıyız. İstemek yetmez, yapmalıyız.”* — **Johann Wolfgang von Goethe**
*   > *“Sanatçı, doğanın kölesi değil, onun sırdaşı ve tamamlayıcısıdır.”* — **John Ruskin**
*   > *“Her bir eserimi, sanki sonsuzluğa mühür vurur gibi sabır, ölçü ve aşkla inşa ettim.”* — **Mimar Sinan**

### 7. 📜 Medeniyet, Tarihsel Dinamikler ve Toplum Kuramı
*   > *“Coğrafya kaderdir; lakin toplumların yükselişi ve çöküşü adalet, asabiyet ve üretim dengesine bağlıdır.”* — **İbn-i Haldun**
*   > *“Tarih, geleceğin haritasını geçmişin ışığıyla çizen en büyük kılavuzdur.”* — **Alexis de Tocqueville**
*   > *“İnsan, kendi yarattığı kurumların tutsağı olmamak için sürekli sorgulayan varlıktır.”* — **Max Weber**
*   > *“İşbölümü ve uzmanlaşma insanlığın zenginliğini artırır; lakin sentez gücü o zenginliğe ruh verir.”* — **Adam Smith**
*   > *“Medeniyetler dışarıdan fethedilmeden önce içeriden çözülürler.”* — **Arnold Toynbee**
*   > *“Geçmişini bilmeyen toplumlar, geleceğin rüzgarında savrulmaya mahkumdur.”* — **Halil İnalcık**

### 8. 🧬 Biyoloji, Yaşamın Kodu ve Adaptasyon
*   > *“Hayatta kalanlar en güçlüler ya da en zekiler değil; değişime en hızlı ayak uydurabilenlerdir.”* — **Charles Darwin**
*   > *“Yaşam, entropinin kaosuna karşı düzen ve bilgi inşa etme sanatıdır.”* — **Erwin Schrödinger**
*   > *“Doğa acele etmez, yine de her şey vaktinde tamamlanır.”* — **Lao Tzu**
*   > *“Hücrelerimizin her birinde milyarlarca yıllık evrimsel mirasın şifresi saklıdır.”* — **Francis Crick**
*   > *“Biyoloji mühendislik haline geldiğinde, yaşamın kendisi programlanabilir bir yazılıma dönüşür.”* — **Jennifer Doudna**

### 9. 🚀 Solopreneur Kaldıraç, Özgün Bilgi ve Bağımsız Üretim
*   > *“İzin gerektirmeyen kaldıraçlar — kod ve medya — siz uyurken bile sizin için çalışan ordulardır.”* — **Naval Ravikant**
*   > *“Dünyadaki en değerli beceri, kimsenin size öğretemeyeceği özgün bilgiyi (specific knowledge) inşa etmektir.”* — **Paul Graham**
*   > *“Alanınızda gerçekten önemli problemler üzerinde çalışmıyorsanız, neden zamanınızı harcıyorsunuz?”* — **Richard Hamming**
*   > *“Rekabet kaybedenler içindir; gerçek değer, kimsenin inşa etmeye cesaret edemediği tekil sentezlerden doğar.”* — **Peter Thiel**
*   > *“Aletleriniz zihninizin bisikleti olduğunda, tek bir birey koca bir enstitüye bedel olur.”* — **Steve Jobs**

---

## ⏳ EPİSTEMİK MEDENİYET VE BİLİM KRONOLOJİSİ

<div align="center">
  <img src="assets/uaos_civilization_timeline.jpg" alt="Epistemik Medeniyet ve Bilim Kronolojisi" width="100%" />
  <sub><i>Antik Çağ'dan Polimatik Yapay Zeka Çağı'na kesintisiz 5.000 yıllık bilim ve medeniyet nehri.</i></sub>
</div>

UAOS bilgi mimarisi, insanlığın beş bin yıllık birikimini kesintisiz bir akıl zinciri olarak görür:

| Dönem | Tarih Aralığı | Epistemik Kırılma | Öncü Polimatlar & Kurumlar |
| :--- | :---: | :--- | :--- |
| **Antik Çağ & Klasik Bilgelik** | MÖ 3000 – MS 500 | Geometri, biçimsel mantık, tıp etiği, devlet felsefesi | Thales, Pisagor, Hipokrat, Sokrates, Platon, Aristoteles, Öklid, Arşimet |
| **İslam Altın Çağı & Beytü'l-Hikme** | 8. – 14. Yüzyıl | Cebir, algoritmik düşünce, deneysel optik, sibernetik mekanizmalar, tarih sosyolojisi | El-Hârizmî, El-Kindî, El-Fârâbî, İbn-i Heysem, El-Bîrûnî, İbn-i Sînâ, El-Cezerî, İbn-i Haldun |
| **Rönesans & Bilimsel Devrim** | 15. – 17. Yüzyıl | Gözlemsel astronomi, kalkülüs, mekanik yasalar, sanat-bilim sentezi | Ali Kuşçu, Leonardo da Vinci, Mimar Sinan, Kopernik, Galileo, Kepler, Descartes, Newton, Leibniz |
| **Aydınlanma & Endüstriyel Çağ** | 18. – 19. Yüzyıl | Termodinamik, elektromanyetizma, evrim teorisi, modern kimya ve iktisat | Euler, Gauss, Lavoisier, Faraday, Maxwell, Darwin, Mendel, Ada Lovelace, Nikola Tesla |
| **Kuantum & Bilişim Çağı** | 20. Yüzyıl | Görelilik, kuantum mekaniği, hesaplama kuramı, enformasyon teorisi, moleküler biyoloji | Einstein, Dirac, Turing, von Neumann, Shannon, Wiener, Feynman, Cahit Arf, Aziz Sancar |
| **Polimatik Yapay Zeka Çağı (UAOS)** | 21. Yüzyıl | Büyük dil modelleri, nöroteknoloji, sentetik biyoloji, kuantum hesaplama ve bireysel kaldıraç | Açık bilim toplulukları, otonom araştırma sistemleri ve Solopreneur Polymath mimarisi |

---

## 🌟 TARİHİN BÜYÜK POLİMATLARININ ZİHİNSEL İLKELERİ

Evrensel dehaların düşünme ve üretme yöntemleri, bu repo mimarisinin ilham kaynağıdır:

```mermaid
graph TD
    subgraph "Leonardo da Vinci Prensipleri"
        L1["Curiosità<br/>(Doyumsuz Merak)"]
        L2["Dimostrazione<br/>(Deneyimle Sınama)"]
        L3["Sensazione<br/>(Duyusal Keskinlik)"]
        L4["Sfumato<br/>(Belirsizliği Kucaklama)"]
        L5["Arte/Scienza<br/>(Mantık & Hayal Dengesi)"]
        L6["Corporalita<br/>(Beden & Zihin Uyumu)"]
        L7["Connessione<br/>(Sistemik Bağlantısallık)"]
    end
```

*   **1. Leonardo da Vinci Modeli (Bütüncül Görsel & Mekanik Zeka):**
    *   *Curiosità:* Yaşam boyu kesintisiz öğrenme ve çocuksu merakı kaybetmeme.
    *   *Dimostrazione:* Bilgiyi deneyim ve pratik aracılığıyla test etme; dogmaları reddetme.
    *   *Connessione:* Görünüşte alakasız alanlar (anatomi, hidrolik, resim, müzik, harp sanatı) arasında yapısal örüntüler kurma.
*   **2. İbn-i Sînâ Modeli (Ansiklopedik Epistemoloji & Sentez):**
    *   Tıbbi gözlem ile Aristo mantığını ve metafiziği sentezleyerek dönemin tüm bilgisini *El-Kânûn fî't-Tıbb* ve *Kitâbü'ş-Şifâ* ile modülerleştirdi.
*   **3. El-Bîrûnî Modeli (Karşılaştırmalı Ampirik Doğrulama):**
    *   Astronomi, jeodezi, farmakoloji ve kültür tarihini önyargısız gözlem, hassas ölçüm ve çapraz kaynak doğrulamasıyla birleştirdi.
*   **4. Gottfried Wilhelm Leibniz Modeli (Evrensel Karakteristika):**
    *   Matematiksel kalkülüsü, felsefi monadolojiyi ve ikili sayı sistemini (binary) tek bir evrensel sembolik dil potasında eritti.
*   **5. Johann Wolfgang von Goethe Modeli (Morfolojik Düşünce):**
    *   Edebiyat şaheserleri üretirken aynı zamanda bitki morfolojisi, anatomi ve renk teorisi üzerine çığır açan bilimsel eserler verdi.
*   **6. Nikola Tesla Modeli (Zihinsel Simülasyon & Prototipleme):**
    *   Fikirleri fiziksel olarak üretmeden önce zihninde 3 boyutlu çalıştırıp aşınma paylarına kadar test etme yeteneği.

---

## 🧠 ZİHİNSEL MODELLER VE POLİMATİK DÜŞÜNCE ALET ÇANTASI

<div align="center">
  <img src="assets/uaos_mental_models.jpg" alt="Zihinsel Modeller ve Polimatik Düşünce Alet Çantası" width="100%" />
  <sub><i>Polimatik Düşünce Alet Çantası: İlk İlkeler prizması, Bayesci denge ve ikinci dereceden etki dalgaları.</i></sub>
</div>

Modern polimatın karar alma, problem çözme ve sistem tasarımı için kullandığı 16 temel akıl yürütme modeli:

| # | Zihinsel Model | Açıklama | Temsilci Düşünür |
| :---: | :--- | :--- | :--- |
| **01** | **First Principles (İlk İlkeler)** | Bir problemi kabullerden değil, temel doğa gerçeklerinden sıfırdan kurma | Aristoteles, Elon Musk |
| **02** | **Second-Order Thinking** | "Ve sonra ne olacak?" sorusuyla kararların dolaylı ve uzun vadeli sonuçlarını analiz etme | Howard Marks, Frédéric Bastiat |
| **03** | **Inversion (Tersine Çevirme)** | Başarıyı nasıl elde edeceğini değil, başarısızlıktan nasıl kaçınacağını planlama | Carl Jacobi, Charlie Munger |
| **04** | **Systems Thinking (Sistem Düşüncesi)** | Parçaları tekil değil, geri besleme döngüleri ve gecikmeler üzerinden anlama | Norbert Wiener, Donella Meadows |
| **05** | **Occam's Razor (Ockham'ın Usturası)** | Eşit geçerlilikteki hipotezlerden en az varsayım içerenini tercih etme | William of Ockham |
| **06** | **Antifragility (Antikırılganlık)** | Şok, belirsizlik ve stres altında kırılmak yerine güçlenen yapılar inşa etme | Nassim Nicholas Taleb |
| **07** | **Pareto İlkesi (80/20 Kuralı)** | Sonuçların %80'inin girdilerin %20'sinden kaynaklandığı yüksek kaldıraç odağı | Vilfredo Pareto |
| **08** | **Circle of Competence** | Gerçekte bildiğin ile bildiğini sandığın arasındaki sınırı dürüstçe çizme | Warren Buffett, Richard Feynman |
| **09** | **Bayesian Updating** | Yeni kanıtlar geldikçe inanç ve hipotez olasılıklarını sistematik olarak güncelleme | Thomas Bayes, Pierre-Simon Laplace |
| **10** | **Game Theory & Nash Dengesi** | Çok aktörlü stratejik ortamlarda teşvikleri ve denge noktalarını modelleme | John von Neumann, John Nash |
| **11** | **Entropi & Termodinamik Sınır** | Her sistemin bakım ve enerji girişi olmadan düzensizliğe sürüklendiğini kavrama | Rudolf Clausius, Ludwig Boltzmann |
| **12** | **Lindy Etkisi** | Yüzyıllardır ayakta kalan fikir, kitap ve ilkelerin gelecekte de kalıcı olma olasılığı | Benoit Mandelbrot, Nassim Taleb |
| **13** | **Harita Bölge Değildir** | Her model ve soyutlama gerçeğin basitleştirilmiş bir temsilidir; sınırları unutulmamalıdır | Alfred Korzybski |
| **14** | **Chesterton'ın Çiti** | Bir kurumun veya kuralın neden var olduğunu anlamadan onu yıkmaktan kaçınma | G. K. Chesterton |
| **15** | **Kaldıraç ve Bileşik Etki** | Kod, medya, bilgi ve sermayenin zaman içinde üstel büyüme üreten bileşik dinamikleri | Arşimet, Naval Ravikant |
| **16** | **Yanlışlanabilirlik (Falsifiability)** | Bir iddianın bilimsel olabilmesi için hangi deneyle çürütülebileceğinin tanımlı olması | Karl Popper |

---

## 📜 POLİMATIN 10 EPİSTEMİK AKSİYOMU

1. **Aksiyom I — Evrensel Bütünlük:** Hiçbir disiplin izole bir ada değildir; tüm bilimler, sanatlar ve teknikler aynı hakikat ağacının dallarıdır.
2. **Aksiyom II — İlk Prensipler Sadakati:** Ezberlenmiş analogiler yerine sistemin en temel aksiyomlarına inerek düşünün.
3. **Aksiyom III — Bimodal Yetkinlik:** Sol beynin analitik kesinliği (kod, matematik, fizik) ile sağ beynin sentetik derinliğini (felsefe, estetik, dil) birleştirin.
4. **Aksiyom IV — Yüksek Kaldıraç:** Zamanınızı sıfır marjinal maliyetle çoğaltılabilen bilgi, kod, medya ve sistem sermayesine yatırın.
5. **Aksiyom V — Antikırılgan Zihin:** Hataları felaket değil, veri kaynağı olarak konumlandırın; belirsizlikten güç kazanın.
6. **Aksiyom VI — Pratik Olmayan Bilgi Ölüdür:** Sadece tüketici değil, daima prototipleyen, üreten ve inşa eden bir solopreneur olun.
7. **Aksiyom VII — Zihinsel Netlik ve Sadelik:** Bir fikri 10 yaşındaki bir çocuğa basitçe anlatamıyorsanız, onu henüz tam kavramamışsınızdır.
8. **Aksiyom VIII — Stoik Zihinsel Hakimiyet:** Dış gürültüyü, sosyal onay arayışını ve geçici dikkat tuzaklarını susturun; derin odaklanmaya (Deep Work) sığının.
9. **Aksiyom IX — Sürekli Not Alma ve İkinci Beyin:** Zihninizi depolama alanı değil, fikir üretme fabrikası olarak kullanın; bilginizi bağlamsal bir ağda arşivleyin.
10. **Aksiyom X — Alçakgönüllü Merak:** Ne kadar çok bilirseniz bilin, bilmediklerinizin okyanusunda bir damla olduğunuzu unutmayın.

---

## 🛤️ DİSİPLİNLERARASI POLİMATİK ÖĞRENME ROTALARI

<div align="center">
  <img src="assets/uaos_learning_tracks.jpg" alt="Disiplinlerarası Polimatik Öğrenme Rotaları" width="100%" />
  <sub><i>Disiplinlerarası Polimatik Öğrenme Rotaları: 6 yüksek kaldıraçlı sentez yolunun göksel yıldız haritası.</i></sub>
</div>

Tek bir fakülteye sıkışmadan, yüksek kaldıraçlı sentez becerisi kazanmak isteyenler için UAOS içindeki doğrudan bağlantılı 6 örnek polimatik rota:

| Rota | Hedef Profil | Önerilen Disiplin Zinciri (Doğrudan Erişim) |
| :--- | :--- | :--- |
| **🤖 1. Yapay Zeka & Bilişsel Sistemler** | AI Mimarisi & AGI Araştırmacısı | [Matematik](./temel_bilimler/matematik/) ➔ [Bilgisayar Müh.](./meta_muhendislik/bilgisayar_muhendisligi/) ➔ [Yapay Zeka & Veri Müh.](./meta_muhendislik/yapay_zeka_ve_veri_muhendisligi/) ➔ [BCI](./ozel_arastirma_alanlari/bci/) ➔ [Psikoloji](./sosyal_ve_beseri_bilimler/psikoloji/) ➔ [Felsefe](./sosyal_ve_beseri_bilimler/felsefe/) |
| **🚀 2. Uzay, Havacılık & İleri Enerji** | Derin Teknoloji (Deep-Tech) Mühendisi | [Fizik](./temel_bilimler/fizik/) ➔ [Astronomi & Uzay](./temel_bilimler/astronomi_ve_uzay_bilimleri/) ➔ [Havacılık & Uzay Müh.](./meta_muhendislik/havacilik_ve_uzay_muhendisligi/) ➔ [Kontrol & Otomasyon](./meta_muhendislik/kontrol_ve_otomasyon_muhendisligi/) ➔ [Nükleer Enerji](./meta_muhendislik/nukleer_enerji_muhendisligi/) ➔ [Uzay Madenciliği](./ozel_arastirma_alanlari/uzay_madenciligi_ve_lojistigi/) |
| **🛡️ 3. Siber Egemenlik & Stratejik Savunma** | Siber Savunma & Kriptografi Uzmanı | [Yazılım Müh.](./meta_muhendislik/yazilim_muhendisligi/) ➔ [Siber Güvenlik Müh.](./meta_muhendislik/siber_guvenlik_muhendisligi/) ➔ [Kuantum Kriptografi](./ozel_arastirma_alanlari/kuantum_iletisim_ve_kriptografi/) ➔ [Elektronik Harp](./askeri_bilimler_ve_savunma_teknolojileri/siber_savunma_ve_elektronik_harp/) ➔ [OSINT İleri](./ozel_arastirma_alanlari/osint_ileri_seviye/) ➔ [Hukuk & AI Etiği](./ozel_arastirma_alanlari/hukuk_ve_ai_etigi/) |
| **🧬 4. Biyoteknoloji & Longevity** | Hesaplamalı Biyoloji & Hassas Tıp | [Biyoloji](./temel_bilimler/biyoloji/) ➔ [Kimya](./temel_bilimler/kimya/) ➔ [Moleküler Biyoloji](./saglik/molekuler_biyoloji_ve_genetik/) ➔ [Biyoinformatik](./ozel_arastirma_alanlari/biyoinformatik/) ➔ [Biyomedikal Müh.](./meta_muhendislik/biyomedikal_muhendisligi/) ➔ [Bio-Hacking & Longevity](./ozel_arastirma_alanlari/bio_hacking_ve_longevity/) ➔ [Tıp](./saglik/tip/) |
| **💼 5. Solopreneur Kaldıraç & Fintek** | Bağımsız Kurucu & Sistem Stratejisti | [İktisat](./sosyal_ve_beseri_bilimler/iktisat/) ➔ [Finans Müh.](./meta_muhendislik/finans_muhendisligi/) ➔ [Fintek AI](./ozel_arastirma_alanlari/fintek_ai/) ➔ [Blokzincir & Web3](./ozel_arastirma_alanlari/blokzincir_ve_web3/) ➔ [Monk Mode](./meta_yetkinlikler_ve_gelisim/monk_mode_disiplin_sistemi/) ➔ [Müzakere & İkna](./meta_yetkinlikler_ve_gelisim/muzakere_ve_ikna_sanati/) |
| **🏛️ 6. Medeniyet, Estetik & Mekân** | Tasarım Filozofu & Kültürel Mimar | [Tarih](./sosyal_ve_beseri_bilimler/tarih/) ➔ [Zihin Mimarisi](./epistemik/zihin_mimarisi/) ➔ [Mimarlık](./mimarlik_ve_tasarim/mimarlik/) ➔ [Şehir & Bölge Planlama](./mimarlik_ve_tasarim/sehir_ve_bolge_planlama/) ➔ [Endüstriyel Tasarım](./mimarlik_ve_tasarim/endustriyel_tasarim/) ➔ [Sanat Tarihi](./sosyal_ve_beseri_bilimler/sanat_tarihi/) |

---

## 📖 THE UNIVERSAL DISCIPLINE MATRIX ({total_depts} BÖLÜM / {total_tiers} KADEME)

<div align="center">
  <img src="assets/uaos_discipline_matrix.jpg" alt="Evrensel Disiplin Matrisi — Göksel Kütüphane Mandalası" width="100%" />
  <sub><i>Evrensel Disiplin Matrisi: {total_containers} tematik konteyneri ve {total_depts} disiplini tek merkezde birleştiren göksel kütüphane.</i></sub>
</div>

Tüm akademik ve profesyonel disiplinler açık, doğrudan erişilebilir ve yapılandırılmış 3-sütunlu ızgarada listelenmiştir.

</div>

"""

    # Build container sections
    body = ""
    for folder in CANONICAL_CONTAINERS:
        meta = CONTAINER_META[folder]
        title = meta['title']
        quotes = meta['quotes']
        container_path = os.path.join(ROOT_DIR, folder)
        if not os.path.exists(container_path):
            continue

        depts = sorted([d for d in os.listdir(container_path) if os.path.isdir(os.path.join(container_path, d)) and not d.startswith('.')])
        if not depts:
            continue

        section = f"### {title} ({len(depts)} Alan)\n\n"
        for q in quotes:
            section += f"> *{q}*\n\n"

        section += "|   |   |   |\n"
        section += "| :--- | :--- | :--- |\n"

        cols = 3
        for i in range(0, len(depts), cols):
            row_depts = depts[i:i+cols]
            row_cells = []
            for d in row_depts:
                dept_name = format_dept_name(d)
                link = f"[{dept_name}](./{folder}/{d}/)"
                row_cells.append(link)
            while len(row_cells) < cols:
                row_cells.append(" ")
            section += f"| {' | '.join(row_cells)} |\n"

        section += "\n---\n\n"
        body += section

    footer = f"""## 🔬 UAOS İLERİ AKADEMİK VE TEKNOLOJİK ARAŞTIRMA MONOGRAFLARI ({total_monographs} MASTER ESER)

<div align="center">
  <img src="assets/uaos_monographs_lab.jpg" alt="UAOS İleri Araştırma Laboratuvarı" width="100%" />
  <sub><i>UAOS Sınır Araştırma Laboratuvarı: Kuantum hesaplama, CRISPR/biyoloji ve yapay zeka monografları.</i></sub>
</div>

Her biri alanın en ileri matematiksel, algoritmik ve kuramsal sınırlarını ele alan, LaTeX denklemleri, Mermaid mimari diyagramları, kanonik kaynakçalar ve somut referans algoritmalar içeren {total_monographs} başyapıt araştırma monografı:

| No | Araştırma Monografı | Disiplin & Konteyner | Odak Alanı & Temel Modeller |
| :---: | :--- | :--- | :--- |
{monographs_table}

---

<div align="center">

## 🧠 SİSTEMATİK ÖĞRENME & BİLİŞSEL KALDIRAÇ METODOLOJİLERİ

<div align="center">
  <img src="assets/uaos_cognitive_leverage.jpg" alt="Sistematik Öğrenme ve Bilişsel Kaldıraç" width="100%" />
  <sub><i>Bilişsel Kaldıraç Mimarisi: Arşimet kaldıracı, Zettelkasten bilgi ağı ve derin odaklanma disiplini.</i></sub>
</div>

Bu kütüphanedeki verimi en üst düzeye çıkarmak için kanıtlanmış bilişsel metodolojileri uygulayın:

*   **Zettelkasten & İkinci Beyin (PKM):** Notlarınızı izole depolamak yerine çift yönlü bağlantılarla (bidirectional links) birbirine bağlayarak disiplinlerarası yeni sentezler üretin.
*   **Feynman Tekniği:** Bir konuyu gerçekten anlamak için, onu en temel diliyle, analojilerle ve karmaşık terimlerden arındırarak 10 yaşındaki birine anlatır gibi açıklayın.
*   **Aralıklı Tekrar (Spaced Repetition & Anki):** Belleğin Ebbinghaus unutma eğrisini yenmek için bilgiyi genişleyen zaman aralıklarında aktif olarak geri çağırın (active recall).
*   **İlk Prensiplerden Çözümleme (First Principles):** Karmaşık sistemleri en temel doğrularına ve fizik kanunlarına indirgeyip sıfırdan inşa edin.
*   **Derin Çalışma (Deep Work & Monk Mode):** Dikkat dağıtıcı uyaranları tamamen susturarak bilişsel akış (Flow State) durumunda kesintisiz odak blokları oluşturun.
*   **Solopreneur Kaldıraç Matrisi:** Öğrendiğiniz her soyut teoriyi, sıfır marjinal maliyetle çoğaltılabilen yazılıma, açık kaynak araca veya dijital esere dönüştürün.

### ⏱️ Haftalık Polimatik Çalışma Ritmi (Örnek Şablon)

| Zaman Bloğu | Odak Modu | UAOS Kademesi | Somut Üretim Hedefi |
| :--- | :--- | :---: | :--- |
| **Pazartesi – Çarşamba (Sabah)** | Deep Work (90+90 dk) | `01` – `02` | Ana dikey disiplinde kuram, problem çözümü ve kod/laboratuvar pratiği |
| **Perşembe – Cuma (Sabah)** | Sentez & Prototipleme | `03` – `04` | Açık kaynak PoC, simülasyon veya araştırma monografı taslağı |
| **Cumartesi (Sabah)** | Yatay Polimatik Keşif | `00` – `01` | İkincil bir fakülteden (felsefe, hukuk, biyoloji, iktisat) çapraz okuma |
| **Pazar (Akşam)** | Arşivleme & Retrospektif | `05` – `06` | Zettelkasten bağlantıları, Anki kartları ve haftalık bilgi denetimi |

### 🏛️ Uzmanlık Geometrisi & 4 Kaldıraç Katmanı

| Uzmanlık Profili | Yapısı | UAOS Karşılığı | Stratejik Avantajı |
| :--- | :--- | :--- | :--- |
| **I-Tipi (Dar Uzman)** | Tek dikey sütun | 1 Disiplin (`00–06`) | Standart kurumsal rol; teknolojik kırılmalara karşı kırılgan |
| **T-Tipi (Genelci Uzman)** | 1 derin dikey + geniş yatay | 1 Ana + 5 Yardımcı (`00–01`) | Disiplinlerarası iletişim ve sistem mimarisi kurma gücü |
| **Π-Tipi (Çift Çekirdekli Polimat)** | 2 derin dikey + geniş yatay | 2 Tam Disiplin (`00–06`) + Sentez | Alanların kesişiminde tekel değer üretimi (ör. Yapay Zeka × Biyoloji) |
| **M-Tipi (Solopreneur Polymath)** | Çoklu derin sütun + otomasyon | 3+ Disiplin + CLI & Araştırma | Tek başına bir Ar-Ge enstitüsü ve ürün stüdyosu ölçeğinde çıktı |

> [!NOTE]
> **4 Kaldıraç Katmanı:** Bilgi tek başına statiktir; kaldıraçla birleştiğinde üstel etki doğurur. UAOS çıktılarınızı şu dört eksende somutlaştırın: **1) Kod & Otomasyon** (sıfır marjinal maliyetli yazılımlar), **2) Açık Bilim & Medya** (monograflar, teknik makaleler, eğitim serileri), **3) Epistemik Sermaye** (Zettelkasten ağları ve patent/standart üretimi), **4) Topluluk & Kurumsal Mimari** (açık kaynak ekosistemler).

---

## 🗺️ PROJE YOL HARİTASI (ROADMAP)

- [x] **Faz 1:** Temel mühendislik ve bilim disiplinlerinin 7-kademeli iskeletinin oluşturulması.
- [x] **Faz 2:** Universal Discipline Matrix ({total_depts} Akademik Alan / {total_tiers} Kademe) entegrasyonu.
- [x] **Faz 3:** CI/CD otomatik repo bütünlüğü ve indeks doğrulama test hattı (`.github/workflows/validate.yml`).
- [x] **Faz 4:** Polimatik zihinsel modeller, düşünürler panteonu ve felsefi aksiyomların mimariye kazandırılması.
- [x] **Faz 5:** İnteraktif CLI arama ve ağaç görselleştirme motoru (`scripts/search_curriculum.py`) ve {total_monographs} derin akademik araştırma monografı (`assets/curriculum_index.json`).
- [x] **Faz 6:** Resmi **Astro Starlight** (`site/`) portal mimarisi, Pagefind tam metin arama, KaTeX formül işleme, 21/21 fakülte kapsayan {total_monographs} Master Araştırma Monografı ve otomatik konteyner portalları.
- [x] **Faz 7:** 21/21 fakültede 7/7 tam kademeli (`00–06`) {full_tier_depts} amiral portal, {total_course_modules} ders modülü, v5.5 Bilgi Gezgini ve gelişmiş CLI modül arama motoru.
- [ ] **Faz 8:** Uluslararası çok dilli (EN/TR) akademik genişleme — İngilizce genel bakış ([README.en.md](./README.en.md)) yayında; uluslararası seminer serileri ve bölüm çevirileri devam ediyor.

---

## ❓ SIKÇA SORULAN SORULAR (SSS)

<details open>
<summary><b>1. Neden bu kadar geniş ve çok disiplinli bir yapı kuruldu?</b></summary>
<br/>
Gerçek dünya ve çığır açan keşifler tek bir alana sıkışmış değildir. Tıbbı yapay zekayla, hukuku bilişimle, mühendisliği felsefeyle sentezleyebilen <b>"T-Tipi"</b>, <b>"Π-Tipi"</b> ve <b>"M-Tipi"</b> polimat zihinler geleceğin egemen bireyleri olacaktır.
</details>

<details>
<summary><b>2. İçerikler tamamen açık kaynak ve ücretsiz mi?</b></summary>
<br/>
Evet, tüm sistem <b>MIT Lisansı</b> altında korunmakta olup, bilgiye erişim evrensel bir insanlık hakkıdır.
</details>

<details>
<summary><b>3. Bir disiplini çalışırken 7 kademeyi nasıl takip etmeliyim?</b></summary>
<br/>
<code>00</code> ile terminoloji ve dil hazırlığını tamamlayın; <code>01</code> ve <code>02</code> ile teorik ve çekirdek müfredatı hazmedin; <code>03</code> ile niş alanlarda derinleşip <code>04</code> ve <code>06</code> ile somut açık kaynak projeler ve endüstriyel sertifikasyonlarla süreci taçlandırın.
</details>

<details>
<summary><b>4. CLI araçlarını çalıştırmak için ekstra paket kurmam gerekiyor mu?</b></summary>
<br/>
Hayır. <code>scripts/search_curriculum.py</code> ve <code>scripts/manage_repo.py</code> yalnızca Python standart kütüphanesi ile çalışacak şekilde sıfır bağımlılıkla (zero-dependency) tasarlanmıştır.
</details>

<details>
<summary><b>5. Yeni bir disiplin veya araştırma monografı nasıl ekleyebilirim?</b></summary>
<br/>
İlgili disiplinin <code>04_Arastirma_ve_Bitirme/</code> klasörüne <code>arastirma_&lt;konu&gt;.md</code> formatında monografınızı ekledikten sonra <code>python scripts/manage_repo.py --build-all</code> komutunu çalıştırarak tüm indeksleri ve bütünlük testlerini güncelleyip Pull Request gönderebilirsiniz.
</details>

<details>
<summary><b>6. Bu depoyu Obsidian veya Notion gibi İkinci Beyin (PKM) araçlarıyla kullanabilir miyim?</b></summary>
<br/>
Evet. Depo tamamen düz Markdown (<code>.md</code>) dosyalarından oluştuğu için doğrudan bir Obsidian kasası (Vault) olarak açılabilir, graf görünümünde (Graph View) gezilebilir ve kişisel notlarınızla çatallanarak (fork) özelleştirilebilir.
</details>

<details>
<summary><b>7. Akademik çalışmalarımda UAOS'a nasıl atıf verebilirim?</b></summary>
<br/>
Depo kök dizinindeki <a href="./CITATION.cff">CITATION.cff</a> dosyasını veya aşağıdaki BibTeX kaydını doğrudan kullanabilirsiniz.
</details>

---

## 📚 AKADEMİK ATIF (CITATION)

Bu akademik işletim sistemini, müfredat mimarisini veya araştırma monograflarını çalışmalarınızda kullanırsanız aşağıdaki şekilde atıf verebilirsiniz:

```bibtex
@dataset{{cetin_2026_uaos,
  author       = {{Çetin, Bahattin Yunus}},
  title        = {{University Courses (UC): Evrensel Akademik İşletim Sistemi \\& Solopreneur Bilgi Mimarisi}},
  year         = {{2026}},
  version      = {{5.5.0}},
  publisher    = {{GitHub}},
  url          = {{https://github.com/bahattinyunus/university-courses}},
  license      = {{MIT}}
}}
```

---

## 🤝 KATKIDA BULUNMA
Bu kütüphane kolektif aklın ve açık bilimin bir tezahürü olarak büyümektedir. Katkı sağlamak için [CONTRIBUTING.md](./CONTRIBUTING.md) rehberini inceleyebilir ve Pull Request gönderebilirsiniz. Topluluk normları için [CODE_OF_CONDUCT.md](./CODE_OF_CONDUCT.md) belgesine bakabilirsiniz.

---

## ⚖️ YASAL YÖNETİŞİM VE LİSANS
Bu proje **MIT Lisansı** altında lisanslanmıştır. Bilgi insanlığın ortak mirasıdır. Detaylar için [LICENSE](./LICENSE) dosyasına göz atabilirsiniz.

**Mimari ve Tasarım**  
### Bahattin Yunus Çetin  
*Yazılım Mühendisi & Araştırmacı*

[![LinkedIn](https://img.shields.io/badge/LinkedIn-0077B5?style=for-the-badge&logo=linkedin&logoColor=white)](https://linkedin.com/in/bahattinyunuscetin) 
[![GitHub](https://img.shields.io/badge/GitHub-100000?style=for-the-badge&logo=github&logoColor=white)](https://github.com/bahattinyunus)
[![Arat Dynamics](https://img.shields.io/badge/Arat_Dynamics-06111F?style=for-the-badge&logo=github&logoColor=E2B86B)](https://github.com/ARAT-DYNAMICS)

---
> *“Bilgi arayışı; merakla beslenen, akılla terbiye edilen ve hakikatle taçlanan sonu olmayan kutlu bir yolculuktur.”*

<br/>

<!-- ARAT-DYNAMICS-BRAND -->
<a href="https://github.com/ARAT-DYNAMICS">
  <img src="assets/arat-dynamics-footer.svg" width="100%" alt="University Courses (UAOS) — Arat Dynamics" />
</a>
<br/>
<sub>
  <a href="https://github.com/ARAT-DYNAMICS"><strong>Arat Dynamics</strong></a> ·
  <a href="https://github.com/bahattinyunus"><strong>Bahattin Yunus ÇETİN</strong></a> ·
  Building What Comes Next · © 2024–2026 Evrensel Akademik İşletim Sistemi (UAOS) ·
  <a href="#readme">↑ Başa Dön</a>
</sub>
<!-- /ARAT-DYNAMICS-BRAND -->

</div>
"""

    full_content = header + body + footer

    with open(os.path.join(ROOT_DIR, 'readme.md'), 'w', encoding='utf-8') as f:
        f.write(full_content)

    print(f"readme.md generated successfully. Total: {total_containers} containers, {total_depts} depts, {total_tiers} tiers, {total_course_modules} modules, {total_monographs} monographs.")

if __name__ == "__main__":
    generate_encyclopedic_readme()
