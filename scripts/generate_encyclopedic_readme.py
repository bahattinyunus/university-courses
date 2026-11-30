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

ROOT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Containers mappings with titles and 5 comprehensive quotes
CONTAINERS = {'askeri_bilimler_ve_savunma_teknolojileri': {'quotes': ['“En büyük zafer, savaşmadan kazanılan zaferdir; strateji kuvvetten, akıl silahtan üstündür.” — **Sun Tzu**', '“Savaş, siyasetin başka araçlarla devamıdır; hazırlıklı olan milletler barışın teminatıdır.” — **Carl von Clausewitz**', '“Cesaret tehlike karşısında aklın sükunetini korumasıdır.” — **Plutarkhos**', '“Kılıç kınındayken de caydırıcı olmalıdır; stratejist savaşı başlamadan zihninde bitirir.” — **Miyamoto Musashi**', '“Hatt-ı müdafaa yoktur, sath-ı müdafaa vardır. O satıh bütün vatandır.” — **Mustafa Kemal Atatürk**'], 'title': '⚔️ Savunma Sanayii, Harp Doktrini & Askeri Strateji'}, 'edebiyat_ve_diller': {'quotes': ['“Dilimin sınırları, dünyamın sınırlarıdır; kelimeler düşüncenin yaşayan heykelleridir.” — **Ludwig Wittgenstein**', '“Bir dili bilmek bir insan olmaktır, iki dil bilmek iki insan olmaktır.” — **Johann Wolfgang von Goethe**', '“Kitaplar, zamanın dalgaları üzerinde yüzen ve nesilden nesle değer taşıyan düşünce gemileridir.” — **Francis Bacon**', '“Dil, insan zihninin sonsuz sayıda düşünceyi sınırlı sayıda sesle ifade etme mucizesidir.” — **Noam Chomsky**', '“Okumak, geçmiş yüzyılların en erdemli insanlarıyla sohbet etmektir.” — **René Descartes**'], 'title': '📚 Filoloji, Dilbilim & Dünya Edebiyatı'}, 'epistemik': {'quotes': ['“Bilgi bir ışıktır; onu samimiyetle arayan zihin karanlıkta kalmaz. Hakikatin peşinde olmak en yüce insanlık görevidir.” — **El-Bîrûnî**', '“Bütün insanlar doğal olarak bilmek isterler. Bilgelik, ilk ilkelerin ve nedenlerin bilimidir.” — **Aristoteles**', '“Kendini bilmek, tüm bilgeliğin başlangıcıdır.” — **Sokrates**', '“Hakikat akılla keşfedilir; mantık ise o hakikatin yol gösterici feneridir.” — **İbn Rüşd (Averroes)**', '“Düşünceler kavramlar olmaksızın boş, sezgiler kavramlar olmaksızın kördür.” — **Immanuel Kant**'], 'title': '👁️ Epistemik Vizyon & Bilgi Felsefesi'}, 'genel': {'quotes': ['“Bütün büyük işler, küçük ve disiplinli adımların kararlılıkla bir araya gelmesiyle gerçekleşir.” — **Vincent van Gogh**', '“Damlayan su taşı deler; gücünden değil, sürekliliğinden.” — **Ovidius**', '“Yolculuğun kendisi varış noktasından daha öğreticidir.” — **Konfüçyüs**', '“Kendi başına düşünmeyi öğrenmemiş insan, başkalarının fikirlerinin hamalı olur.” — **Arthur Schopenhauer**', '“Dünyada en güç şey, insanın kendini bilmesi ve tanımasıdır.” — **Thales**'], 'title': '📂 Genel Metodoloji, Arşiv & Ortak Alanlar'}, 'guzel_sanatlar': {'quotes': ['“Sanat, doğanın gizemlerini keşfetme ve görünmeyeni görünür kılma çabasıdır.” — **Leonardo da Vinci**', '“Sanat, ruhlarımızdaki günlük hayatın tozunu silip süpürür.” — **Pablo Picasso**', '“Güzellik, hakikatin parıltısıdır.” — **Platon**', '“Sanatçı olmak, kendi gözleriyle görmek ve kalbiyle hissetmektir.” — **Auguste Rodin**', '“Sanat, insanın doğayla kurduğu en derin ve en kutsal diyalogdur.” — **John Ruskin**'], 'title': '🖼️ Güzel Sanatlar, Estetik & Görsel Kültür'}, 'hukuk_bilimi': {'quotes': ['“Adalet mülkün temelidir; hukukun bittiği yerde tiranlık, karmaşa ve haksızlık başlar.” — **John Locke**', '“Devletin nihai amacı özgürlüktür; adalet ise o özgürlüğün koruyucu kalkanıdır.” — **Baruch Spinoza**', '“Hukuk, aklın tutkulardan arınmış sesidir.” — **Aristoteles**', '“Bir tek kişiye yapılan haksızlık, bütün topluma yöneltilmiş bir tehdittir.” — **Montesquieu**', '“Kanunların kuvveti, halkın vicdanında bulduğu yankı kadardır.” — **Cicero**'], 'title': '⚖️ Adalet, Hukuk Kuramı & Yasal Düzen'}, 'ilahiyat_ve_din': {'quotes': ['“İlim ilim bilmektir, ilim kendin bilmektir; sen kendini bilmezsin, ya nice okumaktır.” — **Yunus Emre**', '“Aklını kullanmayanların üzerine pislik yağar.” — **Yunus Suresi, 100**', '“Hakikat nereden gelirse gelsin onu kabul etmek gerekir; hakikatten daha değerli bir şey yoktur.” — **El-Kindî**', '“Dünle beraber gitti cancağızım, ne kadar söz varsa düne ait; şimdi yeni şeyler söylemek lazım.” — **Mevlana Celaleddin-i Rumi**', '“Kalp gözüyle görmeyen akıl, hakikatin derinliğini kavrayamaz.” — **İmam Gazali**'], 'title': '📚 İlahiyat, Dinler Tarihi & Karşılaştırmalı Felsefe'}, 'iletisim': {'quotes': ['“Ortam, mesajın ta kendisidir; insan iletişim kurduğu ve anlam ürettiği ölçüde var olur.” — **Marshall McLuhan**', '“İletişimdeki en büyük sorun, anlaşıldığı yanılsamasıdır.” — **George Bernard Shaw**', '“Doğru söz etkileyicidir, ama yerinde bir sükût hiçbir söze değişilmez.” — **Mark Twain**', '“Haber basıldığında gerçeğin yerini alır; medyanın mimarisi kamusal zihni inşa eder.” — **Walter Lippmann**', '“Televizyon ve dijital ekranlar bizi bilgilendirmez, eğlendirerek uyuşturur; hakiki bilgi derin tefekkür ister.” — **Neil Postman**'], 'title': '📡 İletişim, Medya Ekolojisi & Dijital Anlatı'}, 'kariyer_ve_sertifikasyonlar': {'quotes': ['“Şans, yalnızca hazırlıklı ve yetkin zihinlere güler; profesyonel ustalık kesintisiz inşa edilir.” — **Louis Pasteur**', '“Kalite bir eylem değil, bir alışkanlıktır.” — **Will Durant (Aristoteles yorumu)**', '“Yaptığınız işi mükemmel yapın; öyle ki insanlar sizi görmezden gelemesin.” — **Steve Martin**', '“Geleceği tahmin etmenin en iyi yolu onu inşa etmektir; verimli çalışan bir kariyer sistemli alışkanlıkların eseridir.” — **Peter Drucker**', '“Bilgiye yapılan yatırım her zaman en yüksek faizi öder.” — **Benjamin Franklin**'], 'title': '🚀 Kariyer, Portfolyo, Standartlar & Sertifikasyon'}, 'meta_muhendislik': {'quotes': ['“Bilim insanları var olan dünyayı inceler; mühendisler ise daha önce hiç var olmamış dünyaları yaratır.” — **Theodore von Kármán**', '“Bir makine insan emeğini hafifletmiyorsa ve zihni özgürleştirmiyorsa, sadece karmaşık bir demir yığınıdır.” — **Nikola Tesla**', '“Mühendislik, bilimi insanlığın refahı için gerçeğe dönüştürme sanatıdır.” — **Neil Armstrong**', '“Uygulamaya dökülmeyen tasarım zihinde bir hayalden ibarettir; hakiki mühendislik çalışan mekanizmadır.” — **El-Cezerî**', '“Bir araya gelmek bir başlangıçtır, beraberliği sürdürmek bir ilerlemedir, birlikte çalışmak ise gerçek başarıdır.” — **Henry Ford**'], 'title': '🛠️ Mühendislik & İleri Teknoloji Bilimleri'}, 'meta_yetkinlikler_ve_gelisim': {'quotes': ['“Düşünceleriniz ne ise hayatınız da odur; kendi zihnini yöneten, tüm dünyaya yön verir.” — **Marcus Aurelius**', '“İnsanın en büyük zaferi, kendi nefsine ve zaaflarına karşı kazandığı zaferdir.” — **Platon**', '“Rüzgarın yönünü değiştiremezsiniz, ancak yelkenlerinizi hedefinize göre ayarlayabilirsiniz.” — **Epiktetos**', "“Yaşamak için bir 'neden'i olan insan, her türlü 'nasıl'a katlanabilir.” — **Friedrich Nietzsche / Viktor Frankl**", '“Disiplin, neyi en çok istediğin ile şu anda neyi istediğin arasındaki seçimdir.” — **Abraham Lincoln**'], 'title': '🧠 Meta-Zihin, Otonom İrade & Bilişsel Disiplin'}, 'mimarlik_ve_tasarim': {'quotes': ['“Mimarlık, taşın ve ışığın sessiz şiiridir; mekân ise insan ruhunun biçim bulmuş halidir.” — **Mimar Sinan**', '“Biçim daima işlevi takip eder; bu doğanın en temel yasasıdır.” — **Louis Sullivan**', '“Bir binayı tasarlarken, geleceğin hatıralarını inşa edersiniz.” — **Juhani Pallasmaa**', '“İyi mimarlık sağlamlık, işlevsellik ve güzellik üçlüsünün kusursuz dengesidir.” — **Vitruvius**', '“Mimarlık, ışık altında bir araya getirilmiş kütlelerin ustaca, doğru ve görkemli oyunudur.” — **Le Corbusier**'], 'title': '🏛️ Mimarlık, Tasarım & Mekânsal Şehircilik'}, 'ogretmenlik': {'quotes': ['“Bana bir harf öğretenin kırk yıl kölesi olurum; zira akılları inşa edenler medeniyetin hakiki mimarlarıdır.” — **Hz. Ali**', '“Eğitim, dünyayı değiştirmek için kullanabileceğiniz en güçlü silahtır.” — **Nelson Mandela**', '“Öğretmek, iki kez öğrenmektir.” — **Joseph Joubert**', '“Eğitim hayata hazırlık değildir; eğitimin kendisi doğrudan hayatın ta kendisidir.” — **John Dewey**', '“Çocuğa gösterilen hürmet, insanlığın geleceğine duyulan saygıdır.” — **Maria Montessori**'], 'title': '🎓 Eğitim Fakültesi, Pedagoji & Didaktik'}, 'on_lisans_programlari': {'quotes': ['“Uygulamaya dökülmeyen bilgi bir yüktür; maharet ve teknik ustalık teorinin can damarıdır.” — **El-Cezerî**', '“Bir işi iyi yapmak, ona ruhunu ve emeğini katmak demektir; hak ile sabır dileyip usta olan pirdir.” — **Ahi Evran**', '“Bana anlatırsan unuturum, gösterirsen hatırlarım, yaptırırsan anlarım.” — **Konfüçyüs**', '“Kalite, kimse bakmadığı zaman bile işi doğru yapmaktır.” — **Henry Ford**', '“Ölçemediğiniz şeyi yönetemez ve geliştiremezsiniz.” — **W. Edwards Deming**'], 'title': '📋 Mesleki Yüksekokul & Uygulamalı Teknik Disiplinler'}, 'ozel_arastirma_alanlari': {'quotes': ['“Geleceği tahmin etmenin en emin yolu, onu bizzat icat etmektir.” — **Alan Kay**', '“Hayal gücü bilgiden daha önemlidir; çünkü bilgi sınırlıyken hayal gücü tüm dünyayı kucaklar.” — **Albert Einstein**', '“Sadece sınırları aşmayı göze alanlar, ne kadar ileri gidebileceklerini keşfedebilirler.” — **T. S. Eliot**', '“Yeterince gelişmiş bir teknoloji büyüden ayırt edilemez.” — **Arthur C. Clarke**', '“Gelecek çoktan geldi, sadece homojen bir biçimde dağıtılmadı.” — **William Gibson**'], 'title': '🔬 Özel Araştırma, Füzyon & Sınır Disiplinler'}, 'saglik': {'quotes': ['“Şifanın esası bedenin ve ruhun ahengini kavramaktır; tıp, insanın doğayla uyum sanatıdır.” — **İbn-i Sînâ (Avicenna)**', '“Hastalık yoktur, hasta vardır; doğanın iyileştirici gücü hekimin en büyük yardımcısıdır.” — **Hipokrat**', '“Bedeninize iyi bakın; yaşamak zorunda olduğunuz yegâne eviniz orasıdır.” — **Jim Rohn**', '“Tıbbın gayesi acıyı dindirmek ve yaşamı korumaktır; mikrop değil zemin her şeydir.” — **Louis Pasteur**', '“Bütün maddeler zehirdir; zehir ile ilacı birbirinden ayıran tek şey dozdur.” — **Paracelsus**'], 'title': '🩺 Sağlık Bilimleri, Klinik Tıp & Yaşam'}, 'sosyal_ve_beseri_bilimler': {'quotes': ['“Coğrafya kaderdir; lakin toplumların yükselişi ve çöküşü adalet, asabiyet ve üretim dengesine bağlıdır.” — **İbn-i Haldun**', '“Düşünüyorum, öyleyse varım.” — **René Descartes**', '“İncelenmemiş bir hayat, yaşanmaya değer değildir.” — **Sokrates**', '“İnsan kendi ördüğü anlam ağlarında asılı duran bir varlıktır.” — **Max Weber**', '“Bütün zenginliklerin kaynağı emektir ve o emeğin akılla yönlendirilmesidir.” — **Adam Smith**'], 'title': '⚖️ Sosyal, Beşeri, İdari & Davranışsal Bilimler'}, 'spor_bilimleri': {'quotes': ['“Bedenin terbiyesi zihnin keskinliğidir; disiplin, arzu ile başarı arasındaki köprüdür.” — **Platon**', '“Hiç kimse bedeninin ulaşabileceği potansiyeli görmeden yaşlanma hakkına sahip değildir.” — **Sokrates**', '“Zorluklar bedeni güçlendirir, tıpkı çalışma ve tefekkürün zihni güçlendirdiği gibi.” — **Seneca**', '“Sağlam kafa sağlam vücutta bulunur.” — **Mustafa Kemal Atatürk / Juvenalis**', '“Suyun şeklini al; su gibi ak veya kaya gibi çarp. Sınırları aşan irade esnek olandır.” — **Bruce Lee**'], 'title': '🏅 Spor Bilimleri, Kinetik & Fiziksel Performans'}, 'tarim_ve_ziraat_bilimleri': {'quotes': ['“Toprak berekettir; tohumu sabır, emek ve ilimle işleyen milletin hakiki efendisidir.” — **Mustafa Kemal Atatürk**', '“Toprak işlenmedikçe zenginlik vermez; doğanın yasalarına uymayan hiçbir sistem ayakta kalamaz.” — **Ksenophon**', '“Ektiğini biçmek sadece tarımın değil, evrensel adaletin de kanunudur.” — **Cicero**', '“Tarım insanlığın en temel direğidir; toprak verimli oldukça medeniyet yükselir.” — **Norman Borlaug**', '“Bitkiler doğanın kimyagerleridir; toprağın inorganik minerallerini canlı hayata dönüştürürler.” — **Justus von Liebig**'], 'title': '🌱 Tarım, Ziraat, Biyosistem & Doğa Bilimleri'}, 'temel_bilimler': {'quotes': ['“Evrenin kitabı matematik dilinde yazılmıştır; onun harfleri üçgenler, daireler ve geometrik formlardır.” — **Galileo Galilei**', '“Doğanın sırlarını çözmek istiyorsanız; enerji, frekans ve titreşim cinsinden düşünün.” — **Nikola Tesla**', '“Matematik, bilimlerin kraliçesidir; sayı teorisi ise matematiğin kraliçesidir.” — **Carl Friedrich Gauss**', '“Tabiat hiçbir şeyi boşuna yapmaz; en az vasıtayla en çok neticeyi elde eder.” — **Sir Isaac Newton**', '“Bilim adamı laboratuvarda sadece bir teknisyen değil, doğa masallarını dinleyen bir çocuktur.” — **Marie Curie**'], 'title': '🧪 Temel Fen Bilimleri (Fizik, Kimya, Matematik)'}, 'turizm_ve_gastronomi': {'quotes': ['“Dünyayı gezmek zihindeki önyargıları kaldırır; lezzet ve misafirperverlik ise insanlığın ortak lisanıdır.” — **Evliya Çelebi**', '“Yemek yemek bir zorunluluktur, ancak akıllıca ve zevkle yemek bir sanattır.” — **François de La Rochefoucauld**', '“Yolculuk, sadece yeni manzaralar görmek değil; dünyaya yeni gözlerle bakabilmektir.” — **Marcel Proust**', '“Bana ne yediğini söyle, sana kim olduğunu söyleyeyim.” — **Jean Anthelme Brillat-Savarin**', '“Yemek kültürü, bir milletin toprağıyla, tarihiyle ve ruhuyla kurduğu en samimi bağdır.” — **Anthony Bourdain**'], 'title': '🏨 Turizm, Ağırlama & Gastronomi Sanatı'}}

