"use client";

import { useEffect, useState } from "react";
import Link from "next/link";
import { Card, CardHeader, CardTitle } from "@/components/ui/card";
import { Button } from "@/components/ui/button";
import { ReportSkeleton } from "@/components/ui/skeleton";
import { useLanguage } from "@/lib/language-context";
import { t } from "@/lib/i18n";
import { FullReport } from "@/lib/api";
import { Calendar, Sprout, Droplets, FlaskConical, Bug } from "lucide-react";

const EVENT_ICONS: Record<string, React.ElementType> = {
  sowing: Sprout,
  irrigation: Droplets,
  fertilizer: FlaskConical,
  pesticide: Bug,
  harvest: Calendar,
  preparation: Calendar,
};

export default function CalendarPage() {
  const [report, setReport] = useState<FullReport | null>(null);
  const [loading, setLoading] = useState(true);
  const { lang } = useLanguage();

  useEffect(() => {
    const stored = sessionStorage.getItem("agrigrow_report");
    if (stored) {
      setReport(JSON.parse(stored));
    }
    setLoading(false);
  }, []);

  if (loading) return <ReportSkeleton />;

  const calendar = report?.crop_calendar;

  if (!calendar) {
    return (
      <div className="max-w-2xl mx-auto px-4 py-20 text-center">
        <Calendar className="w-12 h-12 text-gray-300 mx-auto mb-4" />
        <p className="text-gray-500 mb-4">Generate a farm report first to see your crop calendar.</p>
        <Link href="/analyze">
          <Button>{t(lang, "startAnalysis")}</Button>
        </Link>
      </div>
    );
  }

  return (
    <div className="max-w-2xl mx-auto px-4 py-8">
      <h1 className="text-2xl font-bold mb-2">{t(lang, "calendar")}</h1>
      <p className="text-gray-500 mb-6">
        {calendar.crop_name} — Sow: {calendar.sowing_date} → Harvest: {calendar.harvest_date}
      </p>

      <div className="space-y-3">
        {calendar.events.map((event, i) => {
          const Icon = EVENT_ICONS[event.event_type] || Calendar;
          return (
            <Card key={i} className="!p-4">
              <div className="flex items-start gap-4">
                <div className="w-10 h-10 bg-primary-50 rounded-xl flex items-center justify-center flex-shrink-0">
                  <Icon className="w-5 h-5 text-primary-600" />
                </div>
                <div>
                  <p className="text-xs text-primary-600 font-medium uppercase">{event.event_type}</p>
                  <p className="font-medium text-gray-900">{event.description}</p>
                  <p className="text-sm text-gray-400">{event.date}</p>
                </div>
              </div>
            </Card>
          );
        })}
      </div>
    </div>
  );
}
