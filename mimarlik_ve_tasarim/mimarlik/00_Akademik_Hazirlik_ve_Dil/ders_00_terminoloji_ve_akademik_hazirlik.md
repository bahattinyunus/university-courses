[← Kademe](./README.md) · [📚 Bölüm](../README.md) · [🌌 UAOS Ana Sayfa](../../../readme.md)

# 🏛️ Mimarlık Terminolojisi, Tasarı Geometri Dili ve Stüdyo Hazırlığı

### *Mimarlık · Kademe 00 Ders ve Uygulama Modülü*

> *“Mimarlıkta sağlamlık, kullanışlılık ve güzellik birbirinden ayrılamaz; çizim ise bu üçünün kâğıt ve mekân üzerindeki ortak alfabesidir.”* — **Vitruvius (uyarlama)**

---

## 1. Modülün Amacı ve Kapsamı

Bu hazırlık modülü; mimarlık stüdyosuna girmeden önce **ortografik ve aksonometrik çizim dilini**, **taşıyıcı sistem ve yapı fiziği temel terimlerini**, **tarihi/çağdaş mimarlık sözlüğünü** ve **BIM/CAD hazırlık konvansiyonlarını** iki dilli (TR/EN) olarak kazandırır.

---

## 2. Çekirdek Mimarlık ve Tektonik Terminolojisi (TR / EN Sözlük)

| Türkçe Terim | İngilizce Karşılık | Sembol / Kısaltma | Kavramsal Açıklama |
| :--- | :--- | :--- | :--- |
| **Sağlamlık, İşlev, Güzellik** | Firmness, Commodity, Delight | *Firmitas, Utilitas, Venustas* | Vitruvius'un mimarlığın kalıcılığını tanımlayan kurucu üçlü ilkesi |
| **Ortografik İzdüşüm** | Orthographic Projection | `Plan / Kesit / Görünüş` | 3B kütlenin dik açısal düzlemlere ölçekli olarak aktarımı |
| **Aksonometrik / İzometrik** | Axonometric Projection | `30° / 45° Paralel` | Ölçülebilir oranları koruyan paralel çizgili 3B teknik temsil |
| **Tektonik** | Tectonics | *Construction Poetics* | Taşıyıcı sistem ve malzeme birleşim detaylarının estetik ifadesi |
| **Yapı Bilgi Modellemesi** | Building Information Modeling | `BIM / IFC4` | Yapının geometrisini malzeme, maliyet ve yaşam döngüsü verisiyle birleştiren model |
| **Isı Geçirgenlik Katsayısı** | Thermal Transmittance | $U$-Değeri ($\text{W/m}^2\text{K}$) | Yapı kabuğu elemanından birim sıcaklık farkında geçen ısı akısı |
| **Gün Işığı Faktörü** | Daylight Factor | `DF (%)` | İç mekân aydınlığının aynı andaki dış açık gökyüzü aydınlığına oranı |
| **Taban Alanı / Emsal** | Floor Area Ratio & Coverage | `TAKS / KAKS (Emsal)` | İmar parselinde yapı oturum ve toplam inşaat alanı sınırları |
| **Parametrik Morfogenez** | Parametric Morphogenesis | `Grasshopper / Rhino` | Biçimin doğrudan geometrik parametreler ve kısıtlarla algoritmik türetilmesi |
| **Topolojik Optimizasyon** | Topological Optimization | `SIMP` | Belirli yük ve sınır koşullarında en hafif ve en rijit malzeme dağılımını bulma |
| **Gömülü Karbon** | Embodied Carbon | $\text{kgCO}_2\text{e/m}^2$ | Malzemenin çıkarımı, nakliyesi ve inşası sırasında salınan toplam karbon |
| **Net-Sıfır Enerji Binası** | Net-Zero Energy Building | `nZEB` | Yıllık toplam enerji tüketimini yerinde yenilenebilir üretimle dengeleyen yapı |

---

## 3. Teknik Çizim Ölçekleri ve Çizgi Hiyerarşisi

- **Ölçek Kullanım Standardı:** Vaziyet planı `1/500 – 1/200`, Avan proje `1/100`, Uygulama projesi `1/50`, Sistem kesiti `1/20`, İmalat/birleşim detayları `1/5 – 1/1`.
- **Çizgi Kalınlığı (Kalem) Hiyerarşisi:** Kesilen taşıyıcı eleman (`0.50–0.70 mm`), kesilen bölme duvar (`0.35 mm`), görünüş çizgileri (`0.18–0.25 mm`), aks/ölçü/tarama (`0.13 mm`).

---

## 4. Mimari Eser ve Proje Okuma Stratejisi

1. **Bağlam ve Güneş/Rüzgâr Analizi:** Planı okumadan önce kuzey okunu, topoğrafya eğrilerini ve çevresel kentsel dokuyu okuyun.
2. **Sirkülasyon vs. Servis Mekânları (Louis Kahn):** Ana mekânlar ile çekirdek/merdiven/tesisat omurgası arasındaki hiyerarşiyi renklerle şemalaştırın.
3. **Kesit Üzerinden Tektonik Okuma:** Bir binanın gerçek mekân kalitesi ve yapısal dürüstlüğü plandan çok **kesitte** okunur.

---

## 5. Kademe 01'e Geçiş Önkoşul Kontrol Listesi

- [ ] Bir basit kütle için ölçekli (`1/50`) plan, iki dik kesit ve dört görünüşü T-cetveli/gönye ile çizebiliyorum.
- [ ] `TAKS`, `KAKS (Emsal)`, çekme mesafesi ve kot kavramlarını bir imar durumu üzerinde hesaplayabiliyorum.
- [ ] Yığma, betonarme çerçeve, çelik ve ahşap taşıyıcı sistemlerin temel yük aktarım farklarını biliyorum.
- [ ] Metrik birimlerde alan, hacim ve eğim (%) hesaplamalarını hatasız yapabiliyorum.
- [ ] İngilizce mimarlık ve yapı tekniği literatürünü (*facade, cantilever, truss, thermal bridge*) okuyabiliyorum.

---

## 6. Önerilen Hazırlık Kaynakları

- **Francis D. K. Ching**, *Architecture: Form, Space, and Order* & *Architectural Graphics*.
- **Ernst Neufert**, *Architects' Data (Yapı Tasarımı)* — Antropometri ve mekân standartları.
- **Vitruvius**, *Mimarlık Üzerine On Kitap (De Architectura)*.
