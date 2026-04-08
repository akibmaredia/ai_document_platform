import { PlaceholderPage } from "@/components/placeholder-page";

export default function UploadPage() {
  return (
    <PlaceholderPage
      eyebrow="Manual intake"
      title="Upload raw documents"
      description="Use this screen for drag-and-drop uploads, validation feedback, and file-to-document provenance tracking."
      checklist={[
        "POST multipart payloads to /documents/upload",
        "show upload progress and parsing states",
        "surface object storage and ingestion job status",
      ]}
      primaryAction={{ href: "/", label: "View platform status" }}
      secondaryAction={{ href: "/import", label: "Configure external import" }}
    />
  );
}
