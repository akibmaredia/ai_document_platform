import { PlaceholderPage } from "@/components/placeholder-page";

export default function ImportPage() {
  return (
    <PlaceholderPage
      eyebrow="Remote sources"
      title="Import from external URLs"
      description="This route is intended for pull-based imports, provenance metadata, and retry-safe remote fetch workflows."
      checklist={[
        "send source URL requests to /documents/import",
        "capture import source metadata and titles",
        "track asynchronous job state in the UI",
      ]}
      primaryAction={{ href: "/", label: "Back to overview" }}
      secondaryAction={{ href: "/ask", label: "See query surface" }}
    />
  );
}
