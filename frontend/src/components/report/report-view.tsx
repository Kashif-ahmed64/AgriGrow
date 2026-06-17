"use client";

import { FullReport } from "@/lib/api";
import { Card, CardHeader, CardTitle } from "@/components/ui/card";
import { ScoreRing } from "@/components/ui/score-ring";
import { useLanguage } from "@/lib/language-context";
import { t, Lang } from "@/lib/i18n";
import { cn, formatPKR, getRiskColor } from "@/lib/utils";
import {
  BarChart, Bar, XAxis, YAxis, Tooltip, ResponsiveContainer,
  LineChart, Line, CartesianGrid,
} from "recharts";
import Link from "next/link";
import { CropImage, CropImageBanner } from "@/components/ui/crop-image";
import {
  Sprout, Cloud, Layers, AlertTriangle, DollarSign,
  FlaskConical, Bug, TrendingUp, Satellite, Calendar,
} from "lucide-react";

interface ReportViewProps {
  report: FullReport;
}

export function ReportView({ report }: ReportViewProps) {
  const { lang } = useLanguage();

  return (
    <div className="space-y-6">
      <div className="text-center mb-6">
        <h1 className="text-2xl font-bold text-gray-900">{t(lang, "report")}</h1>
        <p className="text-gray-500 mt-1">
          {report.location.district}, {report.location.province} — {report.land_area_acres} acres
        </p>
      </div>

      {/* Recommendations */}
      <Section icon={Sprout} title={t(lang, "recommendations")} lang={lang}>
        <div className="space-y-4">
          {report.recommendations.map((crop, i) => (
            <div
              key={crop.crop_id}
              className="rounded-xl bg-gray-50 border border-gray-100 overflow-hidden"
            >
              {i === 0 && (
                <CropImageBanner cropId={crop.crop_id} name={crop.name} />
              )}
              <div className="flex items-center gap-4 p-4">
                <div className="relative flex-shrink-0">
                  <CropImage cropId={crop.crop_id} name={crop.name} size="lg" />
                  <span className="absolute -top-2 -left-2 w-7 h-7 rounded-full bg-primary-600 text-white text-xs font-bold flex items-center justify-center shadow">
                    {i + 1}
                  </span>
                </div>
                <div className="flex-1 min-w-0">
                  <div className="flex items-center justify-between gap-2">
                    <h4 className="font-semibold text-gray-900">{crop.name}</h4>
                    <ScoreRing score={crop.suitability_score} size={56} />
                  </div>
                  <div className="grid grid-cols-2 sm:grid-cols-4 gap-2 mt-2 text-xs text-gray-500">
                    <span>{t(lang, "yield")}: {crop.yield_estimate_kg.toLocaleString()} {t(lang, "kg")}</span>
                    <span>{t(lang, "profit")}: {formatPKR(crop.expected_profit_pkr)}</span>
                    <span>{t(lang, "difficulty")}: {crop.difficulty}</span>
                    <span>{t(lang, "waterReq")}: {crop.water_requirement_mm}{t(lang, "mm")}</span>
                  </div>
                </div>
              </div>
            </div>
          ))}
        </div>
      </Section>

      {/* Soil + Weather */}
      <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
        <Section icon={Layers} title={t(lang, "soilAnalysis")} lang={lang}>
          <div className="flex items-center gap-4 mb-4">
            <ScoreRing score={report.soil_analysis.fertility_score} label={t(lang, "fertility")} />
            <div>
              <p className="font-medium">{report.soil_analysis.health_rating}</p>
              <p className="text-sm text-gray-500">{report.soil_analysis.suitability}</p>
              <p className="text-xs text-gray-400 mt-1">Source: {report.soil_analysis.source}</p>
            </div>
          </div>
          <div className="grid grid-cols-3 gap-2 text-sm">
            <Stat label="N" value={report.soil_analysis.nitrogen} />
            <Stat label="P" value={report.soil_analysis.phosphorus} />
            <Stat label="K" value={report.soil_analysis.potassium} />
            <Stat label="pH" value={report.soil_analysis.ph} />
            <Stat label="OM" value={report.soil_analysis.organic_matter} />
          </div>
          {report.soil_analysis.deficiencies.length > 0 && (
            <div className="mt-3 flex flex-wrap gap-1">
              {report.soil_analysis.deficiencies.map((d) => (
                <span key={d} className="px-2 py-1 bg-red-50 text-red-600 text-xs rounded-full">
                  {d}
                </span>
              ))}
            </div>
          )}
        </Section>

        <Section icon={Cloud} title={t(lang, "weather")} lang={lang}>
          <div className="flex items-center gap-4 mb-4">
            <ScoreRing score={report.weather.suitability_score} label="Suitability" />
            <div>
              <p className="text-sm">{report.weather.forecast_summary}</p>
            </div>
          </div>
          <div className="grid grid-cols-3 gap-2 text-sm">
            <Stat label={t(lang, "temp")} value={`${report.weather.current_temp}°C`} />
            <Stat label={t(lang, "humidity")} value={`${report.weather.current_humidity}%`} />
            <Stat label={t(lang, "rainfall")} value={`${report.weather.rainfall_mm_7d}mm`} />
          </div>
          {report.weather.warnings.length > 0 && (
            <div className="mt-3 space-y-1">
              {report.weather.warnings.map((w, i) => (
                <p key={i} className="text-xs text-amber-700 flex items-center gap-1">
                  <AlertTriangle className="w-3 h-3" /> {w}
                </p>
              ))}
            </div>
          )}
        </Section>
      </div>

      {/* Risk Analysis */}
      <Section icon={AlertTriangle} title={t(lang, "riskAnalysis")} lang={lang}>
        {report.top_crop_risks.map((risk) => (
          <div key={risk.crop_id} className="mb-4">
            <div className="flex items-center justify-between mb-2">
              <h4 className="font-medium">{risk.crop_name}</h4>
              <span className={cn("px-3 py-1 rounded-full text-xs font-medium border", getRiskColor(risk.overall_risk))}>
                {risk.overall_risk} ({risk.overall_risk_score}%)
              </span>
            </div>
            <div className="grid grid-cols-2 sm:grid-cols-4 gap-2">
              {risk.stages.map((s) => (
                <div key={s.stage} className={cn("p-2 rounded-lg border text-xs", getRiskColor(s.risk_level))}>
                  <p className="font-medium">{s.stage}</p>
                  <p className="mt-1 opacity-80">{s.description}</p>
                  {s.yield_reduction_pct > 0 && (
                    <p className="mt-1 font-medium">-{s.yield_reduction_pct}% yield</p>
                  )}
                </div>
              ))}
            </div>
          </div>
        ))}
      </Section>

      {/* Profit */}
      <Section icon={DollarSign} title={t(lang, "profitEstimate")} lang={lang}>
        <div className="overflow-x-auto">
          <table className="w-full text-sm">
            <thead>
              <tr className="border-b text-gray-500">
                <th className="text-left py-2">Crop</th>
                <th className="text-right py-2">{t(lang, "totalCost")}</th>
                <th className="text-right py-2">{t(lang, "revenue")}</th>
                <th className="text-right py-2">{t(lang, "profit")}</th>
                <th className="text-right py-2">{t(lang, "roi")}</th>
              </tr>
            </thead>
            <tbody>
              {report.top_crop_profits.map((p) => (
                <tr key={p.crop_id} className="border-b border-gray-50">
                  <td className="py-2 font-medium">{p.crop_name}</td>
                  <td className="text-right">{formatPKR(p.total_cost)}</td>
                  <td className="text-right">{formatPKR(p.market_revenue)}</td>
                  <td className="text-right text-green-600 font-medium">{formatPKR(p.expected_profit)}</td>
                  <td className="text-right font-medium">{p.roi_percent}%</td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </Section>

      {/* Fertilizer */}
      <Section icon={FlaskConical} title={t(lang, "fertilizer")} lang={lang}>
        <div className="space-y-2">
          {report.fertilizer.schedule.map((item, i) => (
            <div key={i} className="flex items-start gap-3 p-3 rounded-lg bg-green-50">
              <span className="text-xs font-bold text-green-700 bg-green-100 px-2 py-1 rounded">
                Day {item.day}
              </span>
              <div>
                <p className="font-medium text-sm">{item.fertilizer} — {item.quantity}</p>
                <p className="text-xs text-gray-500">{item.notes}</p>
              </div>
            </div>
          ))}
        </div>
      </Section>

      {/* Disease */}
      <Section icon={Bug} title={t(lang, "disease")} lang={lang}>
        {report.disease_risks.map((d) => (
          <div key={d.disease} className="flex items-center justify-between p-3 rounded-lg bg-gray-50 mb-2">
            <div>
              <p className="font-medium text-sm">{d.disease}</p>
              <p className="text-xs text-gray-500">{d.preventive_measures[0]}</p>
            </div>
            <span className={cn("px-2 py-1 rounded text-xs font-medium border", getRiskColor(d.risk_level))}>
              {d.risk_level} ({d.risk_score}%)
            </span>
          </div>
        ))}
      </Section>

      {/* Satellite NDVI */}
      {report.satellite && (
        <Section icon={Satellite} title="Satellite Monitoring" lang={lang}>
          <div className="flex items-center gap-4 mb-3">
            <ScoreRing score={report.satellite.ndvi_score * 100} label="NDVI" />
            <div>
              <p className="font-medium">{report.satellite.vegetation_health}</p>
              <p className="text-xs text-gray-400">{report.satellite.note}</p>
            </div>
          </div>
          {report.satellite.stress_indicators.length > 0 && (
            <div className="flex flex-wrap gap-1">
              {report.satellite.stress_indicators.map((s) => (
                <span key={s} className="px-2 py-1 bg-amber-50 text-amber-700 text-xs rounded-full">{s}</span>
              ))}
            </div>
          )}
        </Section>
      )}

      {/* Crop Calendar Preview */}
      {report.crop_calendar && (
        <Section icon={Calendar} title={t(lang, "calendar")} lang={lang}>
          <p className="text-sm text-gray-600 mb-3">
            {report.crop_calendar.crop_name}: {report.crop_calendar.sowing_date} → {report.crop_calendar.harvest_date}
          </p>
          <div className="space-y-2 mb-4">
            {report.crop_calendar.events.slice(0, 4).map((e, i) => (
              <div key={i} className="flex items-center gap-3 text-sm">
                <span className="text-xs text-gray-400 w-24">{e.date}</span>
                <span className="font-medium capitalize">{e.event_type}</span>
                <span className="text-gray-500 truncate">{e.description}</span>
              </div>
            ))}
          </div>
          <Link href="/calendar" className="text-primary-600 text-sm font-medium hover:underline">
            View full calendar →
          </Link>
        </Section>
      )}

      {/* Market Prices Chart */}
      <Section icon={TrendingUp} title={t(lang, "marketPrices")} lang={lang}>
        <div className="h-64">
          <ResponsiveContainer width="100%" height="100%">
            <BarChart data={report.market_prices.slice(0, 6)}>
              <CartesianGrid strokeDasharray="3 3" />
              <XAxis dataKey="crop_name" tick={{ fontSize: 11 }} />
              <YAxis tick={{ fontSize: 11 }} />
              <Tooltip formatter={(v: number) => `PKR ${v}`} />
              <Bar dataKey="current_price" fill="#22c55e" radius={[4, 4, 0, 0]} />
            </BarChart>
          </ResponsiveContainer>
        </div>
      </Section>
    </div>
  );
}

function Section({ icon: Icon, title, children }: { icon: React.ElementType; title: string; children: React.ReactNode; lang: Lang }) {
  return (
    <Card>
      <CardHeader>
        <div className="flex items-center gap-2">
          <Icon className="w-5 h-5 text-primary-600" />
          <CardTitle>{title}</CardTitle>
        </div>
      </CardHeader>
      {children}
    </Card>
  );
}

function Stat({ label, value }: { label: string; value: string | number }) {
  return (
    <div className="bg-gray-50 rounded-lg p-2 text-center">
      <p className="text-xs text-gray-400">{label}</p>
      <p className="font-semibold text-gray-800">{value}</p>
    </div>
  );
}
