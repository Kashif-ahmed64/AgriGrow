"use client";

import { Card, CardHeader, CardTitle, CardDescription } from "@/components/ui/card";
import { Input } from "@/components/ui/input";
import { useWizard } from "@/lib/wizard-context";
import { useLanguage } from "@/lib/language-context";
import { t } from "@/lib/i18n";
import { Layers } from "lucide-react";

export function StepSoil() {
  const { data, updateData } = useWizard();
  const { lang } = useLanguage();

  const fields = [
    { key: "nitrogen" as const, label: t(lang, "nitrogen"), placeholder: "280" },
    { key: "phosphorus" as const, label: t(lang, "phosphorus"), placeholder: "18" },
    { key: "potassium" as const, label: t(lang, "potassium"), placeholder: "150" },
    { key: "ph" as const, label: t(lang, "ph"), placeholder: "7.0" },
    { key: "moisture" as const, label: t(lang, "moisture"), placeholder: "25" },
    { key: "organic_matter" as const, label: t(lang, "organicMatter"), placeholder: "1.5" },
  ];

  return (
    <Card>
      <CardHeader>
        <div className="flex items-center gap-3">
          <div className="w-12 h-12 bg-amber-100 rounded-xl flex items-center justify-center">
            <Layers className="w-6 h-6 text-amber-700" />
          </div>
          <div>
            <CardTitle>{t(lang, "soil")}</CardTitle>
            <CardDescription>{t(lang, "soilDesc")}</CardDescription>
          </div>
        </div>
      </CardHeader>

      <p className="text-sm text-primary-600 bg-primary-50 rounded-lg px-4 py-2 mb-4">
        {t(lang, "autoDetect")}
      </p>

      <div className="grid grid-cols-1 sm:grid-cols-2 gap-4">
        {fields.map(({ key, label, placeholder }) => (
          <Input
            key={key}
            label={label}
            type="number"
            step="0.1"
            placeholder={placeholder}
            value={data[key] ?? ""}
            onChange={(e) => {
              const val = e.target.value ? parseFloat(e.target.value) : undefined;
              updateData({ [key]: val });
            }}
          />
        ))}
      </div>
    </Card>
  );
}
