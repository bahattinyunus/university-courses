[← Kademe](./README.md) · [📚 Bölüm](../README.md) · [🌌 UAOS Ana Sayfa](../../../readme.md)

# 🌍 Afet Risk Aksiyomları, Sismik Dalga Fiziği ve Olay Komuta Mimarisi

### *Afet Yönetimi ve Acil Durum Teknolojileri · Kademe 01 Ders ve Uygulama Modülü*

> *“Doğal tehlikeler doğanın yasasıdır; ancak bir tehlikenin felakete dönüşmesi insanın mühendislik ve planlama tercihlerinin sonucudur.”* — **UNDRR Risk İlkesi**

---

## 🎯 Modülün Amacı

Kademe 01, afet riskinin matematiksel modellenmesini, sismik ve hidrometeorolojik tehlike fiziğini ve kriz anında kaosu önleyen Olay Komuta Sistemi (ICS) yapısal ilkelerini kurar.

---

## ⚖️ Afet Biliminin Temel Aksiyomları

### 1. Bütünleşik Risk Fonksiyonu ve Geri Dönüş Periyodu
Bir bölgede $T$ yıllık inceleme penceresinde, yıllık aşılma olasılığı $p = 1/T_R$ ($T_R$: dönüş periyodu) olan bir olayın en az bir kez gerçekleşme olasılığı (Poisson varsayımıyla):

$$P(N \ge 1) = 1 - e^{-T / T_R} \approx 1 - (1 - p)^T$$

Risk yönetimi ise tehlikenin ($H$) yanında maruziyet ($E$), kırılganlık ($V$) ve başa çıkma kapasitesi ($C$) arasındaki orantı ile tanımlanır:

$$\text{Risk} = \frac{H \times E \times V}{C}$$

### 2. Sismik Dalga Hızları ve Erken Uyarı Penceresi
Yer kabuğunda birincil boyuna $P$-dalgaları ($v_p \approx 6.0\text{ km/s}$) ikincil enine $S$-dalgalarından ($v_s \approx 3.5\text{ km/s}$) hızlı yayılır. Hiposantr mesafesi $d$ için kuramsal uyarı süresi $\Delta t_{\text{uyarı}}$:

$$\Delta t_{\text{uyarı}} = d \left(\frac{1}{v_s} - \frac{1}{v_p}\right) - t_{\text{işlem}}$$

### 3. Olay Komuta Sistemi (ICS) Modüler Yapısı

```mermaid
flowchart TB
    IC["Olay Komutanı\n(Incident Commander)"] --> CMD["Komuta Kurmayları\n(Güvenlik, Halkla İlişkiler, İrtibat)"]
    IC --> OPS["Operasyon Bölümü\n(Arama-Kurtarma, Sağlık, Tahliye)"]
    IC --> PLN["Planlama Bölümü\n(CBS Durum Haritası, Kaynak Takibi)"]
    IC --> LOG["Lojistik Bölümü\n(Haberleşme, İaşe, Ulaşım)"]
    IC --> FIN["Finans & İdare\n(Maliyet, Hasar & Sözleşme)"]
```

---

## 🔬 Çözümlü Uygulama: Deprem Erken Uyarı Kör Bölge ve Uyarı Süresi Hesabı

**Senaryo:** Odak uzaklığı $d = 84\text{ km}$ olan bir fay kırılmasında $v_p = 6.0\text{ km/s}$ ve $v_s = 3.5\text{ km/s}$ hızları ölçülmektedir. Sensörün ilk 3 saniyelik $P$-dalgası verisini işleyip telekom ağı üzerinden CAP uyarısı yayınlama gecikmesi $t_{\text{işlem}} = 4.0\text{ s}$ ise:
1. **Dalga Varış Farkı:**
   $$t_s - t_p = 84 \times \left(\frac{1}{3.5} - \frac{1}{6.0}\right) = 84 \times (0.2857 - 0.1667) = 84 \times 0.1190 \approx 10.0\text{ s}$$
2. **Net Uyarı Penceresi:** $\Delta t_{\text{uyarı}} = 10.0 - 4.0 = 6.0\text{ saniye}$.
3. **Kör Bölge Yarıçapı ($R_{\text{kör}}$):** $\Delta t_{\text{uyarı}} \le 0$ olan bölge:
   $$R_{\text{kör}} = \frac{4.0}{\frac{1}{3.5} - \frac{1}{6.0}} \approx 33.6\text{ km}$$

**Mühendislik Çıkarımı:** 6 saniye insan tahliyesi için kısıtlı olsa da; doğalgaz ana vanalarının kapatılması, yüksek hızlı trenlerin frenlenmesi, asansörlerin en yakın katta durdurulması ve ameliyathane/veri merkezi jeneratörlerinin devreye alınması için hayati yeterliliktedir.

---

## 📚 Temel Kaynaklar

- **Damon P. Coppola**, *Introduction to International Disaster Management* (Butterworth-Heinemann).
- **Richard M. Allen & Diego Melgar**, *Earthquake Early Warning: Advances, Scientific Challenges, and Societal Needs* (Annual Review of Earth and Planetary Sciences).
- **FEMA**, *NIMS / ICS-100 & ICS-200 Official Training Guides*.