CONTAINER_SUMMARIES = {
    'askeri_bilimler_ve_savunma_teknolojileri': 'Harp doktrini, elektronik harp, siber savunma, istihbarat analizi ve stratejik komuta-kontrol',
    'edebiyat_ve_diller': 'Dünya dilleri, karşılaştırmalı edebiyat, antik filoloji, çeviribilim ve dilbilimsel çözümleme',
    'epistemik': 'Bilgi ontolojisi, felsefi sorgulama, zihin mimarisi ve ikinci beyin (PKM) temelleri',
    'genel': 'Afet yönetimi, uluslararası akademik değişim ve profesyonel iş hayatına geçiş metodolojisi',
    'guzel_sanatlar': 'Estetik felsefesi, görsel sanatlar, geleneksel zanaat, fotoğraf ve dijital sahne sanatları',
    'hukuk_bilimi': 'Anayasa, özel/kamu hukuku, deniz hukuku, yapay zeka hukuku ve algoritmik sorumluluk',
    'ilahiyat_ve_din': 'Karşılaştırmalı dinler tarihi, kelam, felsefi teoloji ve kadim hikmet geleneği',
    'iletisim': 'Medya ekolojisi, gazetecilik, dijital anlatı, halkla ilişkiler ve görsel-işitsel yayıncılık',
    'kariyer_ve_sertifikasyonlar': 'Bulut mimarisi (AWS/Azure/GCP), siber güvenlik, finans (CFA), proje yönetimi (PMP) ve dil akreditasyonları',
    'meta_muhendislik': 'Bilgisayar, yapay zeka, havacılık, nükleer, biyomedikal, mekatronik ve ileri mühendislik bilimleri',
    'meta_yetkinlikler_ve_gelisim': 'Stoisizm, Monk Mode disiplini, hızlı öğrenme, finansal okuryazarlık ve stratejik müzakere',
    'mimarlik_ve_tasarim': 'Mekânsal tasarım, şehircilik, endüstriyel tasarım, görsel iletişim ve hesaplamalı mimarlık',
    'ogretmenlik': 'Pedagoji, eğitim teknolojileri, didaktik, özel eğitim ve rehberlik-psikolojik danışmanlık',
    'on_lisans_programlari': 'Uygulamalı teknik uzmanlık, klinik teknikerlik, endüstriyel üretim ve mesleki saha becerileri',
    'ozel_arastirma_alanlari': 'Kuantum mühendisliği, BCI, longevity, Web3/zk-SNARKs, fintek AI, uzay madenciliği ve iklim teknolojileri',
    'saglik': 'Klinik tıp, eczacılık, moleküler genetik, biyomedikal güvenlik, rehabilitasyon ve hassas tıp',
    'sosyal_ve_beseri_bilimler': 'İktisat, psikoloji, sosyoloji, tarih, felsefe, uluslararası ilişkiler ve yönetim bilişim sistemleri',
    'spor_bilimleri': 'Kinetik performans, antrenman bilimi, biyomekanik, rekreasyon ve spor yöneticiliği',
    'tarim_ve_ziraat_bilimleri': 'Toprak bilimi, bitki koruma, biyolojik ıslah, zootekni ve sürdürülebilir agro-ekosistemler',
    'temel_bilimler': 'Matematik, kuramsal fizik, kuantum kimyası, yapısal biyoloji, astronomi ve istatistik',
    'turizm_ve_gastronomi': 'Gastronomi bilimi, kahve mühendisliği, ağırlama işletmeciliği ve uluslararası turizm stratejileri',
}

