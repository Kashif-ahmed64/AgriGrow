"use client";

import Link from "next/link";
import { usePathname } from "next/navigation";
import { Sprout, BarChart3, MessageCircle, Home, Globe, Calendar } from "lucide-react";
import { cn } from "@/lib/utils";
import { useLanguage } from "@/lib/language-context";
import { t, Lang } from "@/lib/i18n";

export function Header() {
  const pathname = usePathname();
  const { lang, setLang } = useLanguage();

  const nav = [
    { href: "/", icon: Home, label: "home" },
    { href: "/analyze", icon: Sprout, label: "analyze" },
    { href: "/calendar", icon: Calendar, label: "calendar" },
    { href: "/prices", icon: BarChart3, label: "prices" },
    { href: "/assistant", icon: MessageCircle, label: "chat" },
  ];

  return (
    <header className="sticky top-0 z-50 bg-white/90 backdrop-blur-md border-b border-gray-100">
      <div className="max-w-6xl mx-auto px-4 h-16 flex items-center justify-between">
        <Link href="/" className="flex items-center gap-2">
          <div className="w-9 h-9 bg-primary-600 rounded-xl flex items-center justify-center">
            <Sprout className="w-5 h-5 text-white" />
          </div>
          <span className="font-bold text-lg text-primary-800">{t(lang, "appName")}</span>
        </Link>

        <nav className="hidden md:flex items-center gap-1">
          {nav.map(({ href, icon: Icon, label }) => (
            <Link
              key={href}
              href={href}
              className={cn(
                "flex items-center gap-2 px-4 py-2 rounded-lg text-sm font-medium transition-colors",
                pathname === href
                  ? "bg-primary-50 text-primary-700"
                  : "text-gray-600 hover:bg-gray-50"
              )}
            >
              <Icon className="w-4 h-4" />
              {t(lang, label)}
            </Link>
          ))}
        </nav>

        <div className="flex items-center gap-2">
          <Globe className="w-4 h-4 text-gray-400" />
          {(["en", "ur", "sd"] as Lang[]).map((l) => (
            <button
              key={l}
              onClick={() => setLang(l)}
              className={cn(
                "px-2 py-1 rounded text-xs font-medium uppercase transition-colors",
                lang === l ? "bg-primary-600 text-white" : "text-gray-500 hover:bg-gray-100"
              )}
            >
              {l}
            </button>
          ))}
        </div>
      </div>

      <nav className="md:hidden flex border-t border-gray-100">
        {nav.map(({ href, icon: Icon, label }) => (
          <Link
            key={href}
            href={href}
            className={cn(
              "flex-1 flex flex-col items-center py-2 text-xs",
              pathname === href ? "text-primary-600" : "text-gray-500"
            )}
          >
            <Icon className="w-5 h-5 mb-0.5" />
            {t(lang, label)}
          </Link>
        ))}
      </nav>
    </header>
  );
}
