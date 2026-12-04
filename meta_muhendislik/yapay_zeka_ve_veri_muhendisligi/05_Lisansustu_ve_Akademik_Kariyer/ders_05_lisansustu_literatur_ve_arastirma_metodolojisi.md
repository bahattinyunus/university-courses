[← Kademe](./README.md) · [📚 Bölüm](../README.md) · [🌌 UAOS Ana Sayfa](../../../readme.md)

# 🎓 Lisansüstü Yapay Zeka Literatürü ve Bilimsel Araştırma Metodolojisi

### *Yapay Zeka ve Veri Mühendisliği · Kademe 05 Ders ve Uygulama Modülü*

> *“İyi bir araştırma sorusu, mevcut en iyi algoritmanın nerede ve neden başarısız olduğunu kesin biçimde gösterebilendir.”* — **Yann LeCun**

---

## 1. Kanonik Lisansüstü Makale Okuma Listesi

Aşağıdaki öncü makaleler, modern yapay zeka araştırmalarının kavramsal kırılma noktalarını oluşturur ve her lisansüstü öğrencisinin birincil kaynaktan incelemesi beklenir:

| # | Makale Başlığı | Yazarlar ve Yıl | Temel Katkı |
| :-: | :--- | :--- | :--- |
| 1 | *ImageNet Classification with Deep Convolutional Neural Networks* | Krizhevsky, Sutskever, Hinton (2012) | GPU üzerinde derin CNN devrimi ve ReLU/Dropout kullanımı |
| 2 | *Deep Residual Learning for Image Recognition* | He, Zhang, Ren, Sun (2016) | Artık bağlantılarla (ResNet) çok derin ağların eğitilebilirliği |
| 3 | *Attention Is All You Need* | Vaswani et al. (2017) | Yinelemesiz tamamen öz-dikkat tabanlı Transformer mimarisi |
| 4 | *Denoising Diffusion Probabilistic Models* | Ho, Jain, Abbeel (2020) | Yüksek kaliteli üretken modellemede difüzyon süreçleri |
| 5 | *Scaling Laws for Neural Language Models* | Kaplan et al. (2020) | Veri, parametre ve işlem bütçesi arasındaki güç yasası ilişkisi |
| 6 | *LoRA: Low-Rank Adaptation of Large Language Models* | Hu et al. (2021) | Büyük modellerin düşük dereceli matris güncellemeleriyle uyarlanması |
| 7 | *Training Language Models to Follow Instructions with Human Feedback* | Ouyang et al. (2022) | RLHF ile talimat takibi ve insan tercihlerine hizalama |
| 8 | *Direct Preference Optimization (DPO)* | Rafailov et al. (2023) | Ayrı ödül modeli olmadan kapalı form tercih optimizasyonu |

---

## 2. Deneysel Yapay Zeka Araştırma Metodolojisi

Bilimsel olarak savunulabilir bir yapay zeka çalışması yalnızca yüksek bir kıyaslama (benchmark) skoru üretmekle yetinmez; nedensel mekanizmayı kanıtlar:

1. **Yanlışlanabilir Hipotez Kurma:** “Önerilen yöntem daha iyidir” yerine “Önerilen düzenlileştirici, dağılım dışı (OOD) veride kalibrasyon hatasını en az %15 düşürür” biçiminde ölçülebilir hipotez yazılır.
2. **Sıkı Ablasyon Tasarımı:** Önerilen her bileşen tek tek kapatılarak katkısı izole edilir; hesaplama bütçesi (FLOPs, duvar saati süresi) taban modellerle eşitlenir.
3. **İstatistiksel Anlamlılık:** Tek bir rastgele tohumla raporlama yapılmaz; en az 3–5 farklı tohum üzerinden ortalama $\pm$ standart sapma ve güven aralığı (veya eşleştirilmiş bootstrap testi) sunulur.
4. **Tekrarlanabilirlik Paketi:** Kod, hiperparametre dosyaları, veri bölme indeksleri ve ortam sürümleri kamuya açık bir depo ve DOI ile arşivlenir.

---

## 3. Önde Gelen Akademik Konferanslar ve Dergiler (Tier-1 Venues)

- **Genel Makine Öğrenmesi:** **NeurIPS** (Advances in Neural Information Processing Systems), **ICML** (International Conference on Machine Learning), **ICLR** (International Conference on Learning Representations).
- **Bilgisayarlı Görü ve NLP:** **CVPR**, **ICCV**, **ECCV**; **ACL**, **EMNLP**, **NAACL**.
- **Veri Madenciliği ve Sistemler:** **KDD**, **SIGMOD**, **VLDB**, **MLSys**.
- **Dergiler:** *Journal of Machine Learning Research (JMLR)*, *IEEE TPAMI*, *Nature Machine Intelligence*.

---

## 4. Tez Önerisi (Thesis Proposal) Hazırlık Kontrol Listesi

- [ ] **Araştırma Boşluğu (Research Gap):** Son 3 yılın Tier-1 literatürü taranarak çözülmemiş problem net biçimde sınırlandırıldı.
- [ ] **Problem Formülasyonu:** Girdi/çıktı uzayları, varsayımlar ve başarı metrikleri matematiksel olarak tanımlandı.
- [ ] **Ön Deneyler (Pilot Study):** Önerilen yaklaşımın uygulanabilirliğini gösteren küçük ölçekli taban karşılaştırması tamamlandı.
- [ ] **Hesaplama ve Veri Planı:** Gerekli GPU saat bütçesi, veri lisansları ve etik kurul gereksinimleri doğrulandı.
- [ ] **Yayın ve Zaman Çizelgesi:** 12–24 aylık kilometre taşları, hedef konferans son gönderim tarihleriyle hizalandı.
