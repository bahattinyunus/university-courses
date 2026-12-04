[← Kademe](./README.md) · [📚 Bölüm](../README.md) · [🌌 UAOS Ana Sayfa](../../../readme.md)

# 🌐 Yazılım Mühendisliği Terminolojisi ve Akademik Hazırlık Modülü
### *Yazılım Mühendisliği · Kademe 00 Ders ve Uygulama Modülü*

> *“Programlar insanların okuması için yazılmalı ve yalnızca tesadüfen makineler tarafından çalıştırılmalıdır.”* — **Harold Abelson & Gerald Jay Sussman**

Bu modül, **Yazılım Mühendisliği** eğitimine başlayan öğrencinin küresel teknik literatürü doğru kavramlarla okuyabilmesi, mimari karar kayıtlarını (ADR) ve biçimsel spesifikasyon notasyonlarını anlayabilmesi ve profesyonel iş birliği araçlarını kurabilmesi için hazırlanmıştır.

---

## 1. Çekirdek TR / EN Terminoloji Sözlüğü

| Türkçe Terim | İngilizce Karşılık | Epistemik ve Teknik Tanım |
| :--- | :--- | :--- |
| **Gereksinim Mühendisliği** | Requirements Engineering | Paydaş ihtiyaçlarının işlevsel ve işlevsel olmayan (NFR) ölçülebilir sözleşmelere dönüştürülmesi süreci. |
| **İç Bağlılık** | Cohesion | Bir modül veya sınıf içindeki sorumlulukların tek bir kavramsal amaca hizmet etme derecesi (yüksek olması istenir). |
| **Dış Bağımlılık** | Coupling | İki yazılım bileşeni arasındaki yapısal bağımlılık şiddeti (gevşek/düşük olması istenir). |
| **Sınırlı Bağlam** | Bounded Context | Alan Güdümlü Tasarımda (DDD) belirli bir ortak dilin (Ubiquitous Language) ve modelin geçerli olduğu açık sınır. |
| **Mimari Karar Kaydı** | Architecture Decision Record (ADR) | Önemli bir tasarım kararını, bağlamını, alternatiflerini ve sonuçlarını sürüm kontrollü belgeleyen kısa teknik kayıt. |
| **Değişmez** | Invariant | Sistemin her geçerli durumunda veya her işlem sonrasında daima doğru kalması gereken mantıksal koşul. |
| **Güvenlik Özelliği** | Safety Property | Sistemin yürütmesi boyunca "kötü bir durumun asla gerçekleşmeyeceğini" ifade eden zamansal mantık koşulu. |
| **Canlılık Özelliği** | Liveness Property | Sistemin yürütmesi boyunca "istenilen iyi bir durumun eninde sonunda gerçekleşeceğini" garanti eden koşul. |
| **Teknik Borç** | Technical Debt | Kısa vadeli teslimat hızı uğruna yapılan tasarım kestirmelerinin gelecekteki bakım maliyetinde oluşturduğu faiz. |
| **Sözleşme Testi** | Contract Testing | İki servis arasındaki API/olay şemasının tüketici ve üretici tarafında uyumlu kaldığını doğrulayan otomatik test. |
| **Özellik Tabanlı Test** | Property-Based Testing | Tekil örnek girdiler yerine rastgele üretilen yüzlerce girdi üzerinde sistem değişmezlerini sınayan test yaklaşımı. |
| **Sürekli Teslimat** | Continuous Delivery (CD) | Kodun her değişiklikte otomatik testlerden geçerek her an üretime alınabilir durumda tutulması disiplini. |
| **Gözlemlenebilirlik** | Observability | Bir yazılım sisteminin iç durumunun yalnızca dış çıktılarından (log, metrik, iz/trace) çıkarsanabilme yeteneği. |
| **Evrimsel Mimari** | Evolutionary Architecture | Mimari uygunluk fonksiyonları (fitness functions) aracılığıyla artımlı ve güdümlü değişimi destekleyen tasarım yaklaşımı. |

---

## 2. Notasyonel ve Modelleme Konvansiyonları

Yazılım mühendisliği belgelerinde ve akademik yayınlarda (ICSE, FSE, IEEE Software) aşağıdaki gösterim kuralları standart kabul edilir:

- **C4 Mimari Diyagram Hiyerarşisi:** Sistemler dört yakınlaştırma seviyesinde belgelenir: *Context* (Bağlam), *Container* (Kapsayıcı), *Component* (Bileşen) ve *Code* (Kod).
- **Hoare Üçlüleri (Ön/Son Koşullar):** Bir $C$ program parçasının doğruluğu $\{P\}\; C \;\{Q\}$ biçiminde yazılır; $P$ önkoşul (precondition), $Q$ sonkoşul (postcondition) anlamındadır.
- **Zamansal Mantık Operatörleri (LTL / TLA+):** $\Box P$ ("her zaman $P$" — güvenlik), $\Diamond P$ ("eninde sonunda $P$" — canlılık), $P \leadsto Q$ ("$P$ olursa eninde sonunda $Q$ olur").
- **Anlamsal Sürümleme (SemVer):** `MAJOR.MINOR.PATCH` kuralı geriye dönük uyumsuz API değişikliklerini (`MAJOR`) kesin biçimde işaretler.

---

## 3. Teknik Doküman, RFC ve Makale Okuma Stratejisi

1. **Bağlam ve Sorun Çerçevesi (10 dk):** Tasarım dokümanının (RFC/ADR) veya makalenin hangi sosyo-teknik darboğazı çözdüğünü ve *kapsam dışı* (non-goals) bıraktığı alanları belirleyin.
2. **Ödünleşim ve Risk Analizi (30 dk):** Önerilen mimarinin hangi kalite niteliklerini (gecikme, tutarlılık, değiştirilebilirlik) yükselttiğini ve hangilerinden feragat ettiğini matris haline getirin.
3. **Doğrulama Kanıtlarının İncelenmesi (45 dk):** İddiaların yalnızca anekdotlara mı yoksa ampirik metriklere, deneysel kod tabanı analizlerine veya biçimsel model kontrolüne mi dayandığını sorgulayın.

---

## 4. Kademe 00 Önkoşul ve Çalışma Ortamı Kontrol Listesi

- [ ] **Git ve İş Birliği Akışı:** Trunk-Based Development veya GitFlow dallanma stratejisi, Pull Request inceleme etiği ve `git bisect` ile regresyon tespiti.
- [ ] **ADR Şablonu Oluşturma:** `docs/adr/0001-record-architecture-decisions.md` dosyasını MADR standardına göre yazıp sürüm kontrolüne alma.
- [ ] **Otomatik Kalite Kapıları:** Bir projede linter, biçimlendirici (formatter) ve temel birim testlerini çalıştıran `pre-commit` ve CI (GitHub Actions) hattı kurma.
- [ ] **Diyagram Olarak Kod (Diagrams as Code):** Mermaid veya PlantUML kullanarak bir sistemin C4 Bağlam ve Kapsayıcı diyagramlarını metin tabanlı çizme.
- [ ] **Teknik İngilizce Okuma Alışkanlığı:** Haftada en az bir mühendislik tasarım yazısı (ör. Martin Fowler, AWS Builders' Library veya IEEE Software makalesi) okuyup 200 kelimelik Türkçe özet çıkarma.
