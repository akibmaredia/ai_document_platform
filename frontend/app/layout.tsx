import type { Metadata } from "next";
import Link from "next/link";
import { IBM_Plex_Mono, Space_Grotesk } from "next/font/google";
import type { ReactNode } from "react";

import { navigationItems } from "@/lib/navigation";

import "./globals.css";

const spaceGrotesk = Space_Grotesk({
  subsets: ["latin"],
  variable: "--font-space-grotesk",
});

const ibmPlexMono = IBM_Plex_Mono({
  subsets: ["latin"],
  weight: ["400", "500"],
  variable: "--font-ibm-plex-mono",
});

export const metadata: Metadata = {
  title: "AI Document Platform",
  description: "Foundation scaffold for ingestion, retrieval, and citation-grounded answers.",
};

export default function RootLayout({ children }: Readonly<{ children: ReactNode }>) {
  return (
    <html lang="en">
      <body className={`${spaceGrotesk.variable} ${ibmPlexMono.variable}`}>
        <div className="site-shell">
          <header className="site-header">
            <div className="brand">
              <div className="brand-mark">
                <span className="brand-dot" aria-hidden="true" />
                <div className="brand-text">
                  <span className="brand-title">AI Document Platform</span>
                  <span className="brand-subtitle">Next.js shell over a FastAPI + worker backbone</span>
                </div>
              </div>
              <div className="status-chip">phase 1 foundation</div>
            </div>
            <nav className="nav-grid" aria-label="Primary">
              {navigationItems.map((item) => (
                <Link key={item.href} href={item.href} className="nav-card">
                  <div className="nav-label">{item.label}</div>
                  <div className="nav-description">{item.description}</div>
                </Link>
              ))}
            </nav>
          </header>
          {children}
        </div>
      </body>
    </html>
  );
}
