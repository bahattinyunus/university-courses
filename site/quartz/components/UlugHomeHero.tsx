import { QuartzComponent, QuartzComponentConstructor, QuartzComponentProps } from "./types"
import { FullSlug, SimpleSlug, joinSegments, pathToRoot, resolveRelative } from "../util/path"
import { ULUG_DATA } from "../data/ulugData"
// @ts-ignore
import script from "./scripts/ulugHome.inline"
// @ts-ignore
import style from "./styles/ulugHome.scss"

function assetSrc(currentSlug: FullSlug, filename: string): string {
  return joinSegments(pathToRoot(currentSlug), "assets", filename)
}

export default (() => {
  const UlugHomeHero: QuartzComponent = ({ fileData }: QuartzComponentProps) => {
    const slug = (fileData.slug ?? "index") as FullSlug
    const {
      stats,
      pillars,
      faculties,
      tiers,
      tracks,
      labs,
      extra_docs,
      featured_monographs,
      mental_models,
      quotes,
    } = ULUG_DATA

    return (
      <div class="ulug-home-shell" data-ulug-home="">
        {/* 1. Executive 2-Column Hero */}
        <section class="ulug-hero" aria-label="ULUĞ Açık Bilim Gözlemevi">
          <div class="ulug-hero-copy">
            <span class="ulug-pill">
              <span class="ulug-pill-dot" aria-hidden="true" />
              <span>UAOS v5.5 · Semerkant Rasathanesi Açık Bilim Ağı</span>
            </span>

            <h1 class="ulug-hero-title">
              <span class="ulug-hero-gradient">ULUĞ</span> — Evrensel Akademik İşletim Sistemi
            </h1>

            <p class="ulug-hero-lead">
              <strong>{stats.pillars} üst bilim alanı</strong>,{" "}
              <strong>{stats.faculties} tematik fakülte</strong> ve{" "}
              <strong>{stats.disciplines} akademik disiplini</strong> standart{" "}
              <code>00–06</code> müfredat protokolü ve çift yönlü{" "}
              <strong>Bilgi Grafiği</strong> içinde birleştiren açık bilim kütüphanesi.
            </p>

            <div class="ulug-hero-actions">
              <a class="ulug-btn ulug-btn-primary" href="#ulug-catalog">
                <span>{stats.disciplines} Bölümü Keşfet</span>
              </a>

              <button
                type="button"
                class="ulug-btn ulug-btn-secondary"
                data-ulug-open-graph=""
              >
                <span>Global Bilgi Grafiği</span>
              </button>

              <button
                type="button"
                class="ulug-btn ulug-btn-ghost"
                data-ulug-open-search=""
              >
                <span>Hızlı Arama (Ctrl K)</span>
              </button>
            </div>
          </div>

          <figure class="ulug-hero-media">
            <img
              src={assetSrc(slug, "uaos_portal_hero_v6.png")}
              alt="ULUĞ Açık Bilim Gözlemevi Semerkant Mimarisi"
              loading="eager"
            />
            <figcaption class="ulug-hero-caption">
              <span>{stats.total_pages} Bilgi Grafiği Düğümü</span>
              <span>
                {stats.course_modules} Modül · {stats.monographs} Monograf · {stats.tracks} Rota
              </span>
            </figcaption>
          </figure>
        </section>

        {/* 2. 6-Column Telemetry Strip */}
        <section class="ulug-kpi-strip" aria-label="Akademik Kapsam Göstergeleri">
          <a class="ulug-kpi-cell" href="#ulug-pillars">
            <span class="ulug-kpi-value">{stats.pillars}</span>
            <span class="ulug-kpi-label">Üst Bilim Alanı</span>
          </a>
          <a class="ulug-kpi-cell" href="#ulug-catalog">
            <span class="ulug-kpi-value">{stats.faculties}</span>
            <span class="ulug-kpi-label">Tematik Fakülte</span>
          </a>
          <a
            class="ulug-kpi-cell internal"
            href={resolveRelative(slug, "00-Baslangic/374-disiplin-katalogu" as SimpleSlug)}
          >
            <span class="ulug-kpi-value">{stats.disciplines}</span>
            <span class="ulug-kpi-label">Akademik Bölüm</span>
          </a>
          <a
            class="ulug-kpi-cell internal"
            href={resolveRelative(slug, "tags/ders-modulu" as SimpleSlug)}
          >
            <span class="ulug-kpi-value">{stats.course_modules}</span>
            <span class="ulug-kpi-label">Tam Ders Modülü</span>
          </a>
          <a
            class="ulug-kpi-cell internal"
            href={resolveRelative(slug, "tags/arastirma-monografi" as SimpleSlug)}
          >
            <span class="ulug-kpi-value">{stats.monographs}</span>
            <span class="ulug-kpi-label">Araştırma Monografı</span>
          </a>
          <a
            class="ulug-kpi-cell internal"
            href={resolveRelative(slug, "tags/amiral-bolum" as SimpleSlug)}
          >
            <span class="ulug-kpi-value">{stats.flagships}</span>
            <span class="ulug-kpi-label">Amiral Bölüm (7/7)</span>
          </a>
        </section>

        {/* 3. Interactive 5 Academic Pillars Bento Grid */}
        <section class="ulug-section" id="ulug-pillars">
          <div class="ulug-section-head">
            <div>
              <div class="ulug-section-kicker">Bilim Taksonomisi</div>
              <h2 class="ulug-section-title">5 Üst Bilim Alanı</h2>
            </div>
            <p class="ulug-section-sub">
              Beş makro çatı altında tasnif edilmiş {stats.faculties} fakülteyi doğrudan filtreleyin.
            </p>
          </div>

          <div class="ulug-pillars-grid">
            {pillars.map((p) => (
              <article class="ulug-pillar-card">
                <div>
                  <div class="ulug-pillar-top">
                    <span class="ulug-code-badge">ALAN {p.code}</span>
                    <span class="ulug-pillar-stat-line">
                      {p.faculty_count} fakülte · {p.dept_count} bölüm
                    </span>
                  </div>
                  <h3 class="ulug-pillar-title">{p.title}</h3>
                  <p class="ulug-pillar-desc">{p.subtitle}</p>
                </div>

                <div class="ulug-pillar-tags">
                  <span class="ulug-mini-chip">{p.flagship_count} Amiral</span>
                  <span class="ulug-mini-chip">{p.module_count} Modül</span>
                  <span class="ulug-mini-chip">{p.monograph_count} Monograf</span>
                </div>

                <div class="ulug-pillar-foot">
                  <button
                    type="button"
                    class="ulug-inline-btn"
                    data-ulug-select-pillar={p.id}
                  >
                    Katalogda Filtrele
                  </button>
                  <a
                    class="ulug-inline-link internal"
                    href={resolveRelative(slug, p.slug as SimpleSlug)}
                  >
                    Alan İndeksi →
                  </a>
                </div>
              </article>
            ))}
          </div>
        </section>

        {/* 4. Docusaurus-Style Faceted Live Classifier (21 Faculties & 374 Depts) */}
        <section class="ulug-section" id="ulug-catalog">
          <div class="ulug-section-head">
            <div>
              <div class="ulug-section-kicker">Canlı Disiplin Sınıflandırıcısı</div>
              <h2 class="ulug-section-title">
                {stats.faculties} Fakülte &amp; {stats.disciplines} Akademik Bölüm
              </h2>
            </div>
            <span class="ulug-match-counter" data-ulug-match-count="">
              {stats.disciplines} bölüm · {stats.faculties} fakülte
            </span>
          </div>

          <div class="ulug-catalog-toolbar">
            <div class="ulug-toolbar-row">
              <div class="ulug-search-wrap">
                <svg
                  class="ulug-search-icon"
                  viewBox="0 0 24 24"
                  width="15"
                  height="15"
                  fill="none"
                  stroke="currentColor"
                  stroke-width="2"
                  aria-hidden="true"
                >
                  <circle cx="11" cy="11" r="7" />
                  <line x1="20" y1="20" x2="16.2" y2="16.2" />
                </svg>
                <input
                  type="search"
                  class="ulug-search-input"
                  data-ulug-search=""
                  placeholder="Bölüm veya fakülte ara (örn: astrofizik, kuantum, hukuk, tıp)..."
                  aria-label="Fakülte ve bölüm filtrele"
                />
                <button
                  type="button"
                  class="ulug-search-clear"
                  data-ulug-search-clear=""
                  aria-label="Aramayı temizle"
                  hidden
                >
                  Temizle
                </button>
              </div>

              <button
                type="button"
                class="ulug-filter-btn"
                data-ulug-flagship-toggle=""
                aria-pressed="false"
              >
                Yalnızca Amiral (7/7)
              </button>

              <button
                type="button"
                class="ulug-filter-btn"
                data-ulug-expand-all=""
                aria-pressed="false"
              >
                Tüm Bölümleri Göster
              </button>
            </div>

            <div class="ulug-toolbar-row">
              <div class="ulug-filter-pills" role="group" aria-label="Bilim alanına göre filtrele">
                <button
                  type="button"
                  class="ulug-filter-btn is-active"
                  data-ulug-pillar-tab="all"
                  aria-pressed="true"
                >
                  Tümü ({stats.faculties})
                </button>
                {pillars.map((p) => (
                  <button
                    type="button"
                    class="ulug-filter-btn"
                    data-ulug-pillar-tab={p.id}
                    aria-pressed="false"
                  >
                    {p.code}. {p.title.split(",")[0].split(" ve ")[0]}
                  </button>
                ))}
              </div>
            </div>
          </div>

          <div class="ulug-faculty-grid">
            {faculties.map((f) => {
              const hiddenOverflow = Math.max(0, f.disciplines.length - 8)
              return (
                <article
                  class="ulug-faculty-card"
                  data-ulug-faculty={f.key}
                  data-pillar={f.pillar_id}
                  data-search={f.search}
                >
                  <div class="ulug-faculty-head">
                    <div>
                      <a
                        class="ulug-faculty-title internal"
                        href={resolveRelative(slug, f.slug as SimpleSlug)}
                      >
                        {f.title}
                      </a>
                      <p class="ulug-faculty-summary">{f.summary}</p>
                    </div>
                  </div>

                  <div class="ulug-faculty-badges">
                    <span>{f.dept_count} Bölüm</span>
                    {f.flagship_count > 0 && <span>· {f.flagship_count} Amiral</span>}
                    {f.module_count > 0 && <span>· {f.module_count} Modül</span>}
                    {f.monograph_count > 0 && <span>· {f.monograph_count} Monograf</span>}
                  </div>

                  <div class="ulug-dept-list">
                    {f.disciplines.map((d, idx) => (
                      <a
                        class={`ulug-dept-chip internal${d.flagship ? " is-flagship" : ""}${idx >= 8 ? " is-collapsed-dept" : ""}`}
                        href={resolveRelative(slug, d.slug as SimpleSlug)}
                        data-ulug-dept=""
                        data-search={d.search}
                        data-flagship={d.flagship ? "1" : "0"}
                      >
                        <span>{d.name}</span>
                        {d.flagship && <span class="ulug-flag-tag">7/7</span>}
                      </a>
                    ))}
                  </div>

                  {hiddenOverflow > 0 && (
                    <button
                      type="button"
                      class="ulug-card-more-btn"
                      data-ulug-expand-card=""
                    >
                      +{hiddenOverflow} bölüm daha
                    </button>
                  )}
                </article>
              )
            })}
          </div>

          <div class="ulug-empty-state" data-ulug-empty="" hidden>
            <p>Seçili arama ve filtre kriterlerine uyan bölüm bulunamadı.</p>
            <button type="button" class="ulug-filter-btn" data-ulug-reset-filters="">
              Filtreleri Sıfırla
            </button>
          </div>
        </section>

        {/* 5. Interactive 7-Tier Protocol Explorer (00-06) */}
        <section class="ulug-section" id="ulug-tiers">
          <div class="ulug-section-head">
            <div>
              <div class="ulug-section-kicker">Müfredat Standardı</div>
              <h2 class="ulug-section-title">7 Kademeli Öğrenme Protokolü (00–06)</h2>
            </div>
            <a
              class="ulug-inline-link internal"
              href={resolveRelative(slug, "00-Baslangic/ulug-mimarisi" as SimpleSlug)}
            >
              Mimari Doküman →
            </a>
          </div>

          <div class="ulug-tier-tabs" role="tablist" aria-label="Akademik kademeler">
            {tiers.map((t, idx) => (
              <button
                type="button"
                role="tab"
                class={`ulug-tier-tab${idx === 0 ? " is-active" : ""}`}
                data-ulug-tier-tab={t.code}
                aria-selected={idx === 0 ? "true" : "false"}
              >
                <span class="ulug-tier-tab-code">KADEME {t.code}</span>
                <span class="ulug-tier-tab-name">{t.label}</span>
              </button>
            ))}
          </div>

          {tiers.map((t, idx) => (
            <div
              class={`ulug-tier-panel${idx === 0 ? " is-active" : ""}`}
              role="tabpanel"
              data-ulug-tier-panel={t.code}
              hidden={idx !== 0}
            >
              <div class="ulug-tier-panel-head">
                <div>
                  <span class="ulug-code-badge">KADEME {t.code} · {t.module_count} MODÜL</span>
                  <h3 class="ulug-pillar-title">{t.label}</h3>
                  <p class="ulug-pillar-desc">{t.summary}</p>
                  <p class="ulug-pillar-desc">
                    <strong>Çıktı Hedefi:</strong> {t.outcome}
                  </p>
                </div>
                <a
                  class="ulug-btn ulug-btn-secondary internal"
                  href={resolveRelative(slug, t.tag_slug as SimpleSlug)}
                >
                  Tüm Kademe {t.code} İçerikleri →
                </a>
              </div>

              {t.samples.length > 0 && (
                <div class="ulug-tier-samples">
                  {t.samples.map((s) => (
                    <a
                      class="ulug-sample-link internal"
                      href={resolveRelative(slug, s.slug as SimpleSlug)}
                    >
                      <strong>{s.title}</strong>
                      <span class="ulug-sample-meta">
                        {s.dept} · ~{s.read_min} dk
                      </span>
                    </a>
                  ))}
                </div>
              )}
            </div>
          ))}
        </section>

        {/* 6. 6 Polymath Tracks (Starlight Bespoke Artwork Grid) */}
        <section class="ulug-section" id="ulug-tracks">
          <div class="ulug-section-head">
            <div>
              <div class="ulug-section-kicker">Disiplinlerarası Haritalar</div>
              <h2 class="ulug-section-title">{stats.tracks} Polimatik Öğrenme Rotası</h2>
            </div>
            <a
              class="ulug-inline-link internal"
              href={resolveRelative(slug, "06-Polimatik-Rotalar/index" as SimpleSlug)}
            >
              Rota İndeksi →
            </a>
          </div>

          <div class="ulug-tracks-grid">
            {tracks.map((tr) => (
              <a
                class="ulug-track-card internal"
                href={resolveRelative(slug, tr.slug as SimpleSlug)}
              >
                <img
                  class="ulug-track-img"
                  src={assetSrc(slug, tr.banner)}
                  alt={tr.banner_alt}
                  loading="lazy"
                />
                <div class="ulug-track-body">
                  <div class="ulug-pillar-top">
                    <span class="ulug-code-badge">{tr.code}</span>
                    <span class="ulug-pillar-stat-line">{tr.stop_count} durak</span>
                  </div>
                  <h3 class="ulug-track-title">{tr.title}</h3>
                  <p class="ulug-track-sub">{tr.subtitle}</p>
                  <div class="ulug-pillar-tags">
                    {tr.stops.slice(0, 3).map((stop) => (
                      <span class="ulug-mini-chip">{stop}</span>
                    ))}
                  </div>
                </div>
              </a>
            ))}
          </div>
        </section>

        {/* 7. Amiral Showcase & 5 Code Labs Split */}
        <section class="ulug-section" id="ulug-labs">
          <div class="ulug-spotlight-grid">
            <article class="ulug-spotlight-card">
              <img
                class="ulug-spotlight-img"
                src={assetSrc(slug, "ulug_samarkand_banner.png")}
                alt="ULUĞ Semerkant Rasathanesi Amiral Bölümler"
                loading="lazy"
              />
              <div class="ulug-spotlight-body">
                <div>
                  <span class="ulug-code-badge">TAM KAPSAM · {stats.flagships} BÖLÜM</span>
                  <h3 class="ulug-pillar-title">Amiral Bölümler (7/7 Protokol)</h3>
                  <p class="ulug-pillar-desc">
                    00’dan 06’ya kadar tüm akademik kademelerde eksiksiz ders modülleri ve teknik monograflar içeren bayrak gemisi bölümler.
                  </p>
                </div>
                <div class="ulug-hero-actions">
                  <a
                    class="ulug-btn ulug-btn-primary internal"
                    href={resolveRelative(slug, "tags/amiral-bolum" as SimpleSlug)}
                  >
                    26 Amiral Bölümü Aç
                  </a>
                  <a
                    class="ulug-btn ulug-btn-ghost internal"
                    href={resolveRelative(slug, "00-Baslangic/ulug-mimarisi" as SimpleSlug)}
                  >
                    Mimari Standart
                  </a>
                </div>
              </div>
            </article>

            <article class="ulug-spotlight-card">
              <img
                class="ulug-spotlight-img"
                src={assetSrc(slug, "ulug_code_lab.png")}
                alt="ULUĞ Python, Bash ve SQL Kod Laboratuvarları"
                loading="lazy"
              />
              <div class="ulug-spotlight-body">
                <div>
                  <span class="ulug-code-badge">{stats.labs} KOD LABORATUVARI</span>
                  <h3 class="ulug-pillar-title">Uygulamalı Laboratuvarlar (Python · Bash · SQL)</h3>
                </div>
                <div class="ulug-lab-list">
                  {labs.map((lab) => (
                    <a
                      class="ulug-lab-row internal"
                      href={resolveRelative(slug, lab.slug as SimpleSlug)}
                    >
                      <span>{lab.title}</span>
                      <span class="ulug-code-badge">
                        {lab.lang} ({lab.file_count})
                      </span>
                    </a>
                  ))}
                </div>
              </div>
            </article>
          </div>
        </section>

        {/* 8. 12 Featured Research Monographs + 12 Extra Guides */}
        <section class="ulug-section" id="ulug-monographs">
          <div class="ulug-section-head">
            <div>
              <div class="ulug-section-kicker">Sınır Literatürü</div>
              <h2 class="ulug-section-title">Öne Çıkan 12 Araştırma Monografı</h2>
            </div>
            <a
              class="ulug-inline-link internal"
              href={resolveRelative(slug, "tags/arastirma-monografi" as SimpleSlug)}
            >
              Tüm {stats.monographs} Monograf →
            </a>
          </div>

          <div class="ulug-mono-grid">
            {featured_monographs.map((m) => (
              <a
                class="ulug-mono-card internal"
                href={resolveRelative(slug, m.slug as SimpleSlug)}
              >
                <div class="ulug-pillar-top">
                  <span class="ulug-code-badge">{m.id}</span>
                  <span class="ulug-sample-meta">~{m.read_min} dk</span>
                </div>
                <div class="ulug-mono-title">{m.title}</div>
                <div class="ulug-sample-meta">{m.dept}</div>
              </a>
            ))}
          </div>

          <details class="ulug-extras-details">
            <summary>
              {stats.extra_docs} Ek Alan Rehberi (Mimarlık Stüdyo, AI Hukuku, İktisat &amp; Biyoloji)
            </summary>
            <div class="ulug-extras-list">
              {extra_docs.map((ex) => (
                <a
                  class="ulug-dept-chip internal"
                  href={resolveRelative(slug, ex.slug as SimpleSlug)}
                >
                  <span>{ex.title}</span>
                </a>
              ))}
            </div>
          </details>
        </section>

        {/* 9. 16 Mental Models & Pantheon Quotes */}
        <section class="ulug-section" id="ulug-models">
          <div class="ulug-section-head">
            <div>
              <div class="ulug-section-kicker">Epistemolojik Çerçeve</div>
              <h2 class="ulug-section-title">
                {stats.mental_models} Zihinsel Model &amp; Düşünürler Panteonu
              </h2>
            </div>
            <div class="ulug-hero-actions">
              <button
                type="button"
                class="ulug-filter-btn"
                data-ulug-models-toggle=""
                aria-expanded="false"
              >
                16 Modelin Tümünü Göster
              </button>
              <a
                class="ulug-inline-link internal"
                href={resolveRelative(slug, "00-Baslangic/16-zihinsel-model" as SimpleSlug)}
              >
                Tam Liste →
              </a>
            </div>
          </div>

          <div class="ulug-models-grid" data-ulug-models-grid="">
            {mental_models.map((mm) => (
              <a
                class="ulug-model-card internal"
                href={resolveRelative(slug, mm.slug as SimpleSlug)}
              >
                <div class="ulug-pillar-top">
                  <span class="ulug-code-badge">{mm.code}</span>
                  <span class="ulug-sample-meta">{mm.thinker}</span>
                </div>
                <strong>{mm.name}</strong>
                <span class="ulug-pillar-desc">{mm.desc}</span>
              </a>
            ))}
          </div>

          <div class="ulug-quotes-grid">
            {quotes.map((q) => (
              <figure class="ulug-quote-card">
                <blockquote>“{q.quote}”</blockquote>
                <figcaption>— {q.author}</figcaption>
              </figure>
            ))}
          </div>
        </section>
      </div>
    )
  }

  UlugHomeHero.css = style
  UlugHomeHero.afterDOMLoaded = script
  return UlugHomeHero
}) satisfies QuartzComponentConstructor