def format_dept_name(d):
    dept_name = d.replace('_', ' ').title()
    dept_name = (dept_name
                 .replace('Muhendisligi', 'Mühendisliği')
                 .replace('Insaat', 'İnşaat')
                 .replace('Isletme', 'İşletme')
                 .replace('Ulasim', 'Ulaşım')
                 .replace('Bilisim', 'Bilişim')
                 .replace('Sagligi', 'Sağlığı')
                 .replace('Egitimi', 'Eğitimi')
                 .replace('Ogretmenligi', 'Öğretmenliği')
                 .replace('Programciligi', 'Programcılığı')
                 .replace('Iktisat', 'İktisat')
                 .replace('Iletisim', 'İletişim'))
    return dept_name

def count_research_monographs(container_path):
    count = 0
    for root, _, files in os.walk(container_path):
        for f in files:
            if f.startswith('arastirma_') and f.endswith('.md'):
                count += 1
    return count

def generate_encyclopedic_readme():
    total_containers = 0
    total_depts = 0
    total_tiers = 0
    total_monographs = 0
    container_stats = []

    # Pre-calculate counts
    for folder, meta in CONTAINERS.items():
        c_path = os.path.join(ROOT_DIR, folder)
        if os.path.exists(c_path):
            total_containers += 1
            depts = [d for d in os.listdir(c_path) if os.path.isdir(os.path.join(c_path, d)) and not d.startswith('.')]
            dept_count = len(depts)
            tier_count = 0
            for d in depts:
                dp = os.path.join(c_path, d)
                tiers = [t for t in os.listdir(dp) if os.path.isdir(os.path.join(dp, t)) and t.startswith(('00_', '01_', '02_', '03_', '04_', '05_', '06_'))]
                tier_count += len(tiers)
            monograph_count = count_research_monographs(c_path)
            total_depts += dept_count
            total_tiers += tier_count
            total_monographs += monograph_count
            container_stats.append({
                'folder': folder,
                'title': meta['title'],
                'depts': dept_count,
                'tiers': tier_count,
                'monographs': monograph_count,
                'summary': CONTAINER_SUMMARIES.get(folder, ''),
            })

    # Build container stats table sorted by discipline count descending
    stats_rows = []
    for idx, cs in enumerate(sorted(container_stats, key=lambda x: (-x['depts'], x['title'])), 1):
        share = (cs['depts'] / total_depts * 100) if total_depts else 0.0
        stats_rows.append(
            f"| **{idx:02d}** | [{cs['title']}](./{cs['folder']}/) | **{cs['depts']}** | {cs['tiers']} | {cs['monographs']} | %{share:.1f} | {cs['summary']} |"
        )
    container_stats_table = "\n".join(stats_rows)

    header = f"""<div align="center">

![UAOS Banner](assets/uaos_hero_banner.png)

# 🌌 UNIVERSITY COURSES (UC)
### *Evrensel Akademik İşletim Sistemi & Solopreneur Bilgi Mimarisi* 🌐🧬🏗️

[![Versiyon](https://img.shields.io/badge/%C3%87EK%C4%B0RDEK-v4.6--RESEARCH-00A9E0?style=for-the-badge&logo=target)](./)
[![Mimar](https://img.shields.io/badge/M%C4%B0MAR-Yunus_%C3%87etin-D4AF37?style=for-the-badge&logo=codeforces&logoColor=white)](https://github.com/arch-yunus)
[![Repo](https://img.shields.io/badge/REPO-university--courses-black?style=for-the-badge&logo=github)](https://github.com/bahattinyunus/university-courses)
[![Kapsam](https://img.shields.io/badge/KAPSAM-{total_depts}_Disiplin-18453B?style=for-the-badge&logo=rocket)](./SUMMARY.md)
[![Kademeler](https://img.shields.io/badge/KADEMELER-{total_tiers}_Mod%C3%BCl-6f42c1?style=for-the-badge&logo=diagram)](./SUMMARY.md)
[![Monograflar](https://img.shields.io/badge/MONOGRAFLAR-{total_monographs}_Derin_Arastirma-ff69b4?style=for-the-badge&logo=googlescholar&logoColor=white)](./assets/curriculum_index.json)
[![Lisans](https://img.shields.io/badge/L%C4%B0SANS-MIT-2ea44f?style=for-the-badge&logo=open-source-initiative&logoColor=white)](./LICENSE)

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
| 📜 [Manifesto](#-evrensel-akil-ve-bireysel-egemenlik-manifestosu) | Epistemik vizyon & bireysel egemenlik | 🏗️ [Sistem Mimarisi](#%EF%B8%8F-uaos-sistem-mimarisi-ve-depo-topolojisi) | Katmanlı mimari & dizin yapısı |
| 🏛️ [Polimatlar Panteonu](#%EF%B8%8F-büyük-düşünürler-ve-polimatlar-panteonu-the-polymath-pantheon) | 8 alanda büyük düşünürlerden seçkiler | ⏳ [Medeniyet Kronolojisi](#-epistemik-medeniyet-ve-bilim-kronolojisi) | Antik Çağ'dan Yapay Zeka Çağı'na |
| 🧠 [Zihinsel Modeller](#-zihinsel-modeller-ve-polimatik-düşünce-alet-çantasi) | 16 temel akıl yürütme ve karar modeli | 📜 [10 Epistemik Aksiyom](#-polimatin-10-epistemik-aksiyomu) | Polimatik düşünce ilkeleri |
| ⚙️ [7-Kademeli Protokol](#%EF%B8%8F-sistematik-yapi-7-kademeli-standartlaştirilmiş-protokol-00-06) | `00-06` müfredat ve üretim omurgası | 🛤️ [Öğrenme Rotaları](#%EF%B8%8F-disiplinlerarasi-polimatik-öğrenme-rotalari) | 6 yüksek kaldıraçlı sentez yolu |
| 📊 [Konteyner Dağılımı](#-21-tematik-konteyner-dağilimi-ve-istatistiksel-matris) | {total_containers} fakülte, {total_depts} disiplin analizi | 📖 [Evrensel Disiplin Matrisi](#-the-universal-discipline-matrix-{total_depts}-bölüm--{total_tiers}-kademe) | 3 sütunlu açık erişim arşivi |
| 🔍 [CLI & Otomasyon](#-müfredat-disiplin-ve-araştirma-tarama-motoru-cli) | Terminal arama, ağaç & indeksleme | 🔬 [{total_monographs} Master Monograf](#-uaos-ileri-akademik-ve-teknolojik-araştirma-monograflari-{total_monographs}-master-eser) | İleri düzey bilimsel araştırmalar |
| ⏱️ [Çalışma Metodolojisi](#-sistematik-öğrenme--bilişsel-kaldiraç-metodolojileri) | Deep Work, PKM, Feynman & haftalık ritim | 🗺️ [Yol Haritası & SSS](#%EF%B8%8F-proje-yol-haritasi-roadmap) | Fazlar, atıf (BibTeX) & katkı |

---

## 📜 EVRENSEL AKIL VE BİREYSEL EGEMENLİK MANİFESTOSU

**University Courses (UC)**; sıradan bir ders notu arşivi veya pasif bir dokümantasyon havuzu değildir. **Yüksek Kaldıraçlı Bireyin (Solopreneur Polymath) Zihinsel Karargâhı, Bilişsel İşletim Sistemi ve Epistemik Sermaye Mimarisi**dir.

Bilginin hızla çoğaldığı ama derinliğin, odaklanmanın ve sentez gücünün aşındığı modern bilgi çağında, asıl üstünlük bilginin ham hacminde değil; onun **bütüncül kavranışında, felsefi temellendirilişinde, zihinsel modellerle sentezlenmesinde ve somut katma değere dönüştürülme mimarisindedir.**

Eğitimi tek tip kalıpların, hantal bürokratik duvarların ve dar uzmanlaşma tuzaklarının ötesine taşıyarak; **İslam Altın Çağı'nın polimatik dehasını, Rönesans'ın evrensel araştırma merakını ve modern bilişim çağının yüksek teknoloji disiplinini** tek bir epistemik çatı altında birleştiriyoruz.

> [!IMPORTANT]
> **Neden Bir "Akademik İşletim Sistemi"?**  
> Geleneksel eğitim modeli bireyi dar bir dikey koridora hapseder. UAOS ise her disiplini aynı 7-kademeli arayüzle (`00-06`) standartlaştırır; böylece bir yazılım mühendisi biyoinformatik veya hukuk teorisine, bir hekim makine öğrenmesi veya sistem mühendisliğine sıfır sürtünmeyle geçiş yapabilir.

---

## 🏗️ UAOS SİSTEM MİMARİSİ VE DEPO TOPOLOJİSİ

<div align="center">
  <img src="assets/uaos_system_architecture.jpg" alt="UAOS Sistem Mimarisi ve Bilgi Kalesi" width="100%" />
</div>

UAOS, insan bilgisini hem insanlar hem de yapay zeka ajanları/otomasyon araçları tarafından okunabilir, doğrulanabilir ve indekslenebilir bir graf yapısında organize eder:

```mermaid
flowchart TB
    subgraph L1["1. Epistemik Çekirdek"]
        M1["Manifesto & 10 Aksiyom"]
        M2["16 Zihinsel Model"]
        M3["Polimatlar Panteonu"]
    end

    subgraph L2["2. Evrensel Disiplin Matrisi"]
        C1["{total_containers} Tematik Konteyner"]
        C2["{total_depts} Akademik & Teknik Disiplin"]
        C3["{total_tiers} Modüler Kademe (00-06)"]
        C1 --> C2 --> C3
    end

    subgraph L3["3. Sınır Araştırma Katmanı"]
        R1["{total_monographs} İleri Araştırma Monografı"]
        R2["LaTeX Modeller & Referans Algoritmalar"]
        R1 --> R2
    end

    subgraph L4["4. Otomasyon, İndeksleme & Doğrulama"]
        A1["scripts/manage_repo.py"]
        A2["scripts/search_curriculum.py (CLI)"]
        A3["assets/curriculum_index.json"]
        A4["CI/CD: .github/workflows/validate.yml"]
        A1 --> A3
        A2 --> A3
        A4 --> A1
    end

    L1 --> L2
    L2 --> L3
    L3 --> L4
```

### 📂 Depo Dizin Topolojisi

```text
university-courses/
├── readme.md                              # Evrensel Akademik İşletim Sistemi ana rehberi (otomatik senkronize)
├── SUMMARY.md                             # Tüm 21 konteyner ve 374 disiplinin tam hiyerarşik haritası
├── CITATION.cff                           # Akademik atıf üstverisi (Citation File Format 1.2.0)
├── CONTRIBUTING.md / CODE_OF_CONDUCT.md   # Katkı protokolü ve topluluk etik ilkeleri
├── .github/workflows/validate.yml         # CI/CD otomatik bütünlük, indeks ve README doğrulama hattı
├── assets/
│   ├── uaos_hero_banner.png               # Polimatik gözlemevi temalı ana görsel
│   ├── uaos_system_architecture.jpg       # 4 katmanlı bilgi kalesi mimari görseli
│   ├── uaos_polymath_pantheon.jpg         # Polimatlar Panteonu tematik illüstrasyonu
│   ├── uaos_civilization_timeline.jpg     # Epistemik medeniyet ve bilim kronolojisi panoraması
│   ├── uaos_mental_models.jpg             # Zihinsel modeller ve bilişsel alet çantası görseli
│   ├── uaos_7_tier_protocol.jpg           # 7-kademeli (00-06) protokol kulesi görseli
│   ├── uaos_discipline_matrix.jpg         # Evrensel Disiplin Matrisi göksel kütüphane mandalası
│   ├── uaos_monographs_lab.jpg            # İleri araştırma monografları laboratuvar görseli
│   └── curriculum_index.json              # Makine tarafından okunabilir tam müfredat & monograf indeksi
├── scripts/
│   ├── manage_repo.py                     # Merkezi doğrulama, istatistik, SUMMARY/README/indeks üretim paketi
│   ├── search_curriculum.py               # Yüksek hızlı CLI arama, kademe ağacı ve monograf okuyucu
│   ├── generate_encyclopedic_readme.py    # Ansiklopedik README üretim motoru
│   ├── generate_summary.py                # SUMMARY.md harita üreteci
│   └── final_sanity_check.py              # 21 konteyner / 374 disiplin / 2618 kademe bütünlük denetleyicisi
└── <21_tematik_konteyner>/
    └── <disiplin_adi>/
        ├── README.md                      # Disiplin vizyonu, yol haritası ve kaynakça
        ├── 00_Akademik_Hazirlik_ve_Dil/
        ├── 01_Temel_Bilimler_ve_Giris/
        ├── 02_Alan_Dersleri/
        ├── 03_Secmeli_ve_Ileri_Uygulama/
        ├── 04_Arastirma_ve_Bitirme/       # İleri araştırma monografları (arastirma_*.md) & AR-GE sentezleri
        ├── 05_Lisansustu_ve_Akademik_Kariyer/
        └── 06_Sertifikasyon_ve_Endustriyel_Standartlar/
```

---

## 🏛️ BÜYÜK DÜŞÜNÜRLER VE POLİMATLAR PANTEONU (THE POLYMATH PANTHEON)

<div align="center">
  <img src="assets/uaos_polymath_pantheon.jpg" alt="Büyük Düşünürler ve Polimatlar Panteonu" width="100%" />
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

## ⚙️ SİSTEMATİK YAPI: 7-KADEMELİ STANDARTLAŞTIRILMIŞ PROTOKOL (00-06)

<div align="center">
  <img src="assets/uaos_7_tier_protocol.jpg" alt="7-Kademeli Standartlaştırılmış Protokol (00-06)" width="100%" />
</div>

UAOS bünyesindeki her bir bilgi düğümü, çıraklıktan bağımsız üretim ustalığına kadar uzanan 7 kademeli bir omurga ile yönetilir:

> [!TIP]
> **Bilişsel Yolculuk:** `Veri ➔ Enformasyon ➔ Kuram ➔ Pratik ➔ İleri Uzmanlık ➔ AR-GE / Sentez ➔ Bağımsız Üretim`.

```mermaid
graph LR
    A["00: Hazırlık & Dil"] --> B["01: Teorik Temeller"]
    B --> C["02: Alan Dersleri"]
    C --> D["03: İleri Uzmanlık"]
    D --> E["04: AR-GE & Sentez"]
    E --> F["05: Lisansüstü & Kariyer"]
    F --> G["06: Standartlar & Hakimiyet"]
    style A fill:#00A9E0,stroke:#333,stroke-width:2px,color:#fff
    style G fill:#D4AF37,stroke:#333,stroke-width:2px,color:#000
```

| Kademe | Dizin Standardı | Hedef Yetkinlik | Somut Çıktı / Artefakt | Bilişsel Yöntem |
| :---: | :--- | :--- | :--- | :--- |
| **00** | `00_Akademik_Hazirlik_ve_Dil` | Terminoloji, akademik dil ve çalışma ortamı kurulumu | Kavram sözlüğü, araç zinciri, okuma listesi | Aktif Okuma & Zettelkasten |
| **01** | `01_Temel_Bilimler_ve_Giris` | Aksiyomatik prensipler, doğa kanunları ve kuramsal omurga | Kavram haritaları, temel ispat ve problem setleri | İlk İlkeler (First Principles) |
| **02** | `02_Alan_Dersleri` | Disiplinin çekirdek müfredatı ve laboratuvar pratiği | Uygulamalı ödevler, simülasyonlar, saha notları | Feynman Tekniği & Pratik |
| **03** | `03_Secmeli_ve_Ileri_Uygulama` | Niş alanlar, mikro-uzmanlık ve disiplinlerarası köprüler | İleri düzey vaka analizleri, özel modül tasarımları | Karşılaştırmalı Sentez |
| **04** | `04_Arastirma_ve_Bitirme` | Özgün AR-GE, açık kaynak kodlama ve PoC üretimi | Araştırma monografı (`arastirma_*.md`), çalışan prototip | Derin Çalışma (Deep Work) |
| **05** | `05_Lisansustu_ve_Akademik_Kariyer` | Sistematik literatür taraması, tez ve hakemli yayın | Makale taslağı, referans veritabanı, seminer sunumu | Hakemli Eleştiri & Metodoloji |
| **06** | `06_Sertifikasyon_ve_Endustriyel_Standartlar` | Uluslararası akreditasyonlar, ISO/IEEE normları ve saha hakimiyeti | Endüstriyel sertifika, üretim standardı, portfolyo | Ölçümleme & Sürekli Denetim |

---

## 🛤️ DİSİPLİNLERARASI POLİMATİK ÖĞRENME ROTALARI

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

## 📊 {total_containers} TEMATİK KONTEYNER DAĞILIMI VE İSTATİSTİKSEL MATRİS

Aşağıdaki dağılım tablosu depo dizin yapısından dinamik olarak doğrulanmaktadır (**{total_containers} Konteyner · {total_depts} Disiplin · {total_tiers} Kademe · {total_monographs} Monograf**):

| Sıra | Tematik Konteyner / Fakülte | Disiplin | Kademe (00-06) | Monograf | Pay | Temel Kapsam & Uzmanlık Odağı |
| :---: | :--- | :---: | :---: | :---: | :---: | :--- |
{container_stats_table}

---

## 📖 THE UNIVERSAL DISCIPLINE MATRIX ({total_depts} BÖLÜM / {total_tiers} KADEME)

<div align="center">
  <img src="assets/uaos_discipline_matrix.jpg" alt="Evrensel Disiplin Matrisi — Göksel Kütüphane Mandalası" width="100%" />
</div>

Tüm akademik ve profesyonel disiplinler açık, doğrudan erişilebilir ve yapılandırılmış 3-sütunlu ızgarada listelenmiştir.

</div>

"""

    # Build container sections
    body = ""
    for folder, meta in CONTAINERS.items():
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

    footer = f"""## 🔍 MÜFREDAT, DİSİPLİN VE ARAŞTIRMA TARAMA MOTORU (CLI)

Depoda bulunan **{total_containers} Konteyner, {total_depts} Disiplin, {total_tiers:,} Modüler Kademe ve {total_monographs} İleri Araştırma Monografı**; entegre ve yüksek performanslı CLI araçları (`scripts/search_curriculum.py` ve `scripts/manage_repo.py`) ile anında aranabilir, filtrelenebilir, kademe ağaçları incelenebilir ve doğrudan terminal üzerinden okunabilir.

### 🚀 Hızlı Başlangıç ve Yerel Kurulum
```bash
# 1. Depoyu yerel makinenize klonlayın
git clone https://github.com/bahattinyunus/university-courses.git
cd university-courses

# 2. Python 3.10+ kurulu olduğunu doğrulayın (harici bağımlılık gerektirmez)
python --version

# 3. Depo bütünlüğünü ve tüm 2618 kademeyi doğrulayın
python scripts/manage_repo.py --verify
```

### ⚡ Temel CLI ve Yönetim Komutları
```bash
# 1. Genel depo istatistikleri ve fakülte/disiplin dağılımı
python scripts/search_curriculum.py --stats

# 2. Tüm 30 araştırma monografını listele
python scripts/search_curriculum.py --research

# 3. İlgili monografı doğrudan terminalde oku (Örn: No 12 - Yazılım Mühendisliği)
python scripts/search_curriculum.py --read 12

# 4. Bir disiplinin 7-kademeli ağaç yapısını görselleştir
python scripts/search_curriculum.py --tree "yazilim_muhendisligi"

# 5. Hızlı kavram veya disiplin araması
python scripts/search_curriculum.py "kuantum"

# 6. İnteraktif arama ve gezinme modunu başlat
python scripts/search_curriculum.py --interactive

# 7. Tüm indeksleri, SUMMARY.md ve readme.md dosyalarını senkronize et
python scripts/manage_repo.py --build-all
```

---

## 🔬 UAOS İLERİ AKADEMİK VE TEKNOLOJİK ARAŞTIRMA MONOGRAFLARI ({total_monographs} MASTER ESER)

<div align="center">
  <img src="assets/uaos_monographs_lab.jpg" alt="UAOS İleri Araştırma Laboratuvarı" width="100%" />
</div>

Her biri alanın en ileri matematiksel, algoritmik ve kuramsal sınırlarını ele alan, LaTeX denklemleri, Mermaid mimari diyagramları, kanonik kaynakçalar ve somut referans algoritmalar içeren {total_monographs} başyapıt araştırma monografı:

| No | Araştırma Monografı | Disiplin & Konteyner | Odak Alanı & Temel Modeller |
| :---: | :--- | :--- | :--- |
| **01** | [Elektronik Harp & Bilişsel Radar Karıştırıcılar](./askeri_bilimler_ve_savunma_teknolojileri/siber_savunma_ve_elektronik_harp/04_Arastirma_ve_Bitirme/arastirma_elektronik_harp_ve_bilissel_radar_karistiricilar.md) | Siber Savunma & Harp (⚔️ Savunma) | DRFM, Sayısal RF Bellek, Bilişsel Jamming, ESM/ECM |
| **02** | [Polimatik Bilişsel Mimari ve İkinci Beyin](./epistemik/zihin_mimarisi/04_Arastirma_ve_Bitirme/arastirma_polimatik_bilissel_mimari_ve_ikinci_beyin.md) | Zihin Mimarisi (👁️ Epistemik) | PKM, Zettelkasten, Bilişsel Sentez, Solopreneur Kaldıraç |
| **03** | [Yapay Zeka Hukuku ve Algoritmik Sorumluluk](./hukuk_bilimi/hukuk/04_Arastirma_ve_Bitirme/arastirma_yapay_zeka_hukuku_ve_algoritmik_sorumluluk.md) | Hukuk (⚖️ Hukuk Bilimi) | Otonom Ajan Sorumluluğu, AB AI Act, Kusursuz Sorumluluk |
| **04** | [Dağıtık Sistemler ve Konsensüs Protokolleri](./meta_muhendislik/bilgisayar_muhendisligi/04_Arastirma_ve_Bitirme/arastirma_dagitik_sistemler_ve_konsensus_protokolleri.md) | Bilgisayar Müh. (🛠️ Mühendislik) | Paxos, Raft, Byzantine Fault Tolerance (BFT), CAP Teoremi |
| **05** | [Organ-on-a-Chip ve Biyo-Hibrit İmplantlar](./meta_muhendislik/biyomedikal_muhendisligi/04_Arastirma_ve_Bitirme/arastirma_organ_on_a_chip_ve_biyo_hibrit_implantlar.md) | Biyomedikal Müh. (🛠️ Mühendislik) | Mikroakışkan Stokes Akışı, TEER Empedansı, Nöral Arayüzler |
| **06** | [Hipersonik İtki ve Orbital Mekanik](./meta_muhendislik/havacilik_ve_uzay_muhendisligi/04_Arastirma_ve_Bitirme/arastirma_hipersonik_itki_ve_orbital_mekanik.md) | Havacılık & Uzay Müh. (🛠️ Mühendislik) | Scramjet Termodinamiği, Rayleigh Akışı, Hohmann Transferi |
| **07** | [Otonom Sürü Robotiği ve SLAM Navigasyonu](./meta_muhendislik/kontrol_ve_otomasyon_muhendisligi/04_Arastirma_ve_Bitirme/arastirma_otonom_suru_robotigi_ve_slam_navigasyonu.md) | Kontrol & Otomasyon (🛠️ Mühendislik) | Graf Laplasyen Konsensüsü, SE(3) Faktör Grafları, LiDAR SLAM |
| **08** | [İnsansı Robotik, Bütünsel Vücut Kontrolü & ZMP](./meta_muhendislik/mekatronik_muhendisligi/04_Arastirma_ve_Bitirme/arastirma_insansi_robotik_ve_dinamik_denge_kontrolu.md) | Mekatronik Müh. (🛠️ Mühendislik) | ZMP, Lineer Ters Sarkaç (LIPM), DCM Yakalama, WBC |
| **09** | [Manyetik Sınırlamalı Füzyon & Tokamak Dinamiği](./meta_muhendislik/nukleer_enerji_muhendisligi/04_Arastirma_ve_Bitirme/arastirma_manyetik_sinirlamali_fuzyon_ve_tokamak_termodinamigi.md) | Nükleer Enerji Müh. (🛠️ Mühendislik) | Grad-Shafranov Plazma Dengesi, Lawson Kriteri, HTS/REBCO |
| **10** | [Post-Kuantum Kriptografi & Sıfır Güven (Zero Trust)](./meta_muhendislik/siber_guvenlik_muhendisligi/04_Arastirma_ve_Bitirme/arastirma_post_kuantum_kriptografi_ve_sifir_guven.md) | Siber Güvenlik Müh. (🛠️ Mühendislik) | ML-KEM/Kyber Kafes Kriptosu, eBPF Çekirdek Koruması |
| **11** | [Modern LLM Mimarileri ve Akıl Yürütme Motorları](./meta_muhendislik/yapay_zeka_ve_veri_muhendisligi/04_Arastirma_ve_Bitirme/arastirma_modern_llm_mimarileri_ve_akil_yurutme.md) | Yapay Zeka Müh. (🛠️ Mühendislik) | RoPE, FlashAttention-3, Mixture-of-Experts, Test-Time Compute |
| **12** | [Formal Doğrulama ve Güvenilir Sistem Mimarisi](./meta_muhendislik/yazilim_muhendisligi/04_Arastirma_ve_Bitirme/arastirma_formal_dogrulama_ve_guvenilir_sistem_mimarisi.md) | Yazılım Müh. (🛠️ Mühendislik) | TLA+, LTL/CTL Model Checking, Hoare Mantığı, seL4 Mikroçekirdek |
| **13** | [Hesaplamalı Tasarım ve Biyomimetik Mimarlık](./mimarlik_ve_tasarim/mimarlik/04_Arastirma_ve_Bitirme/arastirma_hesaplamali_tasarim_ve_biyomimetik_mimari.md) | Mimarlık (🏛️ Mimarlık & Tasarım) | Topolojik Optimizasyon (SIMP), Parametrik Voronoi Ağları |
| **14** | [BCI: Nöral Kod Çözümleme ve Nöroteknoloji](./ozel_arastirma_alanlari/bci/04_Arastirma_ve_Bitirme/arastirma_bci_sinyal_isleme_ve_noroteknoloji.md) | Beyin-Bilgisayar Arayüzleri (🔬 Özel Araştırma) | EEG Spektral Analizi, CSP Filtreleme, Nöromorfik Sinyal İşleme |
| **15** | [Hücresel Yaşlanma Biyolojisi ve Longevity](./ozel_arastirma_alanlari/bio_hacking_ve_longevity/04_Arastirma_ve_Bitirme/arastirma_hucresel_yaslanma_ve_longevity_biyolojisi.md) | Biyohack & Longevity (🔬 Özel Araştırma) | Horvath Epigenetik Saati, AMPK/mTOR Yolu, Senolitikler |
| **16** | [Sentetik Genomik ve Metabolik Mühendislik](./ozel_arastirma_alanlari/biyoinformatik/04_Arastirma_ve_Bitirme/arastirma_sentetik_genomik_ve_metabolik_muhendislik.md) | Biyoinformatik (🔬 Özel Araştırma) | Hill Kinetiği, Repressilatör, Flux Balance Analysis (FBA) |
| **17** | [Sıfır Bilgi İspatları (zk-SNARKs) ve zk-Rollup](./ozel_arastirma_alanlari/blokzincir_ve_web3/04_Arastirma_ve_Bitirme/arastirma_sifir_bilgi_ispatlari_zk_snark_ve_rolluplar.md) | Blokzincir & Web3 (🔬 Özel Araştırma) | PLONK, KZG Polinom Taahhütleri, zk-EVM Ölçeklemesi |
| **18** | [Doğrudan Hava Yakalama (DAC) ve Yeşil Enerji](./ozel_arastirma_alanlari/climate_tech_ve_karbon_yakalama/04_Arastirma_ve_Bitirme/arastirma_dogrudan_hava_yakalama_ve_temiz_enerji.md) | İklim Teknolojileri (🔬 Özel Araştırma) | Termodinamik Ayırma İşi, Katı Amin Sorpsiyonu, Mineralizasyon |
| **19** | [Algoritmik Piyasa Yapıcılığı ve HFT Mimarisi](./ozel_arastirma_alanlari/fintek_ai/04_Arastirma_ve_Bitirme/arastirma_algoritmik_piyasa_yapiciligi_ve_yuksek_frekansli_hft.md) | Fintek & AI (🔬 Özel Araştırma) | Avellaneda-Stoikov HJB Çözümü, LOB Mikroyapısı, FPGA/Bypass |
| **20** | [Kuantum Hesaplama ve Süperiletken Kübitler](./ozel_arastirma_alanlari/kuantum_muhendisligi/04_Arastirma_ve_Bitirme/arastirma_kuantum_hesaplama_ve_kubit_mimarileri.md) | Kuantum Mühendisliği (🔬 Özel Araştırma) | Transmon Hamiltonyeni, Yüzey Kodları (Surface Code), QEC |
| **21** | [Asteroit Madenciliği ve ISRU Teknolojileri](./ozel_arastirma_alanlari/uzay_madenciligi_ve_lojistigi/04_Arastirma_ve_Bitirme/arastirma_asteroit_madenciligi_ve_in_situ_kaynak_kullanimi.md) | Uzay Madenciliği (🔬 Özel Araştırma) | Tsiolkovsky Roket Denklemi, Güneş Termal Ayrıştırma, Lojistik |
| **22** | [Hassas Tıp ve CRISPR/mRNA Gen Tedavileri](./saglik/tip/04_Arastirma_ve_Bitirme/arastirma_hassas_tip_ve_mrna_gen_tedavileri.md) | Tıp (🩺 Sağlık Bilimleri) | CRISPR-Cas9 DSB Mekanizması, LNP Taşınımı, Hedefe Yönelik Tedavi |
| **23** | [Bilinç Felsefesi ve AGI Ontolojisi](./sosyal_ve_beseri_bilimler/felsefe/04_Arastirma_ve_Bitirme/arastirma_bilinc_felsefesi_ve_agi_ontolojisi.md) | Felsefe (⚖️ Sosyal Bilimler) | Entegre Bilgi Kuramı ($\\Phi$), İkili Varlık Kuramı, Semantik vs Sentaks |
| **24** | [Makroekonomik Kaldıraç ve Dijital Paralar (CBDC)](./sosyal_ve_beseri_bilimler/iktisat/04_Arastirma_ve_Bitirme/arastirma_makroekonomik_kaldirac_ve_merkez_bankaciligi.md) | İktisat (⚖️ Sosyal Bilimler) | IS-LM-PC Dengesi, Taylor Kuralı, İki Kademeli CBDC |
| **25** | [Bilişsel Mimari ve Davranışsal Karar Kuramı](./sosyal_ve_beseri_bilimler/psikoloji/04_Arastirma_ve_Bitirme/arastirma_bilissel_mimari_ve_davranissal_karar_kurami.md) | Psikoloji (⚖️ Sosyal Bilimler) | Prospect Theory Değer Fonksiyonu, Aktif Çıkarım, ACT-R |
| **26** | [Yerçekimsel Dalga Astronomisi & Karadelikler](./temel_bilimler/astronomi_ve_uzay_bilimleri/04_Arastirma_ve_Bitirme/arastirma_yercekimsel_dalga_astronomisi_ve_karadelik_termodinamigi.md) | Astronomi & Uzay (🧪 Temel Fen) | Kuadrupol Formülü, Karadelik Birleşmeleri, Hawking Entropisi |
| **27** | [Hesaplamalı Biyoloji ve Protein Tasarımı](./temel_bilimler/biyoloji/04_Arastirma_ve_Bitirme/arastirma_protein_katlanmasi_alphafold_ve_yapisal_biyoloji.md) | Biyoloji (🧪 Temel Fen) | AlphaFold Evoformer, Değişmez Nokta Dikkati (IPA), RFdiffusion |
| **28** | [Standart Model ve Kuantum Kütleçekimi Ufukları](./temel_bilimler/fizik/04_Arastirma_ve_Bitirme/arastirma_standart_model_ve_sicim_teorisi_ufuklari.md) | Fizik (🧪 Temel Fen) | Yang-Mills Ayar Teorisi, Higgs Mekanizması, AdS/CFT Uyuşumu |
| **29** | [Kuantum Kimyası ve DFT Moleküler Dinamik](./temel_bilimler/kimya/04_Arastirma_ve_Bitirme/arastirma_kuantum_kimyasi_ve_dft_molekuler_dinamik.md) | Kimya (🧪 Temel Fen) | Kohn-Sham DFT, Car-Parrinello AIMD, Yapay Zeka Kuvvet Alanları |
| **30** | [Kategori Teorisi ve Biçimsel İspat Sistemleri](./temel_bilimler/matematik/04_Arastirma_ve_Bitirme/arastirma_kategori_teorisi_ve_formal_ispat_sistemleri.md) | Matematik (🧪 Temel Fen) | Functor/Doğal Dönüşüm, Curry-Howard Eşbiçimliliği, Lean 4 |

---

<div align="center">

## 🧠 SİSTEMATİK ÖĞRENME & BİLİŞSEL KALDIRAÇ METODOLOJİLERİ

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
- [ ] **Faz 6:** Uluslararası çok dilli akademik genişleme ve etkileşimli bilgi grafiği arayüzü.

---

## ❓ SIKÇA SORULAN SORULAR (SSS)

**S: Neden bu kadar geniş ve çok disiplinli bir yapı kuruldu?**  
**C:** Çünkü gerçek dünya ve çığır açan keşifler tek bir alana sıkışmış değildir. Tıbbı yapay zekayla, hukuku bilişimle, mühendisliği felsefeyle sentezleyebilen "T-Tipi" ve "Pi-Tipi" polimat zihinler geleceğin egemen bireyleri olacaktır.

**S: İçerikler tamamen açık kaynak ve ücretsiz mi?**  
**C:** Evet, tüm sistem **MIT Lisansı** altında korunmakta olup, bilgiye erişim evrensel bir insanlık hakkıdır.

**S: Bir disiplini çalışırken 7 kademeyi nasıl takip etmeliyim?**  
**C:** `00` ile terminoloji ve dil hazırlığını tamamlayın; `01` ve `02` ile teorik ve çekirdek müfredatı hazmedin; `03` ile niş alanlarda derinleşip `04` ve `06` ile somut açık kaynak projeler ve endüstriyel sertifikasyonlarla süreci taçlandırın.

**S: CLI araçlarını çalıştırmak için ekstra paket kurmam gerekiyor mu?**  
**C:** Hayır. `scripts/search_curriculum.py` ve `scripts/manage_repo.py` yalnızca Python standart kütüphanesi ile çalışacak şekilde sıfır bağımlılıkla (zero-dependency) tasarlanmıştır.

**S: Yeni bir disiplin veya araştırma monografı nasıl ekleyebilirim?**  
**C:** İlgili disiplinin `04_Arastirma_ve_Bitirme/` klasörüne `arastirma_<konu>.md` formatında monografınızı ekledikten sonra `python scripts/manage_repo.py --build-all` komutunu çalıştırarak tüm indeksleri ve bütünlük testlerini güncelleyip Pull Request gönderebilirsiniz.

**S: Bu depoyu Obsidian veya Notion gibi İkinci Beyin (PKM) araçlarıyla kullanabilir miyim?**  
**C:** Evet. Depo tamamen düz Markdown (`.md`) dosyalarından oluştuğu için doğrudan bir Obsidian kasası (Vault) olarak açılabilir, graf görünümünde (Graph View) gezilebilir ve kişisel notlarınızla çatallanarak (fork) özelleştirilebilir.

**S: Akademik çalışmalarımda UAOS'a nasıl atıf verebilirim?**  
**C:** Depo kök dizinindeki [CITATION.cff](./CITATION.cff) dosyasını veya aşağıdaki BibTeX kaydını doğrudan kullanabilirsiniz.

---

## 📚 AKADEMİK ATIF (CITATION)

Bu akademik işletim sistemini, müfredat mimarisini veya araştırma monograflarını çalışmalarınızda kullanırsanız aşağıdaki şekilde atıf verebilirsiniz:

```bibtex
@dataset{{cetin_2026_uaos,
  author       = {{Çetin, Bahattin Yunus}},
  title        = {{University Courses (UC): Evrensel Akademik İşletim Sistemi \\& Solopreneur Bilgi Mimarisi}},
  year         = {{2026}},
  version      = {{4.6.0}},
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

---
> *“Bilgi arayışı; merakla beslenen, akılla terbiye edilen ve hakikatle taçlanan sonu olmayan kutlu bir yolculuktur.”*

---
© 2024-2026 Evrensel Akademik İşletim Sistemi (UAOS).
</div>
"""

    full_content = header + body + footer

    with open(os.path.join(ROOT_DIR, 'readme.md'), 'w', encoding='utf-8') as f:
        f.write(full_content)

    print(f"readme.md generated successfully. Total: {total_containers} containers, {total_depts} depts, {total_tiers} tiers, {total_monographs} monographs.")

if __name__ == "__main__":
    generate_encyclopedic_readme()
