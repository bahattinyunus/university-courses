[← Kademe](./README.md) · [📚 Bölüm](../README.md) · [🌌 UAOS Ana Sayfa](../../../readme.md)

# 🎓 Lisansüstü Literatür, Sistem Araştırmaları ve Metodoloji
### *Bilgisayar Mühendisliği · Kademe 05 Ders ve Uygulama Modülü*

> *“İyi bir sistem makalesi yalnızca ‘inşa ettik ve çalıştı’ demez; neden başka türlü olamayacağını ve hangi varsayımların kırıldığını gösterir.”* — **Butler Lampson** (sistem tasarımı ilkeleri)

Bu modül, yüksek lisans ve doktora düzeyinde bilgisayar mühendisliği araştırması yürütecek adaylara kanonik literatür okuma disiplini, deneysel kıyaslama (benchmarking) metodolojisi, hakemli konferans standartları ve tez önerisi hazırlama çerçevesi sunar.

---

## 1. Kanonik Lisansüstü Makale Okuma Listesi

| Yıl | Yazarlar | Makale Başlığı | Yayın Yeri | Çekirdek Katkı |
| :---: | :--- | :--- | :--- | :--- |
| 1978 | Leslie Lamport | *Time, Clocks, and the Ordering of Events in a Distributed System* | CACM | Mantıksal saatler, *happens-before* ($\to$) ilişkisi ve durum makinesi replikasyonu. |
| 1985 | M. Fischer, N. Lynch, M. Paterson | *Impossibility of Distributed Consensus with One Faulty Process* | JACM | Asenkron ağlarda tek bir çökme hatası altında deterministik konsensüsün imkânsızlığı (FLP). |
| 2003 | S. Ghemawat, H. Gobioff, S.-T. Leung | *The Google File System* | SOSP | Emtia donanım üzerinde arızayı norm kabul eden büyük ölçekli dağıtık dosya sistemi. |
| 2004 | J. Dean & S. Ghemawat | *MapReduce: Simplified Data Processing on Large Clusters* | OSDI | Fonksiyonel soyutlama ile veri yerelliği odaklı büyük ölçekli paralel hesaplama modeli. |
| 2006 | F. Chang et al. | *Bigtable: A Distributed Storage System for Structured Data* | OSDI | LSM-Tree/SSTable ve dağıtık kilit servisi (Chubby) tabanlı sütun ailesi depolama. |
| 2014 | D. Ongaro & J. Ousterhout | *In Search of an Understandable Consensus Algorithm (Raft)* | USENIX ATC | Lider seçimi, günlük replikasyonu ve güvenliği ayrıştıran anlaşılır konsensüs protokolü. |
| 2017 | A. Vaswani et al. | *Attention Is All You Need* | NeurIPS | Özyinelemesiz öz-dikkat (self-attention) mekanizması ile paralel donanım uyumlu Transformer mimarisi. |
| 2018 | P. Kocher et al. | *Spectre Attacks: Exploiting Speculative Execution* | IEEE S&P | Spekülatif yürütme ve önbellek yan kanallarının donanım izolasyon sınırlarını aşması. |

---

## 2. Deneysel ve Biçimsel Araştırma Metodolojisi

Bilgisayar mühendisliğinde akademik katkı iki ana metodolojik eksende doğrulanır:

1. **Deneysel Sistem Değerlendirmesi (Empirical Systems Evaluation):**
   - **Karşılaştırmalı Temel Çizgi (Baseline):** Önerilen sistem, en güncel açık kaynak rakip (state-of-the-art) ile özdeş donanım, çekirdek sürümü ve iş yükü altında kıyaslanır.
   - **İstatistiksel Titizlik:** Yalnızca aritmetik ortalama değil; medyan (p50), kuyruk gecikmeleri (p95, p99, p99.9) ve güven aralıkları (confidence intervals) raporlanır.
   - **Ablasyon Analizi (Ablation Study):** Sistemdeki her bir optimizasyon bileşeni tek tek devre dışı bırakılarak performans artışına gerçek katkısı izole edilir.
   - **Eser Değerlendirmesi (Artifact Evaluation):** ACM *Artifacts Available / Functional / Reproduced* rozet standartlarına uygun kapsayıcı (container) ve betik paylaşımı yapılır.
2. **Biçimsel Modelleme ve İspat:**
   - Dağıtık protokoller için **TLA+ / TLC** model kontrolü; derleyici ve çekirdek bileşenleri için **Coq / Lean 4 / Isabelle** ile mekanize doğruluk ispatı (ör. CompCert, seL4 çizgisi).

---

## 3. A* Düzeyi Konferanslar ve Hakemli Dergiler

- **İşletim ve Dağıtık Sistemler:** SOSP (ACM), OSDI (USENIX), EuroSys, NSDI (Ağ Sistemleri), USENIX ATC.
- **Bilgisayar Mimarisi:** ISCA, MICRO, HPCA, ASPLOS.
- **Programlama Dilleri ve Derleyiciler:** PLDI, POPL, OOPSLA, CGO.
- **Algoritmalar ve Kuram:** STOC, FOCS, SODA; dergiler: *Journal of the ACM (JACM)*, *IEEE Transactions on Computers*, *ACM TOCS*.

---

## 4. Tez Önerisi (Thesis Proposal) Kontrol Listesi

- [ ] **Araştırma Sorusu (Research Question):** Yanlışlanabilir, dar kapsamlı ve ölçülebilir bir hipotez cümlesi formüle edildi.
- [ ] **Literatür Boşluğu (Gap Analysis):** En az 25–40 birincil A*/A konferans makalesi sınıflandırılarak mevcut yaklaşımların kırılma noktaları gösterildi.
- [ ] **Tehdit ve Varsayım Modeli:** Hangi arıza türlerinin (crash-stop, crash-recovery, Byzantine) veya donanım kısıtlarının kapsam içi/dışı olduğu açıkça yazıldı.
- [ ] **Değerlendirme Planı:** Kullanılacak iş yükleri (ör. YCSB, TPC-C, SPEC CPU), donanım topolojisi ve başarı metrikleri önceden belirlendi.
- [ ] **Etik ve Tekrarlanabilirlik Taahhüdü:** Açık kaynak lisans, veri kümesi gizliliği ve deney betiklerinin arşivlenme stratejisi tanımlandı.
