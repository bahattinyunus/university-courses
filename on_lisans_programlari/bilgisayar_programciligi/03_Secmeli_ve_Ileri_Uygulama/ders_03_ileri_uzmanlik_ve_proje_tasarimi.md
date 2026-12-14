[← Kademe](./README.md) · [📚 Bölüm](../README.md) · [🌌 UAOS Ana Sayfa](../../../readme.md)

# 🚀 Sistem Programlama, Bulut-Yerel Uygulamalar ve Bitirme Projesi Tasarımı

### *Bilgisayar Programcılığı · Kademe 03 Ders ve Uygulama Modülü*

> *“Önce çalışır hale getir, sonra doğru hale getir, sonra hızlı hale getir.”* — **Kent Beck**

---

## 1. İleri Uzmanlaşma Odakları

| Uzmanlaşma Alanı | Problem Uzayı | Teknoloji Yığını | Beklenen Çıktı |
| :--- | :--- | :--- | :--- |
| **Full-Stack Web Geliştirme** | Kimlik doğrulamalı, gerçek zamanlı web uygulaması | `React/Vue`, `FastAPI/Node`, `PostgreSQL` | Canlıya alınmış SaaS prototipi |
| **Mobil Uygulama** | Çevrimdışı çalışan, bildirim destekli mobil istemci | `Flutter / Kotlin / React Native` | Mağazaya hazır mobil uygulama |
| **Sistem & Performans Programlama** | Bellek-güvenli, eşzamanlı ve düşük gecikmeli servisler | `Rust`, `Go`, `tokio`, `io_uring` | Yük testinden geçmiş yüksek verimli servis |
| **Veri & Otomasyon** | Veri kazıma, ETL ve zamanlanmış iş akışları | `Python`, `pandas`, `Airflow`, `cron` | Otomatik raporlama hattı |

---

## 2. Açık Kaynak Araç Yığını

- **Geliştirme:** `VS Code / Neovim`, `Git`, `pre-commit`, `ruff`, `mypy`, `clippy`
- **Test & Gözlemlenebilirlik:** `pytest`, `k6 / Locust` (yük testi), `Prometheus`, `Grafana`
- **Dağıtım:** `Docker`, `GitHub Actions`, `Nginx`, `Kubernetes (k3s)`

---

## 3. Bitirme Projesi: Uçtan Uca Test Edilmiş ve CI/CD ile Dağıtılan Web Servisi

Öğrenci; gerçek bir ihtiyaca (ör. randevu sistemi, envanter takibi, kulüp yönetimi) yönelik, testli ve konteynerize bir uygulama geliştirir:

```mermaid
flowchart LR
    DEV["Özellik Dalı\n(feature/*)"] --> PR["Pull Request\n(Kod İncelemesi)"]
    PR --> CI["GitHub Actions\n(Lint + Test + Güvenlik Taraması)"]
    CI --> IMG["Docker İmajı\n(Çok Aşamalı Build)"]
    IMG --> DEP["Staging -> Production\n(Sağlık Kontrollü Dağıtım)"]
    DEP --> MON["İzleme & Loglama\n(Hata Oranı / Gecikme)"]
```

### Değerlendirme Rubriği
1. **Kod Kalitesi:** Lint hatası sıfır, test kapsamı $\ge \%80$, anlamlı commit geçmişi.
2. **Güvenlik:** Parametreli sorgular, şifrelerin `bcrypt/argon2` ile saklanması, sırların ortam değişkenlerinde tutulması.
3. **Performans:** 100 eşzamanlı kullanıcıda $p95$ yanıt süresi $< 300\text{ ms}$.
