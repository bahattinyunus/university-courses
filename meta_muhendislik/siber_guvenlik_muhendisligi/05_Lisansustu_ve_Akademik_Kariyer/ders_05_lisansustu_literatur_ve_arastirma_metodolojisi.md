[← Kademe](./README.md) · [📚 Bölüm](../README.md) · [🌌 UAOS Ana Sayfa](../../../readme.md)

# 🎓 Lisansüstü Siber Güvenlik Literatürü ve Bilimsel Araştırma Metodolojisi

### *Siber Güvenlik Mühendisliği · Kademe 05 Ders ve Uygulama Modülü*

> *“Güvenlik araştırmasında en güçlü sonuç, yalnızca bir açığı göstermek değil; tüm bir zafiyet sınıfını kalıcı olarak ortadan kaldıran bir soyutlama önermektir.”* — **Butler Lampson**

---

## 1. Kanonik Lisansüstü Makale Okuma Listesi

Aşağıdaki kurucu makaleler, sistem güvenliği, kriptografi ve donanım/yazılım güvenliği araştırmalarının temel taşlarıdır:

| # | Makale Başlığı | Yazarlar ve Yıl | Temel Katkı |
| :-: | :--- | :--- | :--- |
| 1 | *The Protection of Information in Computer Systems* | Saltzer & Schroeder (1975) | En az yetki, açık tasarım ve güvenli varsayılanlar dahil 8 tasarım ilkesi |
| 2 | *New Directions in Cryptography* | Diffie & Hellman (1976) | Açık anahtarlı kriptografi ve anahtar değişimi devrimi |
| 3 | *Reflections on Trusting Trust* | Ken Thompson (1984) | Derleyici düzeyinde gizli arka kapılar ve güven zinciri paradoksu |
| 4 | *Control-Flow Integrity: Principles, Implementations, and Applications* | Abadi et al. (2005) | Bellek bozulması saldırılarına karşı kontrol akışı bütünlüğü (CFI) |
| 5 | *SoK: Eternal War in Memory* | Szekeres et al. (2013) | Bellek güvenliği saldırıları ve savunmalarının sistematik sınıflandırması |
| 6 | *Meltdown & Spectre: Exploiting Speculative Execution* | Kocher et al. / Lipp et al. (2018) | Mikro-mimari yan kanal saldırıları ve spekülatif yürütme krizi |
| 7 | *Crystals-Kyber / ML-KEM Post-Quantum KEM* | Bos et al. (2018) | Kafes tabanlı kuantum-sonrası anahtar kapsülleme standardının temeli |

---

## 2. Güvenlik ve Tehdit Modelleme Araştırma Metodolojisi

Siber güvenlik alanında hakemli (peer-reviewed) bir bilimsel makale üretmek için dört temel yöntem disiplini izlenir:

1. **Açık Tehdit Modeli (Threat Model):** Saldırganın yetenekleri (ör. ağ gözlemcisi, yerel yetkisiz kullanıcı, fiziksel erişim), hedefleri ve sistemin Güvenilen Hesaplama Tabanı (TCB) net biçimde tanımlanır.
2. **Güvenlik Analizi ve Biçimsel Doğrulama:** İddia edilen özellikler yalnızca deneyle değil; kriptografik indirgeme (reduction proof), model kontrolü (Tamarin / ProVerif) veya sembolik yürütme ile desteklenir.
3. **Sistematik Değerlendirme ve Ek Yük (Overhead) Ölçümü:** Savunma mekanizmasının güvenlik kapsamı (gerçek CVE'ler veya kıyaslama paketleri üzerinde) ile CPU, bellek ve gecikme maliyeti birlikte raporlanır.
4. **Etik ve Koordineli Bildirim (Coordinated Disclosure):** Gerçek sistemlerde yeni zafiyet keşfedildiğinde yayın öncesi üreticiye standart bildirim süresi (genellikle 90 gün) tanınır ve etik değerlendirme bölümü makaleye eklenir.

---

## 3. Önde Gelen Akademik Konferanslar ("Big Four") ve Dergiler

- **Dört Büyük Güvenlik Konferansı (Tier-1):** **IEEE S&P** (*Symposium on Security and Privacy*), **USENIX Security**, **ACM CCS** (*Computer and Communications Security*), **NDSS** (*Network and Distributed System Security*).
- **Kriptografi ve Sistem Kesişimi:** **CRYPTO**, **EUROCRYPT**, **ASIACRYPT**; **SOSP**, **OSDI**.
- **Dergiler:** *IEEE Transactions on Information Forensics and Security (TIFS)*, *IEEE Transactions on Dependable and Secure Computing (TDSC)*, *ACM TOPS*.

---

## 4. Tez Önerisi (Thesis Proposal) Hazırlık Kontrol Listesi

- [ ] **Tehdit Modeli ve TCB:** Saldırgan varsayımları ve korunan güvenlik özellikleri çelişkisiz biçimde tanımlandı.
- [ ] **Literatür Karşılaştırması (SoK):** Mevcut savunma veya analiz yöntemlerinin neden yetersiz kaldığı tablo ile gösterildi.
- [ ] **Prototip ve Deney Tasarımı:** Tekrarlanabilir test düzeneği (izole laboratuvar, kıyaslama veri seti) belirlendi.
- [ ] **Etik ve Yasal Uyum:** İnsan denekleri, canlı ağ taraması veya zafiyet bildirimi için etik kurul / disclosure planı hazırlandı.
- [ ] **Eser Değerlendirmesi (Artifact Evaluation):** Kod ve deney betiklerinin konferans *Artifact Evaluation* ölçütlerine uygun paketlenmesi planlandı.
