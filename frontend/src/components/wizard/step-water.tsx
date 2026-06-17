"use client";

import { useEffect, useState } from "react";
import { Card, CardHeader, CardTitle, CardDescription } from "@/components/ui/card";
import { useWizard } from "@/lib/wizard-context";
import { useLanguage } from "@/lib/language-context";
import { t } from "@/lib/i18n";
import { api } from "@/lib/api";
import { Droplets } from "lucide-react";
import { cn } from "@/lib/utils";

const WATER_ICONS: Record<string, string> = {
  canal: "🏞️",
  tubewell: "🔧",
  rainfed: "🌧️",
  drip: "💧",
  sprinkler: "🚿",
};

export function StepWater() {
  const { data, updateData } = useWizard();
  const { lang } = useLanguage();
  const [sources, setSources] = useState<Record<string, { label: string }>>({});

  useEffect(() => {
    api.getWaterSources().then(setSources).catch(console.error);
  }, []);

  const defaultSources: Record<string, { label: string }> = {
    canal: { label: "Canal Irrigation" },
    tubewell: { label: "Tube Well" },
    rainfed: { label: "Rain-fed" },
    drip: { label: "Drip Irrigation" },
  };
  const sourceMap = Object.keys(sources).length ? sources : defaultSources;
  const items = Object.entries(sourceMap);

  return (
    <Card>
      <CardHeader>
        <div className="flex items-center gap-3">
          <div className="w-12 h-12 bg-blue-100 rounded-xl flex items-center justify-center">
            <Droplets className="w-6 h-6 text-blue-600" />
          </div>
          <div>
            <CardTitle>{t(lang, "water")}</CardTitle>
            <CardDescription>{t(lang, "waterDesc")}</CardDescription>
          </div>
        </div>
      </CardHeader>

      <div className="grid grid-cols-1 sm:grid-cols-2 gap-3">
        {items.map(([key, val]) => (
          <button
            key={key}
            onClick={() => updateData({ water_source: key })}
            className={cn(
              "flex items-center gap-4 p-4 rounded-xl border-2 transition-all text-left",
              data.water_source === key
                ? "border-primary-600 bg-primary-50"
                : "border-gray-200 hover:border-primary-300"
            )}
          >
            <span className="text-3xl">{WATER_ICONS[key] || "💧"}</span>
            <span className="font-medium text-gray-800">{val.label}</span>
          </button>
        ))}
      </div>
    </Card>
  );
}
