import Link from "next/link";

import { fetchBackendHealth } from "@/lib/api";
import { navigationItems } from "@/lib/navigation";

const platformSurfaces = [
  {
    title: "Web shell",
    detail: "App Router layout with dedicated product surfaces for login, upload, import, browse, and ask.",
  },
  {
    title: "Backend API",
    detail: "FastAPI routes for health, auth, document intake, and query placeholders.",
  },
  {
    title: "Worker lane",
    detail: "Dedicated RQ worker process wired to Redis for background jobs.",
  },
];

function toneClass(value: string) {
  if (value === "online" || value === "configured" || value === "ok") {
    return "tone-online";
  }

  if (value === "degraded") {
    return "tone-degraded";
  }

  return "tone-offline";
}

export default async function HomePage() {
  const health = await fetchBackendHealth();

  return (
    <main className="page">
      <section className="hero">
        <span className="eyebrow">Monorepo scaffold</span>
        <h1>Build ingestion, retrieval, and cited answers from one repo.</h1>
        <p>
          This foundation establishes the service boundaries, local infrastructure, and interface surfaces from the
          project brief so the actual AI pipeline can be layered in without repo churn.
        </p>
      </section>

      <section className="card-grid">
        <article className="card">
          <h2>Backend connectivity</h2>
          <p>The overview page pings the API health endpoint so the frontend has a concrete local integration target.</p>
          <div className="metric-list">
            <div className="metric-row">
              <span className="metric-label">service</span>
              <span className={`metric-value ${toneClass(health.status)}`}>{health.status}</span>
            </div>
            <div className="metric-row">
              <span className="metric-label">database</span>
              <span className={`metric-value ${toneClass(health.database)}`}>{health.database}</span>
            </div>
            <div className="metric-row">
              <span className="metric-label">redis</span>
              <span className={`metric-value ${toneClass(health.redis)}`}>{health.redis}</span>
            </div>
            <div className="metric-row">
              <span className="metric-label">object storage</span>
              <span className={`metric-value ${toneClass(health.objectStorage)}`}>{health.objectStorage}</span>
            </div>
          </div>
        </article>

        <article className="card">
          <h2>Core surfaces</h2>
          <p>Each area already exists as a route or runtime so feature work can stay narrow and incremental.</p>
          <div className="route-list">
            {platformSurfaces.map((surface) => (
              <div key={surface.title} className="route-item">
                <div>
                  <div className="route-label">{surface.title}</div>
                  <div className="nav-description">{surface.detail}</div>
                </div>
              </div>
            ))}
          </div>
        </article>
      </section>

      <section className="card">
        <h2>Product routes</h2>
        <p>The web shell ships with the same user-facing surfaces described in the setup plan.</p>
        <div className="route-list">
          {navigationItems
            .filter((item) => item.href !== "/")
            .map((item) => (
              <Link key={item.href} href={item.href} className="route-item">
                <span className="route-label">{item.label}</span>
                <span className="route-tag">{item.href}</span>
              </Link>
            ))}
        </div>
      </section>
    </main>
  );
}
