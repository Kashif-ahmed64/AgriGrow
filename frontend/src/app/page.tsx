"use client";

import Link from "next/link";
import { Button } from "@/components/ui/button";
import { useLanguage } from "@/lib/language-context";
import { t } from "@/lib/i18n";
import {
  Sprout, Cloud, BarChart3, Bug, MessageCircle,
  Shield, Globe, Zap,
} from "lucide-react";
import { CropImage } from "@/components/ui/crop-image";
import { ALL_CROP_IDS } from "@/lib/crop-images";
import { CROP_NAMES } from "@/lib/crop-names";

const features = [
  { icon: Sprout, title: "Crop Recommendations", desc: "Top 5 crops ranked by suitability, yield, and profit" },
  { icon: Cloud, title: "Weather Intelligence", desc: "Real-time forecasts and risk warnings from Open-Meteo" },
  { icon: BarChart3, title: "Profit Estimator", desc: "Full cost breakdown with ROI calculations" },
  { icon: Bug, title: "Disease Detection", desc: "Upload leaf photos for AI-powered diagnosis" },
  { icon: MessageCircle, title: "Farm Assistant", desc: "Ask farming questions in English, Urdu, or Sindhi" },
  { icon: Shield, title: "100% Private", desc: "No signup, no data stored, no tracking" },
];

export default function HomePage() {
  const { lang } = useLanguage();

  return (
    <div>
      {/* Hero */}
      <section className="relative overflow-hidden bg-gradient-to-br from-primary-600 via-primary-700 to-primary-900 text-white">
        <div className="absolute inset-0 opacity-10">
          <div className="absolute top-10 left-10 w-64 h-64 bg-white rounded-full blur-3xl" />
          <div className="absolute bottom-10 right-10 w-96 h-96 bg-yellow-300 rounded-full blur-3xl" />
        </div>
        <div className="relative max-w-6xl mx-auto px-4 py-20 md:py-32 text-center">
          <div className="inline-flex items-center gap-2 bg-white/10 backdrop-blur rounded-full px-4 py-1.5 text-sm mb-6">
            <Zap className="w-4 h-4" />
            {t(lang, "freeForever")}
          </div>
          <h1 className="text-4xl md:text-6xl font-bold mb-4">
            {t(lang, "appName")}
          </h1>
          <p className="text-xl md:text-2xl text-primary-100 mb-2">
            {t(lang, "tagline")}
          </p>
          <p className="text-primary-200 mb-8 max-w-2xl mx-auto">
            {t(lang, "subtitle")}
          </p>
          <Link href="/analyze">
            <Button size="lg" className="bg-white text-primary-700 hover:bg-primary-50 shadow-xl">
              <Sprout className="w-5 h-5 mr-2" />
              {t(lang, "startAnalysis")}
            </Button>
          </Link>
        </div>
      </section>

      {/* Supported Crops */}
      <section className="max-w-6xl mx-auto px-4 py-16">
        <h2 className="text-2xl font-bold text-center mb-3 text-gray-900">15 Crops Supported</h2>
        <p className="text-center text-gray-500 mb-8 text-sm">Real photos — wheat, cotton, rice, and more</p>
        <div className="grid grid-cols-3 sm:grid-cols-5 lg:grid-cols-5 gap-4">
          {ALL_CROP_IDS.map((id) => (
            <div key={id} className="flex flex-col items-center gap-2 group">
              <CropImage
                cropId={id}
                name={CROP_NAMES[id]}
                size="lg"
                className="!w-full !h-24 sm:!h-28 transition-transform group-hover:scale-105"
              />
              <span className="text-xs font-medium text-gray-700 text-center">{CROP_NAMES[id]}</span>
            </div>
          ))}
        </div>
      </section>

      {/* Features */}
      <section className="max-w-6xl mx-auto px-4 py-16">
        <h2 className="text-2xl font-bold text-center mb-10 text-gray-900">
          Everything a farmer needs
        </h2>
        <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-6">
          {features.map(({ icon: Icon, title, desc }) => (
            <div
              key={title}
              className="bg-white rounded-2xl p-6 border border-gray-100 hover:shadow-md transition-shadow"
            >
              <div className="w-12 h-12 bg-primary-50 rounded-xl flex items-center justify-center mb-4">
                <Icon className="w-6 h-6 text-primary-600" />
              </div>
              <h3 className="font-semibold text-gray-900 mb-1">{title}</h3>
              <p className="text-sm text-gray-500">{desc}</p>
            </div>
          ))}
        </div>
      </section>

      {/* How it works */}
      <section className="bg-white border-y border-gray-100 py-16">
        <div className="max-w-6xl mx-auto px-4">
          <h2 className="text-2xl font-bold text-center mb-10">How it works</h2>
          <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
            {[
              { step: "1", title: "Select Location", icon: Globe },
              { step: "2", title: "Enter Farm Details", icon: Sprout },
              { step: "3", title: "Generate Report", icon: Zap },
              { step: "4", title: "Grow with Confidence", icon: BarChart3 },
            ].map(({ step, title, icon: Icon }) => (
              <div key={step} className="text-center p-4">
                <div className="w-14 h-14 bg-primary-600 text-white rounded-2xl flex items-center justify-center mx-auto mb-3 text-xl font-bold">
                  {step}
                </div>
                <Icon className="w-5 h-5 text-primary-600 mx-auto mb-2" />
                <p className="font-medium text-sm text-gray-800">{title}</p>
              </div>
            ))}
          </div>
        </div>
      </section>

      {/* CTA */}
      <section className="max-w-6xl mx-auto px-4 py-16 text-center">
        <h2 className="text-2xl font-bold mb-4">Ready to find your best crop?</h2>
        <p className="text-gray-500 mb-6">Takes less than 2 minutes. Completely free.</p>
        <Link href="/analyze">
          <Button size="lg">{t(lang, "startAnalysis")}</Button>
        </Link>
      </section>
    </div>
  );
}
