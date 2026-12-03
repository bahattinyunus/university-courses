# 📸 Hesaplamalı Fotoğrafçılık, Işık Alanı Görüntüleme ve Nöral Işınım Alanları
### *İleri Görüntüleme Bilimi Araştırma Raporu & Mühendislik Monografı (2026+)*

> **Odak Alanı:** Plenoptik Fonksiyon, Işık Alanı Sentezi, Nöral Işınım Alanları (NeRF), 3D Gaussian Splatting, Diferansiyellenebilir İşleme
> *“Klasik fotoğraf ışığı iki boyutlu bir düzleme hapseder; hesaplamalı fotoğrafçılık ise ışığın uzaydaki tüm yönelimlerini ve dalga boylarını matematiksel bir veri yapısına dönüştürür.”*

---

## 📌 1. Giriş ve Kuramsal Temeller

Geleneksel optik kameralar, üç boyutlu sahneden gelen beş boyutlu ışın demetlerini tek bir sensör düzlemi üzerinde açısal integrasyona tabi tutarak derinlik, odak ve bakış açısı bilgisini geri döndürülemez biçimde kaybeder. **Hesaplamalı Fotoğrafçılık (Computational Photography)** ve **Işık Alanı Görüntüleme (Light-Field Imaging)** paradigmaları; optik donanımı (mikro-lens dizileri, kodlanmış açıklıklar, çoklu kamera kafesleri, olay tabanlı sensörler) doğrudan ters problem çözücü algoritmalarla ortak tasarlayarak (co-design) yakalama sonrası yeniden odaklama, serbest bakış açısı sentezi (novel-view synthesis) ve fiziksel tabanlı yeniden aydınlatma (relighting) olanağı sunar.

Son yıllarda bu alan, **Plenoptik (Light-Field) Geometri** ile **Diferansiyellenebilir Nöral Sahne Temsillerinin** (NeRF ve 3D Gaussian Splatting) birleşmesiyle köklü bir dönüşüm geçirmiştir. Artık sahne yalnızca piksel yoğunluklarından ibaret bir dizi değil; sürekli hacimsel yoğunluk $\sigma(\mathbf{x})$, yöne bağımlı radyans $\mathbf{c}(\mathbf{x}, \mathbf{d})$ ve anizotropik Gauss dağılımlarından oluşan, gradyan tabanlı optimize edilebilen dört veya altı boyutlu bir ışık taşınım alanıdır.

---

## 📐 2. Matematiksel ve Biçimsel Modeller

### 2.1. 7B Plenoptik Fonksiyondan 4B İki-Düzlem Işık Alanına İndirgeme
Adelson ve Bergen'in tanımladığı 7 boyutlu plenoptik fonksiyon $P(\theta, \phi, \lambda, t, V_x, V_y, V_z)$, boş uzayda ışının doğrusal yayıldığı ve ortamın homojen olduğu varsayımıyla zaman ($t$) ve dalga boyu ($\lambda$) sabitlendiğinde, iki paralel düzlem $(u, v)$ (açıklık düzlemi) ve $(s, t)$ (görüntü düzlemi) üzerinden parametrelendirilen **4 boyutlu Işık Alanı Fonksiyonuna** indirgenir:

$$L : \Omega_{uv} \times \Omega_{st} \subset \mathbb{R}^4 \longrightarrow \mathbb{R}^3_{+}, \quad (u, v, s, t) \longmapsto L(u, v, s, t)$$

Sentetik odak düzlemi mesafesi $\alpha = F' / F$ oranıyla ölçeklendiğinde, sanal sensör düzlemindeki yeniden odaklanmış (refocused) ışınım integrali **Fourier Dilim Teoremi (Fourier Slice Theorem)** ile doğrudan ilişkilidir:

$$E_{\alpha}(x, y) = \frac{1}{\alpha^2 F^2} \iint_{\Omega_{uv}} L\left(u, v, \; u + \frac{x - u}{\alpha}, \; v + \frac{y - v}{\alpha}\right) \cos^4\theta \, du \, dv$$

