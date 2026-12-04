[← Kademe](./README.md) · [📚 Bölüm](../README.md) · [🌌 UAOS Ana Sayfa](../../../readme.md)

# 🛡️ Siber Güvenlik Mühendisliği Terminolojisi ve Akademik Hazırlık

### *Siber Güvenlik Mühendisliği · Kademe 00 Ders ve Uygulama Modülü*

> *“Güvenlik bir ürün değil, sürekli doğrulanan bir mühendislik sürecidir.”* — **Bruce Schneier**

---

## 1. Modülün Amacı ve Kapsamı

Siber Güvenlik Mühendisliği; kriptografi, ağ protokolleri, işletim sistemi çekirdeği, yazılım güvenliği ve tehdit istihbaratının kesişiminde yer alır. Bu hazırlık modülü, öğrencinin RFC dokümanlarını, CVE/CWE zafiyet kayıtlarını, MITRE ATT&CK matrisini ve uluslararası güvenlik makalelerini doğru kavramsal zeminle okuyabilmesi için temel terminoloji, notasyon ve hazırlık gereksinimlerini sunar.

---

## 2. Çekirdek Terminoloji Sözlüğü (TR / EN)

| Türkçe Terim | İngilizce Karşılığı | Teknik Tanım ve Kullanım Bağlamı |
| :--- | :--- | :--- |
| **Gizlilik–Bütünlük–Erişilebilirlik** | CIA Triad | Bilgi güvenliğinin üç kurucu özelliği: *Confidentiality, Integrity, Availability*. |
| **Saldırı Yüzeyi** | Attack Surface | Bir sistemin yetkisiz aktörlere açık olan tüm giriş noktaları ve bileşenlerinin toplamı. |
| **Zafiyet / Güvenlik Açığı** | Vulnerability | Tasarım, kod veya yapılandırmadaki istismar edilebilir zayıflık (CVE ile izlenir). |
| **İstismar Kodu** | Exploit | Bir zafiyeti tetikleyerek yetkisiz kod çalıştırma veya bilgi sızdırma sağlayan mekanizma. |
| **Sıfır Gün Zafiyeti** | Zero-Day Vulnerability | Üretici tarafından henüz bilinmeyen veya yaması yayınlanmamış aktif güvenlik açığı. |
| **En Az Yetki İlkesi** | Principle of Least Privilege | Bir öznenin yalnızca görevini yerine getirmek için zorunlu minimum izinlere sahip olması. |
| **Derinlemesine Savunma** | Defense in Depth | Tek bir kontrol aşılırsa diğerlerinin saldırıyı durdurduğu çok katmanlı güvenlik mimarisi. |
| **Sıfır Güven Mimarisi** | Zero Trust Architecture | Ağ konumuna bakılmaksızın her isteğin sürekli kimlik ve yetki doğrulamasından geçmesi. |
| **Kimlik Doğrulama** | Authentication (AuthN) | İddia edilen kimliğin parola, kriptografik anahtar veya biyometri ile kanıtlanması. |
| **Yetkilendirme** | Authorization (AuthZ) | Kimliği doğrulanmış öznenin hangi kaynak üzerinde hangi işlemi yapabileceğinin belirlenmesi. |
| **Tehdit Modelleme** | Threat Modeling | Sistem mimarisindeki olası saldırı vektörlerinin sistematik analizi (STRIDE, PASTA). |
| **Yanal Hareket** | Lateral Movement | Saldırganın ilk erişim sonrası ağ içinde başka sistemlere sıçraması ve yetki yükseltmesi. |
| **Kriptografik Özet** | Cryptographic Hash | Keyfi uzunluktaki girdiyi sabit boyutlu, çakışmaya dirençli çıktıya dönüştüren tek yönlü işlev. |
| **İnkâr Edememe** | Non-Repudiation | Bir işlemin veya mesajın göndericisi tarafından sonradan reddedilememesi (dijital imza). |
| **Olay Müdahalesi** | Incident Response (IR) | Güvenlik ihlallerini tespit, sınırlandırma, temizleme ve kurtarma süreçlerinin bütünü. |

---

## 3. Notasyon, Protokol ve Taksonomi Standartları

- **Kriptografik Notasyon:** Düz metin $M$, şifreli metin $C$, simetrik anahtar $K$, açık/gizli anahtar çifti $(pk, sk)$, şifreleme $E_K(M)$, deşifreleme $D_K(C)$, özet $H(M)$, dijital imza $\operatorname{Sign}_{sk}(M)$.
- **Zafiyet ve Zayıflık Sınıflandırması:** **CVE** (*Common Vulnerabilities and Exposures*), **CWE** (*Common Weakness Enumeration*) ve risk puanlaması için **CVSS v4.0**.
- **Protokol ve Teknik Belgeler:** İnternet standartları için **IETF RFC** serisi (ör. TLS 1.3 için RFC 8446), saldırı taktikleri için **MITRE ATT&CK** ve uygulama güvenliği için **OWASP ASVS**.

---

## 4. Teknik Okuma ve Zafiyet Analizi Stratejisi

1. **RFC ve Protokol Okuma:** Önce *Abstract*, *Security Considerations* ve durum makinesi (state machine) diyagramları okunur; *MUST / SHOULD / MAY* (RFC 2119) bağlayıcılık anahtar kelimelerine dikkat edilir.
2. **CVE / Advisory İnceleme:** Kök neden (CWE sınıfı), etkilenen sürüm aralığı, istismar ön koşulları ve yama (patch diff) birlikte analiz edilir.
3. **Etik Sınırlar:** Tüm uygulamalar yalnızca izole sanal laboratuvar ortamlarında veya açık yazılı izin (yetkili kapsam) dahilinde yürütülür.

---

## 5. Ön Koşul Hazırlık Kontrol Listesi

- [ ] **İşletim Sistemleri:** Linux dosya izinleri, süreç/bellek modeli, `systemd`, temel kabuk betikleme (`bash`) ve sanal makine izolasyonu kuruldu.
- [ ] **Bilgisayar Ağları:** OSI ve TCP/IP katmanları, IP alt ağlama (CIDR), DNS, HTTP/HTTPS ve temel `tcpdump`/`Wireshark` kullanımı pekiştirildi.
- [ ] **Programlama:** Python 3.11+ ve temel C bellek yönetimi (işaretçiler, yığın/yığınak ayrımı) gözden geçirildi.
- [ ] **Ayrık Matematik:** Modüler aritmetik, asal sayılar ve temel mantık kapıları (XOR özellikleri) tekrar edildi.
- [ ] **Etik ve Hukuk:** Sorumlu bildirim (Responsible / Coordinated Vulnerability Disclosure) ilkeleri ve TCK bilişim suçları çerçevesi incelendi.
