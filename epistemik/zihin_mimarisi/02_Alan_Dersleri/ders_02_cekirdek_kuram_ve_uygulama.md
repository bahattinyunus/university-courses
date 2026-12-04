[← Kademe](./README.md) · [📚 Bölüm](../README.md) · [🌌 UAOS Ana Sayfa](../../../readme.md)

# 🕸️ Çekirdek Kuram ve Uygulama: Zettelkasten Topolojisi, Feynman Sentezi ve FSRS Bellek Mühendisliği

### *Zihin Mimarisi · Kademe 02 Ders ve Uygulama Modülü*

> *“Not almak yalnızca hafızayı desteklemek değildir; düşünmenin kendisi kâğıt üzerinde, bağlantılar aracılığıyla gerçekleşir.”* — **Niklas Luhmann**

---

## 📅 Haftalık Çekirdek Müfredat Planı (12 Hafta)

| Hafta | Ana Tema | Biçimsel Kavramlar | Laboratuvar / Teslimat |
| :--- | :--- | :--- | :--- |
| **1–2** | Klasörlerden Çizgelere Geçiş | Ağaç vs. Yönlü Çizge $G=(V,E)$, hiyerarşi kırılganlığı | Mevcut notların çizge envanteri |
| **3–4** | Zettelkasten ve Atomik Notlar | Geçici, literatür ve kalıcı not ayrımı; bağlamlı linkler | 30 atomik notluk çekirdek kasa |
| **5–6** | Feynman Tekniği ve Kavramsal Sentez | Açıklama boşlukları, analoji sınırları, ilk ilkeler | 3 adet Feynman sentez monografı |
| **7–8** | Zihinsel Modeller Kafesi (Munger) | Tersine çevirme, ikinci derece etkiler, harita-arazi ayrımı | Çapraz disiplinli karar matrisi |
| **9–10** | Aralıklı Tekrar ve FSRS Algoritması | DSR modeli (Difficulty, Stability, Retrievability) | FSRS parametre optimizasyonu |
| **11–12** | Çizge Analizi ve MOC Mimarisi | Derece dağılımı, arasındalık merkezîliği (betweenness), köprü notlar | NetworkX kasa topoloji raporu |

---

## 📐 Biçimsel Modeller

### 1. Bilgi Çizgesi Topolojisi
Bir Zettelkasten kasası, düğümleri atomik notlar ($v \in V$) ve kenarları anlamlı kavramsal bağlantılar ($e \in E$) olan yönlü bir çizge $G = (V, E)$ olarak modellenir. Bir $v$ notunun disiplinlerarası sentez gücü **arasındalık merkezîliği (betweenness centrality)** ile ölçülür:

$$C_B(v) = \sum_{s \neq v \neq t} \frac{\sigma_{st}(v)}{\sigma_{st}}$$

Burada $\sigma_{st}$, $s$ ile $t$ arasındaki en kısa yolların sayısını; $\sigma_{st}(v)$ ise bunlardan $v$ düğümünden geçenlerin sayısını gösterir. Yüksek $C_B(v)$ değerine sahip notlar, farklı disiplinleri birbirine bağlayan **köprü kavramlardır** (örn. "entropi" veya "geri besleme döngüsü").

### 2. FSRS (Free Spaced Repetition Scheduler) DSR Modeli
FSRS, her bilgi kartı için üç durum değişkeni takip eder: **Zorluk ($D \in [1, 10]$)**, **Kararlılık ($S > 0$, gün cinsinden)** ve **Geri Çağırılabilirlik ($R \in [0, 1]$)**. Hedef hatırlama oranı $R_{\text{hedef}}$ (genellikle $0.90$) için optimal tekrar aralığı $I$:

$$I(S, R_{\text{hedef}}) = \frac{S}{\text{Faktör}} \left( R_{\text{hedef}}^{-1/w} - 1 \right)$$

Bu formül, gereksiz tekrarları eleyerek aynı bellek kalıcılığını SM-2'ye kıyasla $\%20\text{–}30$ daha az incelemeyle sağlar.

---

## 🏗️ Çekirdek Zihin Mimarisi İş Akışı

```mermaid
flowchart TD
    S["Birincil Kaynaklar (Kitap / Makale)"] --> L["Literatür Notları (Zotero)"]
    L -->|"Feynman Damıtması"| P["Atomik Kalıcı Notlar (V)"]
    P <-->|"Çift Yönlü Bağlantılar (E)"| P
    P --> M["İçerik Haritaları (MOC)"]
    P -->|"Atomik Soru-Cevap"| F["Anki / FSRS Destesi"]
    M --> O["Özgün Sentez ve Yayın Çıktısı"]
    F -->|"Aktif Geri Çağırma"| O
```

---

## 💻 Python Laboratuvarı: Zettelkasten Çizge Topolojisi ve Köprü Not Analizi

Aşağıdaki betik, bir bilgi çizgesindeki yetim (bağlantısız) notları, merkez düğümleri ve disiplinlerarası köprü kavramları `networkx` ile hesaplar:

```python
import networkx as nx

# Örnek Zettelkasten yönlü bilgi çizgesi
G = nx.DiGraph()
edges = [
    ("Bilissel_Yuk", "Calisma_Bellegi"),
    ("Bilissel_Yuk", "Atomik_Notlar"),
    ("Atomik_Notlar", "Zettelkasten"),
    ("Zettelkasten", "Arasindalik_Merkeziligi"),
    ("Calisma_Bellegi", "FSRS_Algoritmasi"),
    ("FSRS_Algoritmasi", "Aktif_Geri_Cagirma"),
    ("Bayesci_Guncelleme", "Zihinsel_Modeller"),
    ("Zihinsel_Modeller", "Arasindalik_Merkeziligi"),
    ("Arasindalik_Merkeziligi", "Sistem_Dinamikleri"),
    ("Yetim_Not_Ornegi", "Yetim_Not_Ornegi"),  # Öz-döngü / izole kontrolü
]
G.add_edges_from(edges)

# Köprü kavramlar (Betweenness Centrality) ve izole düğümler
betweenness = nx.betweenness_centrality(G)
top_bridges = sorted(betweenness.items(), key=lambda x: x[1], reverse=True)[:3]
low_degree = [n for n, d in G.degree() if d <= 1]

print("En Yüksek Köprü Kavramlar:", top_bridges)
print("Zayıf Bağlantılı Notlar:", low_degree)
print(f"Çizge Yoğunluğu: {nx.density(G):.3f}")
```

**Laboratuvar Görevi:** Kendi Markdown kasanızdaki `[[wikilink]]` ifadelerini düzenli ifadeyle (`re.findall(r"\[\[(.*?)\]\]", text)`) ayrıştırıp yukarıdaki modele aktarın; yetim not oranını $\%5$'in altına indirin.

---

## 📚 Kanonik Ders Kitapları

- **Sönke Ahrens** — *How to Take Smart Notes* (Zettelkasten ve yazı temelli düşünme).
- **Daniel Kahneman** — *Thinking, Fast and Slow* (Sezgi, önyargı ve analitik denetim).
- **Cal Newport** — *Deep Work* (Derin bilişsel çalışma protokolleri).
- **Donella H. Meadows** — *Thinking in Systems: A Primer* (Geri besleme döngüleri ve kaldıraç noktaları).
- **Charlie Munger** — *Poor Charlie's Almanack* (Çoklu disiplinli zihinsel modeller).
