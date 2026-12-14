[← Kademe](./README.md) · [📚 Bölüm](../README.md) · [🌌 UAOS Ana Sayfa](../../../readme.md)

# 🎓 Dağıtık Bulut Sistemleri Literatürü, Konsensüs ve Araştırma Metodolojisi

### *AWS Certified Architect · Kademe 05 Ders ve Uygulama Modülü*

> *“Büyük ölçekli bulut servisleri sabit doğruluk varsayımına değil; gecikmeleri, kuyruk sapmalarını (tail latency) ve kısmi arızaları yöneten istatistiksel sağlamlığa dayanır.”* — **Jeffrey Dean & Luiz André Barroso**

---

## 🎯 Modülün Amacı

Kademe 05; bulut bilişim mimarisi, dağıtık veri tabanları ve otonom güvenilirlik mühendisliği üzerine derin teknik incelemeler ve akademik araştırmalar yapacak mimarlara kurucu literatürü ve deneysel kıyaslama yöntemlerini sunar.

---

## 🏛️ Kurucu Makaleler ve Bulut Sistemleri Kanonu

| Yazar / Kurum | Kurucu Makale / Eser | Sistem Mimarisine Katkısı |
| :--- | :--- | :--- |
| **Jeffrey Dean & L. A. Barroso** | *The Tail at Scale* (CACM, 2013) | Büyük ölçekli dağıtık isteklerde $p99$ kuyruk gecikmesini düşürmek için hedged requests yöntemini tanımladı |
| **Giuseppe DeCandia vd. (Amazon)** | *Dynamo: Amazon's Highly Available Key-value Store* (SOSP, 2007) | Tutarlı karma (consistent hashing), vektör saatleri ve quorum ($N, R, W$) mimarisini popülerleştirdi |
| **Marc Brooker (AWS)** | *Amazon Builders' Library* / *Lambda & SnapStart* | Sunucusuz izolasyon (Firecracker microVM) ve kontrol düzlemi statik kararlılığını (*static stability*) formalize etti |
| **Leslie Lamport** | *Time, Clocks, and the Ordering of Events* | Dağıtık sistemlerde mantıksal saatler ve Paxos konsensüs temelini kurdu |
| **Eric Brewer** | *CAP Twelve Years Later* | Ağ bölünmesi (P) anında Tutarlılık (C) ile Erişilebilirlik (A) arasındaki pratik ödünleşimi açıkladı |

---

## 🔬 Bulut Mimarisi Deneysel Araştırma Metodolojileri

1. **Kuyruk Gecikmesi (*Tail Latency*) Profilleme:** Ortalama değil $p50, p95, p99, p99.9$ persentiller üzerinden yük altında performans eğrisi çıkarılır.
2. **Biçimsel Doğrulama (TLA+):** Amazon S3, DynamoDB ve Aurora gibi kritik sistemlerde kilitlenme ve veri kaybı senaryolarını önceden yakalamak için TLA+ durum uzayı modellemesi kullanılır.
3. **Karşılaştırmalı Maliyet-Performans Pareto Analizi:** Eşdeğer iş yükü altında sunucusuz, konteyner (Fargate) ve ayrılmış VM kümelerinin birim istek maliyeti ($/1M req) modellenir.

---

## 📚 Başlıca İndeksli Yayınlar

- *ACM Symposium on Operating Systems Principles (SOSP)* & *USENIX OSDI / NSDI*
- *USENIX ATC*, *ACM Symposium on Cloud Computing (SoCC)*, *IEEE Transactions on Cloud Computing*

---

## ✅ Mimari Araştırma & RFC Kontrol Listesi

- [ ] Tüm arıza modları (tek AZ çökmesi, kontrol düzlemi kesintisi, ağ gecikme artışı, zehirli mesaj) analiz edildi.
- [ ] Tutarlılık modeli (güçlü vs. nihai tutarlılık) ve quorum ($R + W > N$) gereksinimleri açıkça belirlendi.
- [ ] Ölçüm deneylerinde soğuk başlangıç (*cold start*) ve sıcak durum (*warm*) istatistikleri ayrı raporlandı.
