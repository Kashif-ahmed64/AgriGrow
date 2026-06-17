"use client";

import { Card, CardHeader, CardTitle, CardDescription } from "@/components/ui/card";
import { useWizard } from "@/lib/wizard-context";
import { useLanguage } from "@/lib/language-context";
import { t } from "@/lib/i18n";
import { MONTHS } from "@/lib/utils";
import { Calendar } from "lucide-react";
import { cn } from "@/lib/utils";

export function StepPlanting() {
  const { data, updateData } = useWizard();
  const { lang } = useLanguage();

  const getMonthLabel = (m: typeof MONTHS[0]) => {
    if (lang === "ur") return m.label_ur;
    if (lang === "sd") return m.label_sd;
    return m.label;
  };

  return (
    <Card>
      <CardHeader>
        <div className="flex items-center gap-3">
          <div className="w-12 h-12 bg-orange-100 rounded-xl flex items-center justify-center">
            <Calendar className="w-6 h-6 text-orange-600" />
          </div>
          <div>
            <CardTitle>{t(lang, "planting")}</CardTitle>
            <CardDescription>{t(lang, "plantingDesc")}</CardDescription>
          </div>
        </div>
      </CardHeader>

      <div className="grid grid-cols-3 sm:grid-cols-4 gap-2">
        {MONTHS.map((m) => (
          <button
            key={m.value}
            onClick={() => updateData({ planting_month: m.value })}
            className={cn(
              "py-3 px-2 rounded-xl text-sm font-medium border-2 transition-all",
              data.planting_month === m.value
                ? "border-primary-600 bg-primary-50 text-primary-700"
                : "border-gray-200 text-gray-600 hover:border-primary-300"
            )}
          >
            {getMonthLabel(m)}
          </button>
        ))}
      </div>
    </Card>
  );
}
