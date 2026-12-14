[← Kademe](./README.md) · [📚 Bölüm](../README.md) · [🌌 UAOS Ana Sayfa](../../../readme.md)

# 🗄️ Veri Yapıları, Veritabanı, Web API ve Nesne Yönelimli Programlama

### *Bilgisayar Programcılığı · Kademe 02 Ders ve Uygulama Modülü*

> *“Kötü programcılar kodu dert eder; iyi programcılar veri yapılarını ve onların ilişkilerini dert eder.”* — **Linus Torvalds**

---

## 1. Haftalık Çekirdek Müfredat Planı (14 Hafta)

| Hafta | Alan | İşlenecek Çekirdek Konular | Laboratuvar Çıktısı |
| :---: | :--- | :--- | :--- |
| **1–2** | Veri Yapıları I | Dizi, bağlı liste, yığın, kuyruk, karma tablo (hash map) | Kendi hash map uygulaması |
| **3–4** | Veri Yapıları II | Ağaçlar (BST, heap), graf temsili, BFS/DFS | Labirent çözücü (BFS) |
| **5–6** | Nesne Yönelimli Programlama | Kapsülleme, kalıtım, çok biçimlilik, SOLID ilkeleri | Kütüphane yönetim sistemi |
| **7–8** | İlişkisel Veritabanı | Normalizasyon (1NF–3NF), SQL JOIN, indeks, işlem (ACID) | PostgreSQL şema tasarımı |
| **9–10** | Web & REST API | HTTP metotları, durum kodları, JSON, kimlik doğrulama (JWT) | FastAPI ile CRUD servisi |
| **11–12** | Test & Kalite | Birim/entegrasyon testi, kod kapsamı, lint, tip denetimi | `pytest` ile %80+ kapsam |
| **13–14** | Dağıtım & DevOps | Docker, docker-compose, GitHub Actions CI | Konteynerize edilmiş API |

---

## 2. Kuramsal Yapı: Karma Tablolar ve Veritabanı İndeksleri

### 2.1 Karma Tablo Ortalama Erişim Maliyeti
Yük faktörü $\alpha = n / m$ ($n$: öğe sayısı, $m$: kova sayısı) olan zincirlemeli bir karma tabloda başarısız aramanın beklenen maliyeti $\Theta(1 + \alpha)$'dır. $\alpha$ belirli bir eşiği (genellikle $0.75$) aştığında tablo yeniden boyutlandırılır.

### 2.2 B-Ağacı İndeksi
Veritabanı indeksleri, disk bloklarına uyumlu B+ ağaçlarıyla $O(\log_B n)$ adımda kayıt bulur; $B$ dallanma faktörü yüzlerce olduğu için milyonlarca satırda bile 3–4 disk okuması yeterlidir.

```mermaid
flowchart LR
    CLI["İstemci\n(Web / Mobil)"] -->|"HTTP + JSON"| API["REST API\n(FastAPI / Express)"]
    API --> AUTH["Kimlik Doğrulama\n(JWT)"]
    API --> ORM["ORM / SQL Katmanı"]
    ORM --> DB["PostgreSQL\n(İndeksli Tablolar)"]
    API --> CACHE["Redis Önbellek"]
```

---

## 3. Laboratuvar: Python ile SQLite Tabanlı Mini Not Yönetim Servisi

Aşağıdaki betik standart kütüphane ile ilişkisel şema kurar, parametreli sorgu kullanarak SQL enjeksiyonunu önler ve bir JOIN sorgusu çalıştırır:

```python
import sqlite3

con = sqlite3.connect(":memory:")
cur = con.cursor()
cur.executescript('''
CREATE TABLE ogrenci (id INTEGER PRIMARY KEY, ad TEXT NOT NULL);
CREATE TABLE notlar (id INTEGER PRIMARY KEY, ogrenci_id INTEGER REFERENCES ogrenci(id),
                     ders TEXT, puan INTEGER CHECK (puan BETWEEN 0 AND 100));
CREATE INDEX idx_notlar_ogrenci ON notlar(ogrenci_id);
''')
cur.executemany("INSERT INTO ogrenci(ad) VALUES (?)", [("Ayşe",), ("Mehmet",)])
cur.executemany("INSERT INTO notlar(ogrenci_id, ders, puan) VALUES (?, ?, ?)",
                [(1, "Veri Yapıları", 92), (1, "Veritabanı", 85), (2, "Veri Yapıları", 74)])

for ad, ort in cur.execute('''
    SELECT o.ad, ROUND(AVG(n.puan), 1) FROM ogrenci o
    JOIN notlar n ON n.ogrenci_id = o.id GROUP BY o.id ORDER BY 2 DESC'''):
    print(f"{ad}: ortalama {ort}")
```

---

## 4. Kanonik Ders Kitapları

- **Robert C. Martin**, *Clean Code* (Prentice Hall).
- **Abraham Silberschatz vd.**, *Database System Concepts* (McGraw-Hill).
- **Aditya Bhargava**, *Grokking Algorithms* (Manning).
