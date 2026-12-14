[← Kademe](./README.md) · [📚 Bölüm](../README.md) · [🌌 UAOS Ana Sayfa](../../../readme.md)

# 🧠 Bilişsel Yük Aksiyomları, Çoklu Ortam Öğrenmesi ve Psikometri Temelleri

### *Bilgisayar ve Öğretim Teknolojileri Eğitimi · Kademe 01 Ders ve Uygulama Modülü*

> *“Etkili bir öğretim ortamı, öğrencinin zihnini gereksiz süslemelerle yormayan; tüm çalışma belleği kapasitesini şema inşasına yönlendiren ortamdır.”* — **John Sweller**

---

## 🎯 Modülün Amacı

Kademe 01; insan bilişsel mimarisinin sınırlarını (çalışma belleği vs. uzun süreli bellek), Mayer'in Çift Kanallı Çoklu Ortam Kuramını ve ölçme-değerlendirmenin matematiksel temeli olan Madde Tepki Kuramını (IRT) kurar.

---

## ⚖️ Öğrenme Biliminin Temel Aksiyomları

### 1. Toplam Bilişsel Yük Dengesi (Sweller)
Çalışma belleğinin toplam kapasitesi $C_{\max}$ sabitken, toplam bilişsel yük üç bileşenden oluşur:

$$L_{\text{toplam}} = L_{\text{içsel}} + L_{\text{dışsal}} + L_{\text{yararlı}} \le C_{\max}$$

- **İçsel Yük ($L_{\text{içsel}}$):** Konunun doğal öğe etkileşim karmaşıklığı (ön bilgi ve bölünmüş parçalarla yönetilir).
- **Dışsal Yük ($L_{\text{dışsal}}$):** Kötü arayüz, bölünmüş dikkat (*split-attention*) veya gereksiz animasyonlardan doğan israf — **en aza indirilmelidir**.
- **Yararlı Yük ($L_{\text{yararlı}}$):** Kalıcı zihinsel şema kurmaya ayrılan üretken çaba.

### 2. Madde Tepki Kuramı (2PL Lojistik Modeli)
Yeteneği $\theta$ olan bir öğrencinin, güçlüğü $b$ ve ayırt ediciliği $a$ olan bir maddeyi doğru yanıtlama olasılığı:

$$P(X = 1 \mid \theta, a, b) = \frac{1}{1 + e^{-a(\theta - b)}}$$

### 3. Gagné'nin Öğretim Akışı ve Bilişsel Döngü

```mermaid
flowchart LR
    ATT["1. Dikkat Çekme &\nHedef Bildirme"] --> PREV["2. Ön Bilgileri\nHarekete Geçirme"]
    PREV --> PRES["3. Çift Kanallı Sunum\n(Görsel + İşitsel Bütünlük)"]
    PRES --> PRAC["4. Etkin Uygulama &\nAnında Geri Bildirim"]
    PRAC --> TRANS["5. Ölçme (IRT/CAT) &\nTransfer Pekiştirme"]
```

---

## 🔬 Çözümlü Uygulama: 2PL Madde Tepki Kuramı ile Soru Kalibrasyonu

**Problem:** Bir çevrimiçi programlama testinde iki soru kalibre edilmiştir:
- **Soru 1:** Güçlük $b_1 = 0.0$, ayırt edicilik $a_1 = 1.5$.
- **Soru 2:** Güçlük $b_2 = 1.5$, ayırt edicilik $a_2 = 2.0$.
Yeteneği $\theta = 1.0$ (ortalamanın 1 standart sapma üstü) olan bir öğrencinin bu iki soruyu doğru çözme olasılıklarını hesaplayınız:

1. **Soru 1 İçin:**
   $$P_1 = \frac{1}{1 + e^{-1.5(1.0 - 0.0)}} = \frac{1}{1 + e^{-1.5}} \approx \frac{1}{1 + 0.2231} \approx 0.818 \quad (\%81.8)$$
2. **Soru 2 İçin:**
   $$P_2 = \frac{1}{1 + e^{-2.0(1.0 - 1.5)}} = \frac{1}{1 + e^{1.0}} \approx \frac{1}{1 + 2.7183} \approx 0.269 \quad (\%26.9)$$

**Pedagojik Yorum:** Uyarlamalı bir test motoru, öğrencinin gerçek yetenek düzeyini $\theta$ en hızlı şekilde kestirebilmek için başarı olasılığının $0.50$ civarında (maksimum Fisher bilgisi) olduğu soruları seçer.

---

## 📚 Temel Kaynaklar

- **Richard E. Mayer**, *The Cambridge Handbook of Multimedia Learning* (Cambridge).
- **Frank B. Baker & Seock-Ho Kim**, *The Basics of Item Response Theory Using R* (Springer).
- **John Hattie**, *Visible Learning* — Öğretim stratejilerinin etki büyüklükleri (*effect size*) meta-analizi.
