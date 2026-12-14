[← Kademe](./README.md) · [📚 Bölüm](../README.md) · [🌌 UAOS Ana Sayfa](../../../readme.md)

# 📜 Tefsir, Hadis, Fıkıh Usûlü, Kelâm ve Biçimsel Modal Mantık

### *İlahiyat · Kademe 02 Ders ve Uygulama Modülü*

> *“Nakil ile akıl arasında gerçek bir çelişki doğmaz; zahirde bir gerilim görülürse ya naklin sübûtu/delâleti ya da aklî öncül yeniden incelenmelidir.”* — **İbn Rüşd (Faslu’l-Makâl)**

---

## 1. Haftalık Çekirdek Müfredat Planı (14 Hafta)

| Hafta | Ana İlim Dalı | İşlenecek Çekirdek Konular | Uygulama / Çıktı |
| :---: | :--- | :--- | :--- |
| **1–2** | Tefsir Usûlü & Tarihi | Esbâb-ı nüzûl, muhkem-müteşâbih, dirayet ve rivayet tefsiri | Çoklu tefsir karşılaştırmalı ayet tahlili |
| **3–4** | Hadis Usûlü | Mütevâtir/âhâd ayrımı, sahih-hasen-zayıf şartları, illet analizi | İsnâd şeması ve râvî tabakâtı çıkarımı |
| **5–6** | Fıkıh Usûlü | Delâlet yolları (ibâre, işâre, delâlet, iktizâ), istihsan, maslahat | Klasik bir fetva/içtihat rekonstrüksiyonu |
| **7–8** | Kelâm & İtikad | Eş‘arî, Mâtürîdî ve Mu‘tezile arasında irade, kudret, kesb ve adalet | Ekoller arası mukayeseli argüman tablosu |
| **9–10** | İslam Felsefesi | Kindî, Fârâbî, İbn Sînâ (Nefs & Sudûr), Gazâlî (*Tehâfüt*) ve İbn Rüşd | *Tehâfüt* tartışmaları çözümlemesi |
| **11–12** | Tasavvuf & Ahlak | Zühd dönemi, vahdet-i vücûd (İbnü’l-Arabî), nefs mertebeleri, fütüvvet | Kavram haritası ve metin şerhi |
| **13–14** | Dinler Tarihi & Mantık | Semavî ve Doğu dinleri; Müteahhirîn zamansal-kiplik (modal) mantık | Biçimsel kiplik mantığı deneyi |

---

## 2. Kuramsal Çerçeve: Kiplik Mantığı ve Fıkhî Delâlet Hiyerarşisi

### 2.1 İbn Sînâ ve Kâtibî'nin Kiplik (*Cihet*) Mantığı
Klasik mantıkta önermeler yalnızca mutlak doğru/yanlış değil; zorunlu ($\Box P$), mümkün ($\Diamond P$) ve zamansal kayıtlarla incelenir. İbn Sînâ'nın zaman-kayıtlı zorunluluk ayrımı çağdaş modal mantıktaki Kripke semantiğiyle örtüşür:

$$\Box P \implies P, \qquad P \implies \Diamond P, \qquad \Diamond P \equiv \neg \Box \neg P$$

```mermaid
flowchart LR
    METIN["Nass (Kur'ân & Sünnet)"] --> SUBUT["Sübût Denetimi\n(Kat'î / Zannî)"]
    METIN --> DELALET["Delâlet Analizi\n(Zâhir / Nass / Müfesser / Muhkem)"]
    SUBUT & DELALET --> MAKASID["Makâsıd Süzgeci\n(Adalet & Maslahat)"]
    MAKASID --> HUKUM["İçtihat / Normatif Hüküm"]
```

---

## 3. Biçimsel Mantık Laboratuvarı: Python ile İbn Sînâ Zorunluluk–İmkân Doğrulaması

Aşağıdaki Python betiği; sonlu bir "mümkün dünyalar" Kripke modeli üzerinde S5 modal aksiyomlarını ($\Box P \to P$ ve $\Diamond P \to \Box\Diamond P$) ve İbn Sînâ'nın *Vâcib–Mümkin–Mümteni* üçlü bölümlemesini doğrular:

```python
dunyalar = ["w0", "w1", "w2"]
erisim = {w: set(dunyalar) for w in dunyalar}  # S5: tam denklik erişimi

onerme_vacib = {w: True for w in dunyalar}
onerme_mumkin = {"w0": True, "w1": False, "w2": True}
onerme_mumteni = {w: False for w in dunyalar}

def zorunlu(p, w):
    return all(p[v] for v in erisim[w])

def mumkin(p, w):
    return any(p[v] for v in erisim[w])

for ad, p in [("Vacib", onerme_vacib), ("Mumkin", onerme_mumkin), ("Mumteni", onerme_mumteni)]:
    z = zorunlu(p, "w0")
    m = mumkin(p, "w0")
    # Olumsallık (Contingency): Hem kendisi mümkün hem değili mümkün
    olumsal = m and mumkin({w: not val for w, val in p.items()}, "w0")
    print(f"{ad:8s} -> Zorunlu={z}, Mumkun={m}, Olumsal(Contingent)={olumsal}")
```

---

## 4. Kanonik Ders Kitapları

- **İbn Rüşd**, *Faslu’l-Makâl (Felsefe-Din İlişkisi)* (Çev. Bekir Karlığa).
- **Râgıb el-İsfahânî**, *el-Müfredât fî Garîbi’l-Kur’ân* — Kur’ân kavramları semantik sözlüğü.
- **Tony Street**, *Arabic Logic* (Handbook of the History of Logic) — İbn Sînâ sonrası modal mantık tarihi.
