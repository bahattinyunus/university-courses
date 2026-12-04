[← Kademe](./README.md) · [📚 Bölüm](../README.md) · [🌌 UAOS Ana Sayfa](../../../readme.md)

# 🏛️ Hukukun Temel Aksiyomları: Normlar Hiyerarşisi, Hukuk Kuramı ve Mantık

### *Hukuk · Kademe 01 Ders ve Uygulama Modülü*

> *“Hukuk düzeni, birbirinin yanında duran eşdeğer normların toplamı değil; basamaklar halinde üst üste kurulmuş bir normlar piramididir.”* — **Hans Kelsen**

---

## 🎯 Modülün Amacı

Kademe 01, hukuku yalnızca yürürlükteki maddelerin ezberi olarak değil; tutarlı bir **normatif sistem**, felsefi bir meşruiyet zemini ve biçimsel bir **akıl yürütme disiplini** olarak temellendirir. Hans Kelsen'in Saf Hukuk Kuramı, H. L. A. Hart'ın birincil-ikincil kurallar ayrımı, normlar hiyerarşisi ve tümdengelimli hukuki tasım (*syllogism*) bu modülün çekirdeğini oluşturur.

---

## ⚖️ Hukuk Biliminin Temel Aksiyomları

### 1. Normlar Hiyerarşisi (*Stufenbau der Rechtsordnung*)
Hans Kelsen ve Adolf Merkl'in geliştirdiği normlar hiyerarşisine göre her alt norm geçerliliğini bir üst normdan alır ve ona aykırı olamaz. Türk hukuk düzeninde (Anayasa m. 11 ve m. 90/5) bu piramit şu şekilde kurulur:

```mermaid
flowchart TB
    A["Anayasa (1982)\nÜstün ve Bağlayıcı Temel Norm"] --> B["Usulüne Göre Yürürlüğe Konulmuş\nTemel Haklara İlişkin Milletlerarası Antlaşmalar (AY m. 90/5)"]
    B --> C["Kanunlar ve Cumhurbaşkanlığı Kararnameleri\n(Kanun Hükmünde Düzenlemeler)"]
    C --> D["Yönetmelikler\n(Cumhurbaşkanı, Bakanlıklar ve Kamu Tüzel Kişileri)"]
    D --> E["Adsız Düzenleyici İşlemler\n(Tebliğ, Genelge, Yönerge)"]
    E --> F["Bireysel İdari İşlemler ve Yargı Kararları"]
```

### 2. Hukuki Pozitivizm ve Kurallar Sistemi (Kelsen vs. Hart)
- **Hans Kelsen:** Hukuku ahlak, siyaset ve sosyolojiden arındırır. Tüm pozitif hukuk sisteminin geçerliliğini varsayımsal bir **Temel Norm (*Grundnorm*)** üzerinde temellendirir.
- **H. L. A. Hart:** *The Concept of Law* (1961) eserinde hukuku **birincil kurallar** (yükümlülük yükleyen davranış kuralları) ile **ikincil kuralların** (tanıma kuralı — *rule of recognition*, değiştirme kuralı, yargılama kuralı) birleşimi olarak tanımlar.
- **Doğal Hukuk ve Radbruch Formülü:** Pozitif kanun, adalete tahammül edilemeyecek ölçüde aykırılaştığında (örneğin ağır insan hakları ihlallerinde) hukuk niteliğini yitirir (*lex iniusta non est lex*).

### 3. Biçimsel Hukuki Tasım (*Legal Syllogism*) ve Yorum Yöntemleri
Klasik kıta Avrupası yargılamasında hukuk kuralının somut olaya uygulanması tümdengelimli mantık yapısıyla ifade edilir:

$$\text{Büyük Önerme (Norm): } \forall x \; (T(x) \rightarrow R(x))$$
$$\text{Küçük Önerme (Somut Vakıa): } T(a)$$
$$\therefore \text{Hüküm (Hukuki Sonuç): } R(a)$$

Burada $T(x)$ kanundaki soyut vakıa unsurlarını (*Tatbestand*), $R(x)$ hukuki sonucu (*Rechtsfolge*), $a$ ise somut olayı gösterir. Küçük önermenin büyük önermeye uyarlanması (*subsumption / altlama*) sürecinde dört klasik yorum yöntemi birlikte kullanılır: **Sözel (lafzi)**, **Sistematik**, **Tarihsel** ve **Amaçsal (teleolojik)** yorum.

---

## 🔬 Çözümlü Hukuki Muhakeme Uygulaması: Haksız Fiil Altlama Analizi

**Somut Olay:** A, trafik ışığında kırmızı ışıkta geçerek yaya geçidindeki B'ye çarpar; B'nin bacağı kırılır ve 45.000 TL hastane masrafı ile 2 ay iş gücü kaybı doğar.

1. **Büyük Önerme (TBK m. 49/1):** *"Kusurlu ve hukuka aykırı bir fiille başkasına zarar veren, bu zararı gidermekle yükümlüdür."* Unsurlar: (i) Fiil, (ii) Hukuka aykırılık, (iii) Zarar, (iv) Kusur, (v) Uygun illiyet bağı.
2. **Küçük Önerme (Altlama / Subsumption):**
   - *Fiil & Hukuka Aykırılık:* A'nın kırmızı ışıkta geçmesi Karayolları Trafik Kanunu'nu ihlal eden aktif bir davranıştır.
   - *Zarar:* B'nin tedavi giderleri ve kazanç kaybı (TBK m. 54) somut maddi zarardır; bedensel bütünlük ihlali manevi tazminat (TBK m. 56) doğurur.
   - *Kusur & İlliyet Bağı:* A'nın kırmızı ışıkta durmaması en azından ağır ihmaldir; kaza ile yaralanma arasında uygun nedensellik bağı kuruludur.
3. **Hüküm:** $T(a)$ tüm unsurlarıyla gerçekleştiğinden $R(a)$ doğar; A, B'nin maddi ve manevi zararını tazminle yükümlüdür.

---

## 📚 Temel Kaynaklar

- **Gözler, K.**, *Hukuka Giriş* — Hukuk kuralları, kaynaklar, yorum ve mantık.
- **Kelsen, H.**, *Pure Theory of Law (Saf Hukuk Kuramı)* — Normatif pozitivizmin kurucu metni.
- **Hart, H. L. A.**, *The Concept of Law (Hukuk Kavramı)* — Analitik hukuk felsefesi standardı.
- **Işıktaç, Y. & Metin, S.**, *Hukuk Metodolojisi* — Yorum, boşluk doldurma ve hukuki argümantasyon.
