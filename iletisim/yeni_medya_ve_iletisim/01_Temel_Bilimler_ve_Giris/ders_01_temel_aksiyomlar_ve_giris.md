[← Kademe](./README.md) · [📚 Bölüm](../README.md) · [🌌 UAOS Ana Sayfa](../../../readme.md)

# 🌐 İletişim Kuramları, Ağ Bilimi ve Enformasyon Kuramı Aksiyomları

### *Yeni Medya ve İletişim · Kademe 01 Ders ve Uygulama Modülü*

> *“İletişimdeki en büyük yanılgı, iletilen şeyin alıcı tarafından aynı anlamla alındığını varsaymaktır.”* — **George Bernard Shaw & Stuart Hall (uyarlama)**

---

## 🎯 Modülün Amacı

Kademe 01; iletişim biliminin kurucu paradigmalarını (enformasyon kuramı, kodlama–kodaçımı, kamuoyu/gündem kuramları) dijital sosyal ağ topolojisinin matematiksel yasalarıyla birleştirir.

---

## ⚖️ Yeni Medya ve İletişim Aksiyomları

### 1. Enformasyon Kuramı ve Kanal Gürültüsü (Shannon)
Bir mesajın içerdiği sürpriz/enformasyon miktarı ve $p_i$ olasılıklı sembol alfabesinin Shannon entropisi:

$$H(X) = -\sum_{i=1}^{n} p_i \log_2 p_i \quad (\text{bit/sembol})$$

Dikkat ekonomisinde yüksek gürültülü platformlar yalnızca düşük entropili (aşırı basitleştirilmiş, duygusal) mesajları öne çıkardığında kamusal müzakere kalitesi düşer.

### 2. Ağ Etkisi ve Küçük Dünya Topolojisi (Metcalfe & Granovetter)
Bir iletişim ağında $n$ kullanıcının oluşturabileceği potansiyel bağlantı değeri Metcalfe yasasıyla $\propto n(n-1)/2$ büyür. Granovetter'in *Zayıf Bağların Gücü* teoremine göre yeni bilgi ve iş fırsatları en sık yakın çevreden (*güçlü bağlar*) değil, farklı kümeleri birbirine bağlayan *köprü (zayıf) bağlardan* akar.

### 3. Kodlama, Kodaçımı ve Algoritmik Aracılık (Stuart Hall + Platform Çağı)

```mermaid
flowchart LR
    P["Üretici / Kaynak\n(Kodlama - Encoding)"] --> ALG["Algoritmik Sıralayıcı\n(Sinyal: Tıklama, Süre, Paylaşım)"]
    ALG --> FEED["Kişiselleştirilmiş Akış\n(Filtre & Bağlam)"]
    FEED --> D["İzleyici (Kodaçımı)\nBaskın / Müzakereci / Muhalif Okuma"]
```

---

## 🔬 Çözümlü Uygulama: Sosyal Ağda Viral Yayılım Eşiği ($R_0$)

**Senaryo:** Bir sosyal medya platformunda bir kullanıcının ortalama takipçi/temas sayısı $k = 120$'dir. Bir paylaşımı gören bir kullanıcının onu yeniden paylaşma olasılığı $p = 0.015$'tir.
1. **Temel Çoğalma Sayısı:**
   $$R_0 = k \cdot p = 120 \times 0.015 = 1.8$$
2. **Sürdürülebilir Yayılım Yorumu:** $R_0 > 1$ olduğundan anlatı katlanarak yayılma (viral kaskad) rejimindedir; 4 adımda beklenen yeni paylaşım sayısı $1.8^4 \approx 10.5$ katına çıkar.
3. **Platform Müdahalesi (Friction Design):** Platform "paylaşmadan önce haberi oku" uyarısı veya yönlendirme sınırlaması ekleyerek $p$'yi $\%50$ düşürürse ($p' = 0.0075$), $R_0' = 120 \times 0.0075 = 0.9 < 1$ olur ve dezenformasyon kaskadı sönümlenir.

---

## 📚 Temel Kaynaklar

- **Claude E. Shannon & Warren Weaver**, *The Mathematical Theory of Communication*.
- **Stuart Hall**, *Encoding and Decoding in the Television Discourse*.
- **Albert-László Barabási**, *Linked / Network Science* — Ölçeksiz ağlar ve merkezilik yasaları.