Burada $\alpha > 1$ sahneyi kameradan uzağa, $\alpha < 1$ ise kameraya yakına odaklar; $\cos^4\theta$ terimi ise doğal optik vinyet etkisini modeller.

### 2.2. Nöral Işınım Alanları (NeRF) Hacimsel İşleme İntegrali
Bir kamera ışını $\mathbf{r}(t) = \mathbf{o} + t\mathbf{d}$ boyunca beklenen piksel rengi $C(\mathbf{r})$, klasik optik emisyon-soğurma (emission-absorption) hacimsel işleme denklemiyle hesaplanır:

$$C(\mathbf{r}) = \int_{t_n}^{t_f} T(t) \, \sigma(\mathbf{r}(t)) \, \mathbf{c}(\mathbf{r}(t), \mathbf{d}) \, dt, \quad T(t) = \exp\left( -\int_{t_n}^{t} \sigma(\mathbf{r}(s)) \, ds \right)$$

Burada $T(t)$, $t_n$ sınırından $t$ noktasına kadar ışının başka bir parçacığa çarpmadan geçme olasılığını (transmittance) verir. Çoklu pozlanmış görüntüler üzerinde fotometrik kayıp $\mathcal{L}_{\text{photo}} = \sum_{\mathbf{r} \in \mathcal{R}} \| \hat{C}(\mathbf{r}) - C_{\text{gt}}(\mathbf{r}) \|_2^2$ minimize edilerek sahne geometrisi öğrenilir.

### 2.3. 3D Gaussian Splatting (3DGS) Kovaryans Projeksiyonu
Açık (explicit) anizotropik 3B Gauss ilkselleri, ölçek matrisi $S \in \mathbb{R}^{3 \times 3}$ ve kuaterniyon tabanlı rotasyon matrisi $R \in SO(3)$ ile pozitif yarı tanımlı kovaryans $\Sigma = R S S^T R^T$ olarak ifade edilir. Görüntü düzlemine (ray space) izdüşüm için görüntüleme matrisi $W$ ve afin yaklaşım Jakobiyeni $J$ kullanılır:

$$\Sigma' = J W \Sigma W^T J^T, \qquad C_{\text{splat}} = \sum_{i \in \mathcal{N}} \mathbf{c}_i(\mathbf{d}) \, \alpha_i \prod_{j=1}^{i-1} (1 - \alpha_j)$$

Burada $\mathbf{c}_i(\mathbf{d})$, Küresel Harmonikler (Spherical Harmonics - SH) katsayıları ile yön bağımlı görünümü (specularity) kodlar ve derinlik sıralı $\alpha$-harmanlama ile gerçek zamanlı (>100 FPS) işleme sağlar.

---

## 🏗️ 3. Sistem Mimarisi

```mermaid
graph TD
    MLA["Plenoptik / Çoklu Kamera Dizisi<br/>4B Ham Işık Alanı Verisi"]
    Calib["Radyometrik Kalibrasyon &amp;<br/>Epipolar Düzlem Analizi (EPI)"]
    Noise["Poisson-Gaussian Gürültü Giderme<br/>&amp; Burst HDR Hizalama"]
    Rep["Hibrit Sahne Temsili<br/>3DGS + Hash-Grid NeRF"]
    DiffRend["Diferansiyellenebilir Tile Rasterizer<br/>ve Hacimsel Işın İzleme"]
    Post["Sentetik Açıklık Odaklama<br/>&amp; BRDF Yeniden Aydınlatma"]

    MLA --> Calib
    Calib --> Noise
    Noise --> Rep
    Rep --> DiffRend
    DiffRend -->|Fotometrik &amp; LPIPS Gradyanı| Rep
    DiffRend --> Post
```

---

## 📊 4. Karşılaştırmalı Analiz Matrisi

