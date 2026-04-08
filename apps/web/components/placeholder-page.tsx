import Link from "next/link";

type PlaceholderPageProps = {
  eyebrow: string;
  title: string;
  description: string;
  checklist: string[];
  primaryAction: {
    href: string;
    label: string;
  };
  secondaryAction: {
    href: string;
    label: string;
  };
};

export function PlaceholderPage({
  eyebrow,
  title,
  description,
  checklist,
  primaryAction,
  secondaryAction,
}: PlaceholderPageProps) {
  return (
    <main className="page">
      <section className="placeholder-panel">
        <span className="eyebrow">{eyebrow}</span>
        <h1>{title}</h1>
        <p>{description}</p>

        <div className="check-list">
          {checklist.map((item) => (
            <div key={item} className="check-item">
              <strong>{item}</strong>
              <span>planned</span>
            </div>
          ))}
        </div>

        <div className="placeholder-actions">
          <Link href={primaryAction.href} className="button button-primary">
            {primaryAction.label}
          </Link>
          <Link href={secondaryAction.href} className="button button-secondary">
            {secondaryAction.label}
          </Link>
        </div>
      </section>
    </main>
  );
}
