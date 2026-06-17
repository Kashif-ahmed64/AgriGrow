import type { Metadata, Viewport } from "next";
import "./globals.css";
import { Header } from "@/components/layout/header";
import { LanguageProvider } from "@/lib/language-context";
import { WizardProvider } from "@/lib/wizard-context";
import { ErrorBoundary } from "@/components/ui/error-boundary";

export const metadata: Metadata = {
  title: "AgriGrow — AI Crop Intelligence for Pakistan",
  description: "Free, open-source crop recommendation platform for farmers. No signup required.",
  keywords: ["agriculture", "Pakistan", "crop recommendation", "farming", "AI"],
  manifest: "/manifest.json",
  appleWebApp: { capable: true, title: "AgriGrow" },
};

export const viewport: Viewport = {
  themeColor: "#16a34a",
  width: "device-width",
  initialScale: 1,
  maximumScale: 5,
};

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="en">
      <head>
        <link rel="icon" href="/icon.svg" type="image/svg+xml" />
      </head>
      <body>
        <LanguageProvider>
          <WizardProvider>
            <ErrorBoundary>
              <Header />
              <main className="min-h-[calc(100vh-8rem)]">{children}</main>
              <footer className="border-t border-gray-100 py-6 text-center text-sm text-gray-400">
                AgriGrow — Open Source MIT License — No data stored — Built for Pakistan farmers
              </footer>
            </ErrorBoundary>
          </WizardProvider>
        </LanguageProvider>
      </body>
    </html>
  );
}
