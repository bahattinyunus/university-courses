[← Kademe](./README.md) · [📚 Bölüm](../README.md) · [🌌 UAOS Ana Sayfa](../../../readme.md)

# ⚖️ Fiziğin Birinci İlkeleri: Newton, Lagrange ve Noether Korunum Yasaları

### *Fizik · Kademe 01 Ders ve Uygulama Modülü*

> *“Doğa yasalarının her simetrisine karşılık bir korunum yasası vardır.”* — **Emmy Noether (1918 teoreminin özü)**

---

## 1. Birinci İlkeler (First-Principles) Fiziksel Temeller

Klasik mekanik yalnızca $F = ma$ denkleminden ibaret değildir; modern fiziğin tüm dallarına (kuantum alan kuramı, genel görelilik, istatistiksel mekanik) uzanan **varyasyonel ilkeler** ve **simetri–korunum** ilişkisi üzerine kuruludur.

### 1.1 Newton Mekaniği ve Eylemsiz Çerçeveler
Bir $m$ kütleli parçacığın momentumu $\mathbf{p} = m\dot{\mathbf{r}}$ olmak üzere hareket denklemi $\mathbf{F} = \dot{\mathbf{p}}$ şeklindedir. Ancak kısıtlı sistemlerde (ör. eğik düzlemdeki sarkaç, çift sarkaç) kısıt kuvvetlerini tek tek belirlemek yerine **genelleştirilmiş koordinatlara** ($q_1, \dots, q_n$) geçmek çok daha güçlüdür.

### 1.2 Hamilton'un En Az (Durağan) Eylem İlkesi ve Euler–Lagrange Denklemleri
Kinetik enerji $T$ ve potansiyel enerji $V$ olmak üzere sistemin Lagranjiyeni $L(q, \dot{q}, t) = T - V$ olarak tanımlanır. Sistemin $t_1$'den $t_2$'ye izlediği gerçek yörünge, eylem fonksiyonelini durağan kılar:

$$S[q] = \int_{t_1}^{t_2} L(q, \dot{q}, t) \, dt, \qquad \delta S = 0 \implies \frac{d}{dt}\left(\frac{\partial L}{\partial \dot{q}_i}\right) - \frac{\partial L}{\partial q_i} = 0$$

### 1.3 Noether Teoremi (Simetri $\iff$ Korunum)
Lagranjiyen sürekli bir dönüşüm altında değişmez kalıyorsa korunan bir nicelik doğar:
- **Zaman öteleme simetrisi** ($\partial L / \partial t = 0$) $\implies$ **Enerjinin Korunumu** ($H = \sum \dot{q}_i p_i - L$).
- **Uzay öteleme simetrisi** ($\partial L / \partial x = 0$) $\implies$ **Çizgisel Momentumun Korunumu**.
- **Uzay dönme simetrisi** ($\partial L / \partial \phi = 0$) $\implies$ **Açısal Momentumun Korunumu**.

---

## 2. Kuramsal Yapı Diyagramı (Mermaid)

```mermaid
flowchart TD
    A["Durağan Eylem İlkesi<br/>δS = δ∫ L(q, q̇, t) dt = 0"] --> B["Euler–Lagrange Denklemleri<br/>d/dt(∂L/∂q̇ᵢ) - ∂L/∂qᵢ = 0"]
    A --> C["Noether Teoremi<br/>Sürekli Simetriler"]
    C --> D["Zaman Ötelemesi → Enerji (H)"]
    C --> E["Uzay Ötelemesi → Momentum (p)"]
    C --> F["Dönme Simetrisi → Açısal Momentum (L)"]
    B --> G["Legendre Dönüşümü<br/>H(q, p) = Σ q̇ᵢpᵢ - L"]
    G --> H["Hamilton Denklemleri &<br/>Kuantizasyon Köprüsü"]
```

---

## 3. Çözümlü Türetim: Merkezi Potansiyelde Açısal Momentumun Korunumu

Kütlesi $m$ olan bir parçacık, yalnızca merkeze olan uzaklığa bağlı $V(r)$ potansiyeli altında düzlemde hareket etsin. Kutupsal koordinatlarda $(r, \theta)$ hızın karesi $v^2 = \dot{r}^2 + r^2 \dot{\theta}^2$ olduğundan Lagranjiyen:

$$L(r, \dot{r}, \theta, \dot{\theta}) = \frac{1}{2}m\left(\dot{r}^2 + r^2\dot{\theta}^2\right) - V(r)$$

1. **Döngüsel (Cyclic) Koordinat Tespiti:** Lagranjiyen $\theta$ açısına açıkça bağlı değildir ($\frac{\partial L}{\partial \theta} = 0$). Bu, sistemin dönme simetrisine sahip olduğunu gösterir.
2. **Euler–Lagrange Denklemi ($\theta$ için):**

$$\frac{d}{dt}\left(\frac{\partial L}{\partial \dot{\theta}}\right) - \frac{\partial L}{\partial \theta} = 0 \implies \frac{d}{dt}\left(m r^2 \dot{\theta}\right) = 0$$

3. **Fiziksel Sonuç:** $p_\theta = m r^2 \dot{\theta} = \ell = \text{sabit}$ (açısal momentum korunur). Bu doğrudan **Kepler'in İkinci Yasası**'nı (alanlar yasası: $\frac{dA}{dt} = \frac{1}{2}r^2\dot{\theta} = \frac{\ell}{2m} = \text{sabit}$) verir.
4. **Radyal Hareket ($r$ için):** $m\ddot{r} - m r \dot{\theta}^2 + \frac{dV}{dr} = 0 \implies m\ddot{r} = -\frac{d}{dr}\left(V(r) + \frac{\ell^2}{2mr^2}\right)$, yani etkin potansiyel $V_{\text{eff}}(r)$ doğal biçimde ortaya çıkar.

---

## 4. Çekirdek Başvuru Kaynakları

- **Daniel Kleppner & Robert Kolenkow**, *An Introduction to Mechanics* (Cambridge University Press) — Newton mekaniğinde derinlikli problem çözümü.
- **John R. Taylor**, *Classical Mechanics* (University Science Books) — Lagranjiyen ve Hamiltonyen mekaniğe en berrak lisans girişi.
- **Herbert Goldstein, Charles Poole & John Safko**, *Classical Mechanics* (Pearson) — İleri klasik mekanik ve kanonik dönüşümler klasiği.
- **L. D. Landau & E. M. Lifshitz**, *Mechanics (Course of Theoretical Physics, Vol. 1)* — Simetri ve en az eylem ilkesinden saf türetim şaheseri.
