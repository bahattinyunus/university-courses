[← Kademe](./README.md) · [📚 Bölüm](../README.md) · [🌌 UAOS Ana Sayfa](../../../readme.md)

# ⚙️ Yazılım Mühendisliği Çekirdek Kuram ve Mimari Uygulama
### *Yazılım Mühendisliği · Kademe 02 Ders ve Uygulama Modülü*

> *“Mimari, değiştirmesi zor olan kararlardır.”* — **Martin Fowler**

Bu modül, yazılım mühendisliğinin çekirdek alan derslerini — **Biçimsel Diller ve Otomata**, **Yazılım Tasarım Mimarisi (DDD/Hexagonal)**, **Veri Tabanı İşlem Tutarlılığı** ve **Test / Doğrulama Mühendisliği** — 14 haftalık uygulamalı bir müfredatla bütünleştirir.

---

## 1. 14 Haftalık Çekirdek Müfredat Planı

| Hafta | Ana Konu Başlığı | Biçimsel Kavramlar ve Örüntüler | Laboratuvar Çıktısı |
| :---: | :--- | :--- | :--- |
| 1–2 | Gereksinim ve Alan Modelleme | Kullanım senaryoları, Event Storming, Ubiquitous Language | Sınırlı Bağlam (Bounded Context) haritası |
| 3–4 | Biçimsel Diller ve Sonlu Otomatlar | DFA, NFA, $\epsilon$-geçişler, düzenli ifadeler, durum makinesi | Deterministik iş akışı (workflow) DFA motoru |
| 5–6 | Nesne Yönelimli Tasarım ve SOLID | SRP, OCP, LSP, ISP, DIP; Strateji, Fabrika, Gözlemci desenleri | Yeniden düzenlenmiş (refactored) çekirdek modül |
| 7–8 | Mimari Stiller ve Sınırlar | Katmanlı, Altıgen (Ports & Adapters), Temiz Mimari, C4 | Ports & Adapters ile izole edilmiş alan katmanı |
| 9–10 | Veri Sözleşmeleri ve ACID Tutarlılığı | Normalizasyon, izolasyon seviyeleri, iyimser/kötümser kilitleme | Eşzamanlı işlem (transaction) çatışma testi |
| 11–12 | Test Mühendisliği ve Doğrulama | Test piramidi, sahteleme (mock/stub), özellik tabanlı test | `pytest` + Hypothesis değişmez test paketi |
| 13–14 | CI/CD, Statik Analiz ve Gözlemlenebilirlik | SAST, kod kapsamı, yapılandırılmış log, OpenTelemetry izleri | Otomatik kalite kapılı CI boru hattı |

---

## 2. Altıgen Mimari (Ports & Adapters) Diyagramı

```mermaid
flowchart LR
    subgraph Driving["Sürücü Adaptörler (Primary)"]
        HTTP["REST / gRPC Controller"]
        CLI["CLI / Mesaj Tüketicisi"]
    end
    subgraph Core["Alan Çekirdeği (Domain Core)"]
        INPORT["Giriş Portları (Use Cases)"]
        DOMAIN["Varlıklar, Değer Nesneleri & Değişmezler"]
        OUTPORT["Çıkış Portları (Repository / Event Interfaces)"]
    end
    subgraph Driven["Sürülen Adaptörler (Secondary)"]
        DB["PostgreSQL Repository"]
        BROKER["Kafka / Outbox Yayıncısı"]
    end
    HTTP & CLI --> INPORT --> DOMAIN --> OUTPORT
    OUTPORT --> DB & BROKER
```

---

## 3. Biçimsel Model: Sonlu Durum Makinesi (DFA) ile İş Akışı Doğrulaması

Bir sipariş yaşam döngüsü $M = (Q, \Sigma, \delta, q_0, F)$ biçiminde deterministik bir sonlu otomat olarak tanımlandığında, geçersiz durum geçişleri (örneğin iptal edilmiş bir siparişin kargolanması) yapısal olarak imkânsız hale getirilir:

$$\delta: Q \times \Sigma \to Q, \qquad \text{Geçersiz geçişlerde } \delta(q, \sigma) = \bot \text{ (DomainInvariantError)}$$

---

## 4. Çalıştırılabilir Python Laboratuvarı: Değişmez Korumalı Sipariş Durum Makinesi

```python
from dataclasses import dataclass, field

class DomainInvariantError(Exception):
    pass

TRANSITIONS: dict[tuple[str, str], str] = {
    ("DRAFT", "SUBMIT"): "PENDING_PAYMENT",
    ("PENDING_PAYMENT", "PAY"): "PAID",
    ("PENDING_PAYMENT", "CANCEL"): "CANCELLED",
    ("PAID", "SHIP"): "SHIPPED",
    ("PAID", "REFUND"): "REFUNDED",
    ("SHIPPED", "DELIVER"): "DELIVERED",
}

@dataclass
class OrderStateMachine:
    order_id: str
    state: str = "DRAFT"
    history: list[tuple[str, str, str]] = field(default_factory=list)

    def apply(self, event: str) -> str:
        key = (self.state, event)
        if key not in TRANSITIONS:
            raise DomainInvariantError(
                f"Geçersiz geçiş: durum='{self.state}', olay='{event}'"
            )
        next_state = TRANSITIONS[key]
        self.history.append((self.state, event, next_state))
        self.state = next_state
        return self.state

if __name__ == "__main__":
    order = OrderStateMachine(order_id="ORD-2026-001")
    for ev in ["SUBMIT", "PAY", "SHIP", "DELIVER"]:
        order.apply(ev)
    print(f"Son durum: {order.state} | Geçiş sayısı: {len(order.history)}")
    try:
        order.apply("CANCEL")
    except DomainInvariantError as err:
        print(f"Değişmez korundu -> {err}")
```

---

## 5. Kanonik Ders Kitapları

- **Eric Evans** — *Domain-Driven Design: Tackling Complexity in the Heart of Software*
- **Mark Richards & Neal Ford** — *Fundamentals of Software Architecture*
- **Martin Fowler** — *Refactoring: Improving the Design of Existing Code (2nd Ed.)*
- **Erich Gamma, Richard Helm, Ralph Johnson, John Vlissides** — *Design Patterns (GoF)*
- **Vladimir Khorikov** — *Unit Testing: Principles, Practices, and Patterns*
