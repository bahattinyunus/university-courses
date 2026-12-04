[← Kademe](./README.md) · [📚 Bölüm](../README.md) · [🌌 UAOS Ana Sayfa](../../../readme.md)

# ⚙️ Ağ Güvenliği, Sistem Savunması ve Uygulamalı Kriptografi

### *Siber Güvenlik Mühendisliği · Kademe 02 Ders ve Uygulama Modülü*

> *“Savunmacılar grafikler ve sistem mimarisiyle düşünür; saldırganlar ise tek bir zayıf bağlantıyla.”* — **John Lambert**

---

## 1. Haftalık Çekirdek Ders İzlencesi

| Hafta | Konu Başlığı | Kuramsal Odak | Uygulama / Laboratuvar |
| :---: | :--- | :--- | :--- |
| 1–2 | Uygulamalı Kriptografi ve AEAD | AES-GCM, ChaCha20-Poly1305, HKDF, nonce güvenliği | Python `cryptography` ile güvenli mesajlaşma |
| 3–4 | Açık Anahtar Altyapısı (PKI) ve TLS 1.3 | X.509 sertifika zinciri, el sıkışma, ileri gizlilik (PFS) | OpenSSL ile yerel CA ve mTLS yapılandırması |
| 5–6 | Ağ Güvenliği ve Protokol Saldırıları | ARP/BGP/DNS zehirlenmesi, güvenlik duvarı, IDS/IPS | Suricata kural yazımı ve PCAP trafik analizi |
| 7–8 | İşletim Sistemi ve Bellek Güvenliği | ASLR, DEP/NX, Stack Canary, ayrıcalık ayrımı | Kontrollü VM'de bellek güvenliği analizleri |
| 9–10 | Web ve API Uygulama Güvenliği | OWASP Top 10, SQLi, XSS, CSRF, SSRF, OAuth2/OIDC | Güvenli kod incelemesi ve yama geliştirme |
| 11–12 | Kimlik ve Erişim Yönetimi (IAM) | RBAC, ABAC, Bell–LaPadula / Biba modelleri, MFA/FIDO2 | Politika tabanlı erişim kontrol motoru |
| 13–14 | Günlükleme, SIEM ve Olay Müdahalesi | Merkezi korelasyon, MITRE ATT&CK haritalama | Sahte ihlal senaryosunda kök neden analizi |

---

## 2. Biçimsel Güvenlik Modelleri

### 2.1 Bell–LaPadula Gizlilik Modeli
Çok düzeyli güvenlik sistemlerinde (MLS) özne $s$ ve nesne $o$ için gizlilik sınıflandırması $L(\cdot)$ olmak üzere iki temel aksiyom bilgi sızıntısını engeller:
- **Basit Güvenlik Özelliği (No Read Up):** $s$, $o$'yu yalnızca $L(s) \ge L(o)$ ise okuyabilir.
- **Yıldız ($*$) Özelliği (No Write Down):** $s$, $o$'ya yalnızca $L(s) \le L(o)$ ise yazabilir.

### 2.2 Kimlik Doğrulamalı Şifreleme (AEAD)
Modern ağ protokollerinde (TLS 1.3, QUIC) gizlilik ve bütünlük ayrı değil, tek bir atomik ilkelde sağlanır:

$$(C, T) = \operatorname{AEAD\_Enc}(K, N, P, A)$$

Burada $K$ anahtar, $N$ tek kullanımlık *nonce*, $P$ düz metin, $A$ ek kimlik doğrulamalı veri (başlıklar) ve $T$ bütünlük etiketidir.

---

## 3. Çok Katmanlı Ağ ve Uygulama Savunma Mimarisi

```mermaid
flowchart LR
    EXT["Dış İstemci / İnternet"] --> WAF["WAF & DDoS Koruması (TLS 1.3)"]
    WAF --> GW["API Geçidi (mTLS + OIDC Doğrulama)"]
    GW --> APP["İzole Uygulama Katmanı (En Az Yetki)"]
    APP --> DB["Şifreli Veritabanı (TDE + Parametrik Sorgu)"]
    WAF --> SIEM["SIEM & Telemetri Korelasyonu"]
    GW --> SIEM
    APP --> SIEM
```

---

## 4. Uygulamalı Python Laboratuvarı: HMAC-SHA256 ile Sabit Zamanlı Bütünlük Doğrulaması

Aşağıdaki laboratuvar, zamanlama yan kanal saldırılarına (timing side-channel) karşı `hmac.compare_digest` kullanarak mesaj bütünlüğünü doğrular:

```python
import hashlib
import hmac
import secrets

def sign_message(key: bytes, payload: bytes) -> str:
    return hmac.new(key, payload, hashlib.sha256).hexdigest()

def verify_message(key: bytes, payload: bytes, received_tag: str) -> bool:
    expected_tag = sign_message(key, payload)
    # Sabit zamanlı karşılaştırma: zamanlama sızıntısını önler
    return hmac.compare_digest(expected_tag, received_tag)

secret_key = secrets.token_bytes(32)
message = b"uid=42&role=auditor&ts=1735689600"
tag = sign_message(secret_key, message)

assert verify_message(secret_key, message, tag) is True
assert verify_message(secret_key, b"uid=42&role=admin&ts=1735689600", tag) is False
print(f"Doğrulama başarılı | HMAC-SHA256: {tag[:24]}...")
```

**Laboratuvar Görevi:** Mesaj yapısına zaman damgası penceresi (ör. $\pm 60$ saniye) ve tek kullanımlık `nonce` önbelleği ekleyerek tekrar gönderim (replay) saldırılarına karşı koruma geliştiriniz.

---

## 5. Kanonik Ders Kitapları

1. **William Stallings & Lawrie Brown**, *Computer Security: Principles and Practice* (5th Ed.), Pearson, 2023.
2. **Michael Goodrich & Roberto Tamassia**, *Introduction to Computer Security*, Pearson, 2011.
3. **Adam Shostack**, *Threat Modeling: Designing for Security*, Wiley, 2014.
4. **Dafydd Stuttard & Marcus Pinto**, *The Web Application Hacker's Handbook* (2nd Ed.), Wiley, 2011.
