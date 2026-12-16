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

    const leadQuote = quotes[0]
    const secondaryQuotes = quotes.slice(1, 4)

    return (
      <div class="ulug-home-shell" data-ulug-home="">
        {/* 1. Cinematic Observatory Hero */}
        <section class="ulug-hero" aria-label="ULUĞ Açık Bilim Gözlemevi">
          <svg
            class="ulug-astrolabe-bg"
            viewBox="0 0 240 240"
            fill="none"
            aria-hidden="true"
          >
            <circle cx="120" cy="120" r="110" stroke="currentColor" stroke-width="1" stroke-dasharray="4 6" />
            <circle cx="120" cy="120" r="82" stroke="currentColor" stroke-width="1" />
            <ellipse cx="120" cy="120" rx="108" ry="44" transform="rotate(-24 120 120)" stroke="currentColor" stroke-width="1" />
            <ellipse cx="120" cy="120" rx="108" ry="44" transform="rotate(24 120 120)" stroke="currentColor" stroke-width="1" />
            <line x1="10" y1="120" x2="230" y2="120" stroke="currentColor" stroke-width="0.8" />
            <line x1="120" y1="10" x2="120" y2="230" stroke="currentColor" stroke-width="0.8" />
          </svg>

          <div class="ulug-hero-copy">
            <span class="ulug-pill">
              <span class="ulug-pill-dot" aria-hidden="true" />
              <span>UAOS v5.5 · SEMERKANT RASATHANESİ AÇIK BİLİM AĞI</span>
            </span>

            <h1 class="ulug-hero-title">
              İnsanlık bilgisinin{" "}
              <span class="ulug-hero-italic">evrensel atlası.</span>
            </h1>

            <p class="ulug-hero-lead">
              <strong>{stats.pillars} üst bilim alanı</strong>,{" "}
              <strong>{stats.faculties} tematik fakülte</strong> ve{" "}
              <strong>{stats.disciplines} akademik disiplini</strong> standart{" "}
              <code>00–06</code> müfredat protokolü ve çift yönlü{" "}
              <strong>Bilgi Grafiği</strong> içinde birleştiren açık bilim gözlemevi.
            </p>

            {/* Quick-Jump Command Bar */}
            <div class="ulug-jump-box">
              <div class="ulug-jump-input-wrap">
                <svg
                  class="ulug-jump-icon"
                  viewBox="0 0 24 24"
                  width="16"
                  height="16"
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
                  class="ulug-jump-input"
                  data-ulug-hero-jump=""
                  placeholder="Bölüm, fakülte, rota veya kod lab ara (örn: kuantum, astrofizik, SQL)..."
                  aria-label="Hızlı bölüm ve içerik atlama çubuğu"
                />
                <kbd class="ulug-jump-kbd">ENTER</kbd>
              </div>
              <div class="ulug-jump-results" data-ulug-hero-results="" hidden />
            </div>

            <div class="ulug-hero-actions">
              <a class="ulug-btn ulug-btn-primary" href="#ulug-catalog">
                <span>{stats.disciplines} Bölümü İncele</span>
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
                <span>Tam Metin Ara (Ctrl K)</span>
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

        {/* 2. 6-Column Archival Telemetry Ledger */}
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

        {/* 3. Asymmetric 5 Academic Pillars Bento (`2 + 3`) */}
        <section class="ulug-section" id="ulug-pillars">
          <div class="ulug-section-head">
            <div>
              <div class="ulug-section-kicker">Bilim Taksonomisi</div>
              <h2 class="ulug-section-title">5 Üst Bilim Alanı</h2>
            </div>
            <p class="ulug-section-sub">
              Beş makro çatı altında gruplanmış {stats.faculties} fakülteden dilediğinizi kataloğa sabitleyin.
            </p>
          </div>

          <div class="ulug-pillars-bento">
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
                  <span class="ulug-mini-chip">{p.flagship_count} Amiral (7/7)</span>
                  <span class="ulug-mini-chip">{p.module_count} Ders Modülü</span>
                  <span class="ulug-mini-chip">{p.monograph_count} Monograf</span>
                </div>

                <div class="ulug-pillar-foot">
                  <button
                    type="button"
                    class="ulug-inline-btn"
                    data-ulug-select-pillar={p.id}
                  >
                    Katalogda İncele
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

        {/* 4. Master-Detail Observatory Catalog (`21 Faculties & 374 Depts`) */}
        <section class="ulug-section" id="ulug-catalog">
          <div class="ulug-section-head">
            <div>
              <div class="ulug-section-kicker">İnteraktif Gözlemevi Kataloğu</div>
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
                  placeholder="Tüm 374 bölümde anında süz (örn: yapay zeka, kuantum, anayasa, genetik)..."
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

          <div class="ulug-cat-shell" data-ulug-catalog-shell="">
            <div class="ulug-cat-rail-col">
              <select
                class="ulug-mobile-fac-select"
                data-ulug-mobile-select=""
                aria-label="Fakülte seçin"
              >
                {faculties.map((f) => (
                  <option value={f.key}>
                    {f.title} ({f.dept_count} Bölüm)
                  </option>
                ))}
              </select>

              <div class="ulug-cat-rail" role="tablist" aria-label="Fakülte Listesi">
                {faculties.map((f, idx) => (
                  <button
                    type="button"
                    role="tab"
                    class={`ulug-rail-btn${idx === 0 ? " is-active" : ""}`}
                    data-ulug-rail-btn={f.key}
                    data-pillar={f.pillar_id}
                    data-flagships={String(f.flagship_count)}
                    aria-selected={idx === 0 ? "true" : "false"}
                  >
                    <span class="ulug-rail-name">{f.title}</span>
                    <span class="ulug-rail-meta">
                      {f.dept_count} Bölüm · {f.flagship_count} Amiral · {f.module_count} Modül
                    </span>
                  </button>
                ))}
              </div>
            </div>

            <div class="ulug-cat-stage">
              {faculties.map((f, idx) => (
                <article
                  class="ulug-stage-panel"
                  data-ulug-faculty={f.key}
                  data-pillar={f.pillar_id}
                  data-pillar-title={f.pillar_title}
                  data-faculty-title={f.title}
                  data-search={f.search}
                  hidden={idx !== 0}
                >
                  <div class="ulug-stage-head">
                    <div>
                      <span class="ulug-code-badge">{f.pillar_title}</span>
                      <h3>
                        <a
                          class="ulug-stage-title-link internal"
                          href={resolveRelative(slug, f.slug as SimpleSlug)}
                        >
                          {f.title} →
                        </a>
                      </h3>
                      <p class="ulug-pillar-desc">{f.summary}</p>
                    </div>

                    <div class="ulug-stage-links">
                      {f.mod_index_slug && (
                        <a
                          class="ulug-btn ulug-btn-secondary internal"
                          href={resolveRelative(slug, f.mod_index_slug as SimpleSlug)}
                        >
                          {f.module_count} Ders Modülü
                        </a>
                      )}
                      {f.mono_index_slug && (
                        <a
                          class="ulug-btn ulug-btn-ghost internal"
                          href={resolveRelative(slug, f.mono_index_slug as SimpleSlug)}
                        >
                          {f.monograph_count} Monograf
                        </a>
                      )}
                    </div>
                  </div>

                  <div class="ulug-stage-dept-grid">
                    {f.disciplines.map((d) => (
                      <a
                        class={`ulug-dept-card internal${d.flagship ? " is-flagship" : ""}`}
                        href={resolveRelative(slug, d.slug as SimpleSlug)}
                        data-ulug-dept=""
                        data-search={d.search}
                        data-flagship={d.flagship ? "1" : "0"}
                      >
                        <div class="ulug-dept-card-top">
                          <span class="ulug-dept-card-name" data-ulug-dept-name="">
                            {d.name}
                          </span>
                          {d.flagship && <span class="ulug-flag-tag">7/7 AMİRAL</span>}
                        </div>
                        <span class="ulug-dept-card-meta">
                          {d.tier_count}/7 Kademe · {d.modules} Modül · {d.monographs} Monograf
                        </span>
                      </a>
                    ))}
                  </div>
                </article>
              ))}

              <div class="ulug-empty-state" data-ulug-empty="" hidden>
                <p>Seçili arama ve filtre kriterlerine uyan bölüm bulunamadı.</p>
                <button type="button" class="ulug-filter-btn" data-ulug-reset-filters="">
                  Filtreleri Sıfırla
                </button>
              </div>
            </div>
          </div>
        </section>

        {/* 5. 6 Polymath Tracks Visual Gallery */}
        <section class="ulug-section" id="ulug-tracks">
          <div class="ulug-section-head">
            <div>
              <div class="ulug-section-kicker">Disiplinlerarası Sentez Haritaları</div>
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
                data-ulug-track-item=""
              >
                <div class="ulug-track-media">
                  <img
                    class="ulug-track-img"
                    src={assetSrc(slug, tr.banner)}
                    alt={tr.banner_alt}
                    loading="lazy"
                  />
                  <div class="ulug-track-scrim">
                    <span>{tr.code}</span>
                    <span>{tr.stop_count} DİSİPLİN DURAĞI</span>
                  </div>
                </div>
                <div class="ulug-track-body">
                  <h3 class="ulug-track-title">{tr.title}</h3>
                  <p class="ulug-track-sub">{tr.subtitle}</p>
                  <div class="ulug-track-stops">{tr.stops.slice(0, 3).join(" → ")}</div>
                </div>
              </a>
            ))}
          </div>
        </section>

        {/* 6. Interactive 7-Tier Learning Timeline (00-06) */}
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
              Mimari Protokol →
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
                  Tüm Kademe {t.code} Arşivi →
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

        {/* 7. Dual Feature: Research Monographs & Code Labs */}
        <section class="ulug-section" id="ulug-labs">
          <div class="ulug-dual-grid">
            <article class="ulug-feature-card">
              <img
                class="ulug-feature-img"
                src={assetSrc(slug, "uaos_research_library.png")}
                alt="ULUĞ Araştırma Kütüphanesi ve Sınır Monografları"
                loading="lazy"
              />
              <div class="ulug-feature-body">
                <div class="ulug-pillar-top">
                  <span class="ulug-code-badge">{stats.monographs} MONOGRAF</span>
                  <button
                    type="button"
                    class="ulug-inline-btn"
                    data-ulug-monos-toggle=""
                    aria-expanded="false"
                  >
                    12 Monografın Tümünü Göster
                  </button>
                </div>

                <div>
                  <h3 class="ulug-pillar-title">Araştırma Kütüphanesi</h3>
                  <p class="ulug-pillar-desc">
                    Farklı fakültelerden seçilmiş ileri seviye araştırma monografları ve açık bilim incelemeleri.
                  </p>
                </div>

                <div class="ulug-monos-grid" data-ulug-monos-grid="">
                  {featured_monographs.map((m) => (
                    <a
                      class="ulug-mono-card internal"
                      href={resolveRelative(slug, m.slug as SimpleSlug)}
                      data-ulug-mono-item=""
                    >
                      <div class="ulug-pillar-top">
                        <span class="ulug-code-badge">{m.id}</span>
                        <span class="ulug-sample-meta">~{m.read_min} dk</span>
                      </div>
                      <span class="ulug-mono-title">{m.title}</span>
                      <span class="ulug-sample-meta ulug-mono-dept">{m.dept}</span>
                    </a>
                  ))}
                </div>

                <div class="ulug-pillar-foot">
                  <a
                    class="ulug-inline-link internal"
                    href={resolveRelative(slug, "tags/arastirma-monografi" as SimpleSlug)}
                  >
                    Tüm {stats.monographs} Monografı Aç →
                  </a>
                </div>
              </div>
            </article>

            <article class="ulug-feature-card">
              <img
                class="ulug-feature-img"
                src={assetSrc(slug, "ulug_code_lab.png")}
                alt="ULUĞ Python, Bash ve SQL Kod Laboratuvarları"
                loading="lazy"
              />
              <div class="ulug-feature-body">
                <div class="ulug-pillar-top">
                  <span class="ulug-code-badge">{stats.labs} LABORATUVAR · {stats.extra_docs} EK REHBER</span>
                  <a
                    class="ulug-inline-link internal"
                    href={resolveRelative(slug, "07-Kod-Laboratuvarlari/index" as SimpleSlug)}
                  >
                    Laboratuvar İndeksi →
                  </a>
                </div>

                <div>
                  <h3 class="ulug-pillar-title">Kod Laboratuvarları &amp; Ek Alan Rehberleri</h3>
                  <p class="ulug-pillar-desc">
                    Doğrudan okunabilir Python, Bash ve SQL kaynak dosyaları ile stüdyo rehberleri.
                  </p>
                </div>

                <div class="ulug-lab-list">
                  {labs.map((lab) => (
                    <a
                      class="ulug-lab-row internal"
                      href={resolveRelative(slug, lab.slug as SimpleSlug)}
                      data-ulug-lab-item=""
                    >
                      <div>
                        <span class="ulug-lab-title">{lab.title}</span>
                        <span class="ulug-lab-meta">{lab.dept}</span>
                      </div>
                      <span class="ulug-code-badge">
                        {lab.lang} · {lab.file_count} dosya
                      </span>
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
                        class="ulug-extra-chip internal"
                        href={resolveRelative(slug, ex.slug as SimpleSlug)}
                      >
                        {ex.title}
                      </a>
                    ))}
                  </div>
                </details>
              </div>
            </article>
          </div>
        </section>

        {/* 8. Atmospheric Semerkant Rasathanesi Manifesto & 16 Mental Models */}
        <section class="ulug-manifesto-band" id="ulug-models" aria-label="Semerkant Rasathanesi ve Zihinsel Modeller">
          <img
            class="ulug-manifesto-bg"
            src={assetSrc(slug, "ulug_samarkand_banner.png")}
            alt=""
            loading="lazy"
          />
          <div class="ulug-manifesto-inner">
            {leadQuote && (
              <div>
                <blockquote class="ulug-manifesto-quote">“{leadQuote.quote}”</blockquote>
                <div class="ulug-manifesto-author">— {leadQuote.author}</div>
              </div>
            )}

            <div class="ulug-section-head">
              <div>
                <div class="ulug-section-kicker">Epistemolojik Araç Seti</div>
                <h2 class="ulug-section-title">{stats.mental_models} Zihinsel Model &amp; Düşünürler Panteonu</h2>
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
                  Tam Rehber →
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
              {secondaryQuotes.map((q) => (
                <figure class="ulug-quote-card">
                  <blockquote>“{q.quote}”</blockquote>
                  <figcaption>— {q.author}</figcaption>
                </figure>
              ))}
            </div>
          </div>
        </section>
      </div>
    )
  }

  UlugHomeHero.css = style
  UlugHomeHero.afterDOMLoaded = script
  return UlugHomeHero
}) satisfies QuartzComponentConstructor
