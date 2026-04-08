import { PlaceholderPage } from "@/components/placeholder-page";

export default function AskPage() {
  return (
    <PlaceholderPage
      eyebrow="Grounded QA"
      title="Ask questions across indexed documents"
      description="This route is ready for question submission, streamed answers, and citation-aware result rendering."
      checklist={[
        "submit questions to POST /query",
        "render answer status, confidence, and citations",
        "show which document set was queried",
      ]}
      primaryAction={{ href: "/", label: "View platform overview" }}
      secondaryAction={{ href: "/documents", label: "Choose documents" }}
    />
  );
}
