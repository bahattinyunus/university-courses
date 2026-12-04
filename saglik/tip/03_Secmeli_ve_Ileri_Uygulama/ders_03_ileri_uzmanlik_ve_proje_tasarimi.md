[← Kademe](./README.md) · [📚 Bölüm](../README.md) · [🌌 UAOS Ana Sayfa](../../../readme.md)

# 🔬 İleri Tıbbi Uzmanlık: Hassas Onkoloji, Klinik Yapay Zekâ ve Proje Tasarımı

### *Tıp · Kademe 03 Ders ve Uygulama Modülü*

> *“Geleceğin tıbbı, her hastayı istatistiksel bir ortalama olarak değil, benzersiz bir biyolojik sistem olarak ele alacaktır.”* — **Leroy Hood**

---

## 🎯 Modülün Amacı

Kademe 03, temel hekimlik yetkinliklerinin ötesine geçerek çağdaş tıbbın dönüşüm alanlarına odaklanır. Öğrenciler; **Hassas (Kişiselleştirilmiş) Onkoloji**, **Klinik Yapay Zekâ ve Karar Destek Sistemleri**, **Translasyonel Biyomedikal Araştırma** ve **Küresel Halk Sağlığı** kulvarlarında derinleşerek gerçek bir klinik araştırma veya dijital sağlık prototipi tasarlar.

---

## 🧭 İleri Uzmanlık Kulvarları Karşılaştırma Matrisi

| Uzmanlık Kulvarı | Temel Teknolojiler ve Metodoloji | Klinik Uygulama Örnekleri | Başlıca Etik ve Regülatif Odak |
| :--- | :--- | :--- | :--- |
| **Hassas Onkoloji & Genomik Tıp** | Yeni nesil dizileme (NGS), likit biyopsi (ctDNA), CAR-T, immün kontrol noktası inhibitörleri | *EGFR/ALK* hedefli akciğer kanseri tedavisi, *BRCA1/2* PARP inhibitörleri | Genetik veri mahremiyeti, insidental bulguların bildirimi |
| **Klinik Yapay Zekâ & Radyomik** | Derin öğrenme (CNN/ViT), NLP (elektronik sağlık kayıtları), federatif öğrenme | Diyabetik retinopati taraması, BT'de pulmoner nodül tespiti, sepsis erken uyarı | Algoritmik önyargı, açıklanabilirlik (XAI), MDR/FDA SaMD onayı |
| **Translasyonel Rejeneratif Tıp** | CRISPR-Cas9 gen düzenleme, iPSC kök hücreler, organoid modeller | Orak hücreli anemi gen terapisi, doku mühendisliği greftleri | Uzun dönem onkojenite takibi, germ hattı kısıtları |
| **Dijital Epidemiyoloji & Halk Sağlığı** | Gerçek yaşam verisi (RWD), zaman serisi salgın modelleme, sağlık ekonomisi (QALY) | Antimikrobiyal direnç gözetimi, aşı etkililik analizleri | Sağlıkta eşitlik, veri anonimizasyonu (KVKK/GDPR) |

---

## 🏗️ İleri Klinik Araştırma / Dijital Sağlık Bitirme Projesi Tasarımı

Bu modülün sonunda her öğrenci, klinik bir soruna çözüm üreten kapsamlı bir **Bitirme Tasarımı (Capstone Blueprint)** sunar. Örnek proje çerçevesi:

### Örnek Proje: *Yoğun Bakımda Sepsis Erken Uyarı Sistemi Validasyon Protokolü*
1. **Klinik Problem (PICO Çerçevesi):**
   - **P (Population):** Erişkin yoğun bakım ünitesinde yatan $\ge 18$ yaş hastalar.
   - **I (Intervention):** Saatlik vital bulgu ve laktat verilerini işleyen gradyan artırmalı makine öğrenmesi (XGBoost) tabanlı erken uyarı skoru.
   - **C (Comparison):** Standart hemşire/hekim izlemi ve qSOFA skoru.
   - **O (Outcome):** Sepsis tanısından 6 saat önce öngörü duyarlılığı (AUROC, AUPRC) ve ilk antibiyotiğe kadar geçen süre (*time-to-antibiotic*).
2. **Veri Yönetişimi ve Önyargı Denetimi:** MIMIC-IV veya yerel etik kurul onaylı anonimleştirilmiş kohort üzerinde zamansal doğrulama (*temporal validation*) ve yaş/cinsiyet alt grup performans analizi.
3. **Klinik Entegrasyon:** Alarm yorgunluğunu (*alert fatigue*) önlemek için pozitif öngörü değeri (PPV) eşik optimizasyonu ve HL7 FHIR üzerinden hastane bilgi yönetim sistemine entegrasyon planı.

---

## 📊 Bitirme Projesi Değerlendirme Rubriği

| Değerlendirme Ölçütü | Ağırlık | Üstün Düzey Performans (90–100) | Geliştirilmesi Gereken Düzey (<60) |
| :--- | :---: | :--- | :--- |
| **Klinik Gereksinim ve PICO Netliği** | %20 | Karşılanmamış klinik ihtiyaç güncel literatürle somutlaştırılmış | Belirsiz hipotez, zayıf klinik gerekçe |
| **Metodolojik ve Biyoistatistiksel Sağlamlık** | %30 | Örneklem gücü, karıştırıcı (*confounder*) kontrolü ve validasyon eksiksiz | Seçim yanlılığı veya veri sızıntısı (*data leakage*) mevcut |
| **Etik, Hukuki ve Güvenlik Uyumu** | %20 | Aydınlatılmış onam, KVKK/HIPAA ve klinik risk analizi tam | Veri güvenliği ve etik kurul gereklilikleri ihmal edilmiş |
| **Translasyonel Uygulanabilirlik** | %15 | Gerçek klinik iş akışına uyumlu, maliyet-etkililik değerlendirilmiş | Yalnızca teorik kurgu, pratik uygulama engelleri belirsiz |
| **Akademik Sunum ve Savunma** | %15 | ICMJE/CONSORT-AI uyumlu yapı, net görselleştirme ve güçlü savunma | Eksik kaynakça, savunmada metodolojik tutarsızlık |

---

## 📚 İleri Okuma ve Standart Kılavuzlar

- **Topol, E.**, *Deep Medicine: How Artificial Intelligence Can Make Healthcare Human Again* — Klinik yapay zekâ vizyonu.
- **CONSORT-AI & SPIRIT-AI Uzantıları** (*Nature Medicine / BMJ*, 2020) — Yapay zekâ içeren klinik çalışma protokol ve raporlama standartları.
- **ESMO & NCCN Hassas Onkoloji Kılavuzları** — Moleküler tümör kurulları (*Molecular Tumor Board*) karar çerçeveleri.
