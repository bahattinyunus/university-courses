[← Kademe](./README.md) · [📚 Bölüm](../README.md) · [🌌 UAOS Ana Sayfa](../../../readme.md)

# 📊 Veri Gazeteciliği, Algoritmik Öneri Sistemleri ve Dijital Hikâye Anlatımı

### *Yeni Medya ve İletişim · Kademe 02 Ders ve Uygulama Modülü*

> *“İyi bir veri gazetecisi veriye işkence edip istediği manşeti çıkarmaz; veriyi sorgulayıp toplumun göremediği yapısal örüntüyü açığa çıkarır.”* — **Alberto Cairo**

---

## 1. Haftalık Çekirdek Müfredat Planı (14 Hafta)

| Hafta | Alan | İşlenecek Çekirdek Konular | Uygulama / Çıktı |
| :---: | :--- | :--- | :--- |
| **1–2** | Dijital Anlatı & Transmedya | Çok platformlu hikâye evreni, podcast/kısa video/interaktif yazı kurgusu | Transmedya dosya taslağı |
| **3–4** | Veri Gazeteciliği I | Kamusal açık veri kazıma, temizleme, anket/örnekleme tuzakları | Kamu ihale/bütçe veri temizliği |
| **5–6** | Veri Görselleştirme | Tufte veri-mürekkep oranı, yanıltıcı eksenlerden kaçınma, haritalama | Etkileşimli SVG/Datawrapper haberi |
| **7–8** | Sosyal Ağ Analizi (SNA) | Derece, arasındalık (*betweenness*), yankı odası modülerliği | Gephi/NetworkX etkileşim grafı |
| **9–10** | Öneri Algoritmaları & SEO | İşbirlikçi filtreleme, arama motoru mimarisi, dikkat metrikleri | İçerik keşif deneyi & SEO denetimi |
| **11–12** | OSINT & Doğrulama Laboratuvarı | Tersine görsel arama, uydu kronolojisi, bot/koordineli ağ tespiti | Çok kaynaklı olay doğrulama raporu |
| **13–14** | Medya Etiği & Hukuku | Kişisel veriler (KVKK/GDPR), telif, algoritmik şeffaflık | Haber odası AI kullanım politikası |

---

## 2. Kuramsal Yapı: Ağ Kutuplaşması ve Hawkes Nokta Süreçleri

### 2.1 Yankı Odası ve Kutuplaşma Ölçümü (Modülerlik $Q$)
Bir tartışma ağında kullanıcıların iki ideolojik kümeye ($A$ ve $B$) ne ölçüde kapandığını ölçen Newman modülerliği:

$$Q = \frac{1}{2m} \sum_{i,j} \left[ A_{ij} - \frac{k_i k_j}{2m} \right] \delta(c_i, c_j)$$

$Q \to 1$ küme içi iletişimin yüksek, kümeler arası diyaloğun ise neredeyse sıfır olduğu yankı odası yapısını gösterir.

```mermaid
flowchart LR
    EVT["Ham Olay / Kamusal Veri"] --> VER["OSINT & İstatistiksel\nDoğrulama"]
    VER --> STORY["Anlatı Mimarisi\n(Metin + Veri Görseli + Ses)"]
    STORY --> DIST["Çok Kanallı Dağıtım\n(Web, Bülten, Sosyal Ağ)"]
    DIST --> TELE["Okur Etkileşim\nTelemetrisi & Geri Bildirim"]
```

---

## 3. İletişim Analitiği Laboratuvarı: Python ile Kutuplaşma ve Kaskad Simülasyonu

Aşağıdaki Python betiği; iki grup arasındaki retweet/alıntı kenar matrisinden **Ağ Ayrışma Endeksini (E-I Index)** hesaplayarak tartışmanın sağlıklı bir kamusal müzakere mi yoksa kapalı yankı odası mı olduğunu ölçer:

```python
# Krackhardt & Stern E-I Index: (External - Internal) / (External + Internal)
# -1: Tam kapalı yankı odası; +1: Tam karşı-grup diyaloğu
kullanicilar = {"u1": "A", "u2": "A", "u3": "A", "u4": "B", "u5": "B", "u6": "B"}
etkilesimler = [
    ("u1", "u2"), ("u2", "u3"), ("u1", "u3"), ("u3", "u1"),  # A içi
    ("u4", "u5"), ("u5", "u6"), ("u4", "u6"),                # B içi
    ("u2", "u4"),                                            # Gruplar arası köprü
]

ic_bag = sum(1 for s, t in etkilesimler if kullanicilar[s] == kullanicilar[t])
dis_bag = sum(1 for s, t in etkilesimler if kullanicilar[s] != kullanicilar[t])
ei_index = (dis_bag - ic_bag) / (dis_bag + ic_bag)

print(f"Grup içi etkileşim: {ic_bag}, Gruplar arası köprü: {dis_bag}")
print(f"E-I İndeksi: {ei_index:.3f} (Negatif değer yankı odası eğilimini gösterir)")
```

---

## 4. Kanonik Ders Kitapları

- **Alberto Cairo**, *The Truthful Art: Data, Charts, and Maps for Communication* (New Riders).
- **Matthew Salganik**, *Bit by Bit: Social Research in the Digital Age* (Princeton University Press).
- **Shoshana Zuboff**, *The Age of Surveillance Capitalism* — Platform ekonomisinin yapısal eleştirisi.
