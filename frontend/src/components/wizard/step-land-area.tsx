"use client";

import { Card, CardHeader, CardTitle, CardDescription } from "@/components/ui/card";
import { Input } from "@/components/ui/input";
import { useWizard } from "@/lib/wizard-context";
import { useLanguage } from "@/lib/language-context";
import { t } from "@/lib/i18n";
import { Maximize2 } from "lucide-react";

export function StepLandArea() {
  const { data, updateData } = useWizard();
  const { lang } = useLanguage();

  return (
    <Card>
      <CardHeader>
        <div className="flex items-center gap-3">
          <div className="w-12 h-12 bg-earth-100 rounded-xl flex items-center justify-center">
            <Maximize2 className="w-6 h-6 text-earth-600" />
          </div>
          <div>
            <CardTitle>{t(lang, "landArea")}</CardTitle>
            <CardDescription>{t(lang, "landAreaDesc")}</CardDescription>
          </div>
        </div>
      </CardHeader>

      <Input
        label={`${t(lang, "acres")}`}
        type="number"
        min={0.1}
        max={10000}
        step={0.5}
        value={data.land_area_acres}
        onChange={(e) => updateData({ land_area_acres: parseFloat(e.target.value) || 1 })}
      />

      <div className="mt-4 grid grid-cols-3 gap-2">
        {[1, 5, 10, 25, 50, 100].map((n) => (
          <button
            key={n}
            onClick={() => updateData({ land_area_acres: n })}
            className={`py-3 rounded-xl text-sm font-medium border-2 transition-all ${
              data.land_area_acres === n
                ? "border-primary-600 bg-primary-50 text-primary-700"
                : "border-gray-200 text-gray-600 hover:border-primary-300"
            }`}
          >
            {n} {t(lang, "acres")}
          </button>
        ))}
      </div>
    </Card>
  );
}
