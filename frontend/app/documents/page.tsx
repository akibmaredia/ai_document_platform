import { PlaceholderPage } from "@/components/placeholder-page";

export default function DocumentsPage() {
  return (
    <PlaceholderPage
      eyebrow="Document browser"
      title="Inspect the corpus and ingestion status"
      description="Use this route for document search, filters, processing states, and document-level permissions."
      checklist={[
        "load document summaries from GET /documents",
        "add filters for source type and processing state",
        "link each document to chunk and citation details",
      ]}
      primaryAction={{ href: "/", label: "Back to overview" }}
      secondaryAction={{ href: "/upload", label: "Upload a file" }}
    />
  );
}
