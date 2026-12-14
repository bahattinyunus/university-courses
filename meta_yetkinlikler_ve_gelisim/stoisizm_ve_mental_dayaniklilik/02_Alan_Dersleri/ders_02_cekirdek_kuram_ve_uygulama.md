[← Kademe](./README.md) · [📚 Bölüm](../README.md) · [🌌 UAOS Ana Sayfa](../../../readme.md)

# ⚔️ Stres Altında Karar Alma, İrade Mimarisi ve Uygulamalı Stoacı Protokoller

### *Stoisizm ve Mental Dayanıklılık · Kademe 02 Ders ve Uygulama Modülü*

> *“Zorluklar, insanın gerçek karakterini ve zihinsel eğitimini sergilediği sahnelerdir; bir fırtına çıktığında dümencinin ustalığı belli olur.”* — **Seneca (De Providentia)**

---

## 1. Haftalık Çekirdek Müfredat Planı (14 Hafta)

| Hafta | Alan | İşlenecek Çekirdek Konular | Pratik Protokol / Çıktı |
| :---: | :--- | :--- | :--- |
| **1–2** | Dikkat & Biliş Hijyeni | Dijital dopamin detoksu, Monotasking, *Prosoche* (anlık öz-farkındalık) | 14 günlük dikkat günlüğü |
| **3–4** | Gönüllü Rahatsızlık | Soğuk maruziyeti, oruç, konfor alanı dışına çıkma (Seneca tekniği) | Haftalık konfor kırılma tatbikatı |
| **5–6** | Korku & Kaygı Yönetimi | *Premeditatio Malorum*, felaket senaryosu maliyeti hesaplama | Korku tanımlama matrisi (Tim Ferriss/Seneca) |
| **7–8** | Öfke & Çatışma Çözümü | Seneca'nın *De Ira* analizi, geciktirme kuralı, empatik perspektif | Çatışma sonrası analiz protokolü |
| **9–10** | Belirsizlik Altında Karar | Sınırlı rasyonellik, CVaR kuyruk riski, *Sub Exceptione* planlama | Çoklu senaryolu karar matrisi |
| **11–12** | Biyo-Geribildirim & Uyku | HRV takibi, kutu nefesi (4-4-4-4), fizyolojik iç çekiş, sirkadiyen ritim | 30 günlük HRV ve odak raporu |
| **13–14** | Kozmopolis & Liderlik | Stoacı adalet, ego kontrolü, *Amor Fati* ve uzun vadeli miras | Kişisel Yaşam Anayasası (*Enchiridion*) |

---

## 2. Kuramsal Yapı: Sınırlı Rasyonellik, Kuyruk Riski (CVaR) ve Yukarıdan Bakış

### 2.1 Risk Altında Karar Alma ve Kayıp Sınırlaması
Stoacı stratejist yalnızca beklenen getiriyi ($\mathbb{E}[X]$) değil, felaket kuyruğundaki ortalama kaybı (**CVaR**) sınırlar; yani *“en kötü senaryoda hayatta ve onurlu kalabilir miyim?”* sorusunu önceler:

$$\text{CVaR}_{\alpha}(L) = \mathbb{E}\left[L \;\middle|\; L \ge \text{VaR}_{\alpha}(L)\right]$$

```mermaid
flowchart LR
    OPT["Karar Seçeneği"] --> WORST["Premeditatio Malorum\n(En Kötü Senaryo Simülasyonu)"]
    WORST --> MIT["Önleyici Önlem &\nYedek Plan (Plan B)"]
    MIT --> EXEC["Sub Exceptione İcra\n(Sonuca Bağımlı Olmayan Maksimum Çaba)"]
    EXEC --> RETRO["Akşam Muhasebesi\n(Ders Çıkarımı & Yeniden Kalibrasyon)"]
```

---

## 3. Karar Analitiği Laboratuvarı: Python ile Korku Tanımlama ve CVaR Risk Değerlendirmesi

Aşağıdaki Python betiği; iki farklı kariyer/proje kararını yalnızca ortalama getiriye göre değil, **kötü senaryo kuyruk riski (CVaR)** ve geri dönüş maliyetine göre Stoacı "antikırılganlık" ölçütüyle kıyaslar:

```python
import numpy as np

np.random.seed(42)
# Senaryo dağılımları (10.000 simülasyon): Net fayda puanı
# Strateji A: Yüksek tavan ama ağır yıkım riski (Kırılgan)
# Strateji B: Sağlam taban + sınırlı kayıp + yüksek opsiyonellik (Stoacı/Antikırılgan)
strat_a = np.random.normal(loc=45, scale=65, size=10000)
strat_b = np.random.exponential(scale=30, size=10000) - 10  # Kayıp tabanı -10 ile sınırlı

def analiz(ad, getiriler, alpha=0.05):
    ort = np.mean(getiriler)
    var_5 = np.percentile(getiriler, alpha * 100)
    cvar_5 = np.mean(getiriler[getiriler <= var_5])
    print(f"{ad:22s} | Ortalama={ort:6.2f} | En Kötü %5 Sınırı(VaR)={var_5:6.2f} | Kuyruk Ort(CVaR)={cvar_5:6.2f}")

analiz("Strateji A (Kırılgan)", strat_a)
analiz("Strateji B (Stoacı)",   strat_b)
```

---

## 4. Kanonik Ders Kitapları

- **William B. Irvine**, *A Guide to the Good Life: The Ancient Art of Stoic Joy* (Oxford).
- **Massimo Pigliucci**, *How to Be a Stoic* (Basic Books).
- **Nassim Nicholas Taleb**, *Antifragile (Antikırılgan)* — Stoacılık ve belirsizlikten beslenme.
