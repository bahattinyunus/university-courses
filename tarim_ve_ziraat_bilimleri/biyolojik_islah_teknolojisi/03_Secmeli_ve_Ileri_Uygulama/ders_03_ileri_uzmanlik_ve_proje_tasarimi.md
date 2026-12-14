[← Kademe](./README.md) · [📚 Bölüm](../README.md) · [🌌 UAOS Ana Sayfa](../../../readme.md)

# ✂️ CRISPR Genom Düzenleme, Hızlandırılmış Islah ve İklime Dayanıklı Çeşit Projesi

### *Biyolojik Islah Teknolojisi · Kademe 03 Ders ve Uygulama Modülü*

> *“İklim değişikliği karşısında gıda güvenliği, ıslah döngüsünü on yıllardan birkaç yıla indirebilmemize bağlıdır.”* — **Lee Hickey (uyarlama)**

---

## 1. İleri Uzmanlaşma Odakları

| Uzmanlaşma Alanı | Problem Uzayı | Araç Seti | Beklenen Çıktı |
| :--- | :--- | :--- | :--- |
| **CRISPR-Cas Genom Düzenleme** | Hedef gen nakavtı, baz düzenleme ve hedef dışı etki kontrolü | `CRISPOR`, `CHOPCHOP`, `Benchling` | gRNA tasarım ve doğrulama raporu |
| **Hızlandırılmış Islah** | Kontrollü ortamda kuşak süresini kısaltma | LED iklim odası, 22/2 fotoperiyot | Yılda 4–6 kuşak protokolü |
| **Yüksek Verimli Fenotipleme** | İHA ve multispektral görüntüyle bitki özelliği ölçümü | `NDVI`, `OpenDroneMap`, `PlantCV` | Otomatik fenotip veri hattı |
| **Abiyotik Stres Islahı** | Kuraklık, tuzluluk ve sıcaklık toleransı | Fizyolojik markörler, GWAS | Stres toleranslı hat seçimi |

---

## 2. Açık Kaynak Araç Yığını

- **Genomik & Biyoinformatik:** `TASSEL`, `GAPIT`, `rrBLUP / sommer (R)`, `PLINK`, `BWA`, `GATK`
- **Genom Düzenleme:** `CRISPOR`, `CHOPCHOP`, `Cas-OFFinder`
- **Fenotipleme:** `PlantCV`, `ImageJ/Fiji`, `QGIS`

---

## 3. Bitirme Projesi: Kuraklığa Dayanıklı Hat Geliştirme İçin Entegre Islah Hattı

Öğrenci; bir ürün (ör. buğday, nohut, domates) için kuraklık toleransını hedefleyen, genomik seleksiyon ve hızlandırılmış ıslahı birleştiren bir program tasarlar:

```mermaid
flowchart LR
    GERM["Yerel Germplazm &\nGen Bankası Hatları"] --> PHENO["Kurak / Sulu Deneme\nFenotipleme (İHA + Saha)"]
    GERM --> GENO["SNP Genotipleme\n(GBS / Çip)"]
    PHENO & GENO --> GS["GWAS + Genomik Seleksiyon"]
    GS --> SB["Hızlandırılmış Islah\n(Kuşak İlerletme)"]
    SB --> MLT["Çok Lokasyonlu Verim &\nStabilite Denemesi"]
```

### Değerlendirme Rubriği
1. **Deneme Tasarımı:** En az 3 lokasyon/2 yıl ve uygun istatistiksel desen.
2. **Genomik Analiz:** Popülasyon yapısı düzeltmeli GWAS ve çapraz doğrulamalı genomik tahmin doğruluğu raporu.
3. **Biyogüvenlik Uyumu:** CRISPR içeriyorsa ulusal mevzuata (5977 sayılı Biyogüvenlik Kanunu) uygunluk değerlendirmesi.
