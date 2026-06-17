"use client";

import { useEffect, useState } from "react";
import { Card, CardHeader, CardTitle, CardDescription } from "@/components/ui/card";
import { Select } from "@/components/ui/input";
import { useWizard } from "@/lib/wizard-context";
import { useLanguage } from "@/lib/language-context";
import { t } from "@/lib/i18n";
import { api, LocationData } from "@/lib/api";
import { MapPin } from "lucide-react";

export function StepLocation() {
  const { data, updateData } = useWizard();
  const { lang } = useLanguage();
  const [locations, setLocations] = useState<LocationData | null>(null);

  useEffect(() => {
    api.getLocations().then(setLocations).catch(console.error);
  }, []);

  const provinces = locations
    ? Object.entries(locations.provinces).map(([key, val]) => ({
        value: key,
        label: lang === "ur" ? val.name_ur || val.name : val.name,
      }))
    : [];

  const districts = locations && data.province
    ? (locations.provinces[data.province]?.districts || []).map((d) => ({
        value: d,
        label: d,
      }))
    : [];

  return (
    <Card>
      <CardHeader>
        <div className="flex items-center gap-3">
          <div className="w-12 h-12 bg-primary-100 rounded-xl flex items-center justify-center">
            <MapPin className="w-6 h-6 text-primary-600" />
          </div>
          <div>
            <CardTitle>{t(lang, "location")}</CardTitle>
            <CardDescription>{t(lang, "locationDesc")}</CardDescription>
          </div>
        </div>
      </CardHeader>

      <div className="space-y-4">
        <Select
          label={t(lang, "country")}
          value={data.country}
          onChange={(e) => updateData({ country: e.target.value })}
          options={[{ value: "Pakistan", label: "Pakistan" }]}
        />
        <Select
          label={t(lang, "province")}
          value={data.province}
          onChange={(e) => updateData({ province: e.target.value, district: "" })}
          options={provinces.length ? provinces : [{ value: "punjab", label: "Punjab" }]}
        />
        <Select
          label={t(lang, "district")}
          value={data.district}
          onChange={(e) => updateData({ district: e.target.value })}
          options={districts.length ? districts : [{ value: "Lahore", label: "Lahore" }]}
        />
      </div>
    </Card>
  );
}
