import { PlaceholderPage } from "@/components/placeholder-page";

export default function LoginPage() {
  return (
    <PlaceholderPage
      eyebrow="Auth surface"
      title="Login and session management"
      description="Reserve this route for real authentication flows, session bootstrapping, and role-aware access gates."
      checklist={[
        "wire form submission to POST /auth/login",
        "persist bearer or session credentials",
        "add route protection for app surfaces",
      ]}
      primaryAction={{ href: "/", label: "Back to overview" }}
      secondaryAction={{ href: "/documents", label: "Preview document area" }}
    />
  );
}