| Görüntüleme Paradigması | Sahne Temsili | İşleme Karmaşıklığı | Odak / Bakış Esnekliği | Bellek Ayak İzi |
| :--- | :--- | :---: | :--- | :---: |
| **Geleneksel İğne Deliği (Pinhole)** | 2B Ayrık Piksel Matrisi | $\mathcal{O}(H \cdot W)$ | Sabit; yakalama sonrası yok | Düşük |
| **Mikro-Lens Plenoptik (Lytro/Raytrix)** | 4B Işık Alanı Tensörü $L(u,v,s,t)$ | $\mathcal{O}(N_{uv} \cdot H \cdot W)$ | Dar taban çizgisi; anlık yeniden odak | Yüksek |
| **NeRF / Instant-NGP** | Sürekli MLP + Hash Grid | $\mathcal{O}(N_{\text{rays}} \cdot N_{\text{samples}})$ | Tam $6\text{DoF}$ serbest bakış sentezi | Çok Düşük |
| **3D Gaussian Splatting (3DGS)** | Anizotropik 3B Gauss Kümesi + SH | $\mathcal{O}(N_{\text{gauss}} \log N_{\text{gauss}})$ | Tam $6\text{DoF}$ + 100+ FPS rasterizasyon | Orta-Yüksek |
| **Olay Tabanlı Hesaplamalı Kamera** | Asenkron $(x, y, t, p)$ Dürtü Akışı | $\mathcal{O}(|\mathcal{E}|)$ (Seyrek) | Mikrosaniye zamansal çözünürlük | Çok Düşük |

---

## 💻 5. Referans Python Uygulaması

Aşağıdaki bağımsız Python modülü; 4 boyutlu ayrık bir ışık alanı (light-field) tensörü üzerinden **sentetik açıklık kaydırma-ve-toplama (shift-and-sum refocusing)** işlemini ve bir ışın boyunca **3B hacimsel/Gauss alfa-harmanlama (alpha-compositing)** integralini sayısal olarak gerçekler:

```python
"""
4B Işık Alanı Sentetik Odaklama ve Hacimsel Alfa-Harmanlama Motoru
"""
from dataclasses import dataclass
from typing import List, Tuple
import math


@dataclass(frozen=True)
class GaussianSplat1D:
    depth: float
    sigma_z: float
    opacity: float
    rgb: Tuple[float, float, float]


def synthetic_aperture_refocus(
    light_field: List[List[List[List[float]]]],
    alpha: float,
    out_height: int,
    out_width: int,
) -> List[List[float]]:
    """
    4B L[u][v][s][t] ışık alanı üzerinde shear-and-integrate sentetik odaklama.
    alpha = 1.0 varsayılan odak düzlemi; alpha != 1.0 düzlemi öne/arkaya kaydırır.
    """
    u_dim = len(light_field)
    v_dim = len(light_field[0])
    s_dim = len(light_field[0][0])
    t_dim = len(light_field[0][0][0])
    u_center = (u_dim - 1) / 2.0
    v_center = (v_dim - 1) / 2.0
    output = [[0.0] * out_width for _ in range(out_height)]

    for y in range(out_height):
        for x in range(out_width):
            acc = 0.0
            weight_sum = 0.0
            for u in range(u_dim):
                du = u - u_center
                for v in range(v_dim):
                    dv = v - v_center
                    s_f = y + dv * (1.0 - 1.0 / alpha)
                    t_f = x + du * (1.0 - 1.0 / alpha)
                    s_idx = int(round(s_f))
                    t_idx = int(round(t_f))
                    if 0 <= s_idx < s_dim and 0 <= t_idx < t_dim:
                        acc += light_field[u][v][s_idx][t_idx]
                        weight_sum += 1.0
            output[y][x] = acc / weight_sum if weight_sum > 0.0 else 0.0
    return output


def volume_alpha_composite(
    splats: List[GaussianSplat1D],
    bg_rgb: Tuple[float, float, float] = (0.0, 0.0, 0.0),
) -> Tuple[float, float, float]:
    """
    Önden arkaya (front-to-back) sıralı 3DGS alfa-harmanlama integrali:
    C = sum_i c_i * alpha_i * T_i,  T_i = prod_{j<i} (1 - alpha_j)
    """
    ordered = sorted(splats, key=lambda g: g.depth)
    transmittance = 1.0
    r_acc, g_acc, b_acc = 0.0, 0.0, 0.0

    for g in ordered:
        if transmittance < 1e-4:
            break
        alpha = max(0.0, min(0.99, g.opacity * math.exp(-0.5 / max(g.sigma_z, 1e-6))))
        contrib = transmittance * alpha
        r_acc += contrib * g.rgb[0]
        g_acc += contrib * g.rgb[1]
        b_acc += contrib * g.rgb[2]
        transmittance *= 1.0 - alpha

    return (
        r_acc + transmittance * bg_rgb[0],
        g_acc + transmittance * bg_rgb[1],
        b_acc + transmittance * bg_rgb[2],
    )
```

---

## 📚 6. Kanonik Bibliyografya ve Temel Eserler

1. **Adelson, E. H., & Bergen, J. R. (1991):** *“The Plenoptic Function and the Elements of Early Vision”*, Computational Models of Visual Processing, MIT Press.
2. **Levoy, M., & Hanrahan, P. (1996):** *“Light Field Rendering”*, Proceedings of ACM SIGGRAPH 1996, pp. 31–42.
3. **Ng, R., Levoy, M., Brédif, M., Duval, G., Horowitz, M., & Hanrahan, P. (2005):** *“Light Field Photography with a Hand-Held Plenoptic Camera”*, Stanford Tech Report CTSR 2005-02.
4. **Mildenhall, B., Srinivasan, P. P., Tancik, M., Barron, J. T., Ramamoorthi, R., & Ng, R. (2020):** *“NeRF: Representing Scenes as Neural Radiance Fields for View Synthesis”*, ECCV 2020.
5. **Kerbl, B., Kopanas, G., Leimkühler, T., & Drettakis, G. (2023):** *“3D Gaussian Splatting for Real-Time Radiance Field Rendering”*, ACM Transactions on Graphics (SIGGRAPH).
6. **Hasinoff, S. W. et al. (2016):** *“Burst Photography for High Dynamic Range and Low-Light Imaging on Mobile Cameras”*, ACM Transactions on Graphics, 35(6).
7. **Gallego, G. et al. (2020):** *“Event-Based Vision: A Survey”*, IEEE Transactions on Pattern Analysis and Machine Intelligence (TPAMI).

---

## 🔬 7. Açık Araştırma Problemleri (2026+)

- **4B Dinamik Işık Alanları ve Zamansal Sıkıştırma:** Saniyede 60+ kare hızında hareketli sahnelerin 4D Gaussian Splatting (4DGS) ile bellek sınırlarını aşmadan gerçek zamanlı akışı ve sıkıştırılması.
- **Ters Aydınlatma ve BRDF Ayrıştırma Belirsizliği:** Tek seferlik çoklu-görünüm yakalamalarda geometrik albedo, speküler pürüzlülük ve ortam aydınlatmasının (environment map) fiziksel olarak benzersiz ayrıştırılması.
- **Optik-Algoritmik Ortak Tasarım (End-to-End Deep Optics):** Kırınımlı optik elemanların (DOE) faz profillerinin, arkadaki 3DGS/difüzyon geri çatım ağının kayıp fonksiyonuyla uçtan uca ortak optimize edilmesi.
- **Kanonik Fotoğrafik Gerçekçilik ve Halüsinasyon Sınırları:** Düşük foton bütçeli veya yoğun örtülü (occluded) bölgelerde üretken difüzyon priors kullanımının ölçüm sadakati (measurement fidelity) ile dengelenmesi.
