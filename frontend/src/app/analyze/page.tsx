"use client";

import { useState } from "react";
import { useRouter } from "next/navigation";
import { Button } from "@/components/ui/button";
import { StepIndicator } from "@/components/wizard/step-indicator";
import { StepLocation } from "@/components/wizard/step-location";
import { StepLandArea } from "@/components/wizard/step-land-area";
import { StepSoil } from "@/components/wizard/step-soil";
import { StepWater } from "@/components/wizard/step-water";
import { StepPlanting } from "@/components/wizard/step-planting";
import { useWizard } from "@/lib/wizard-context";
import { useLanguage } from "@/lib/language-context";
import { t } from "@/lib/i18n";
import { api } from "@/lib/api";
import { AnalyzeLoadingOverlay } from "@/components/ui/skeleton";
import { ArrowLeft, ArrowRight } from "lucide-react";

const STEPS = [
  { component: StepLocation, label: "Location" },
  { component: StepLandArea, label: "Land" },
  { component: StepSoil, label: "Soil" },
  { component: StepWater, label: "Water" },
  { component: StepPlanting, label: "Season" },
];

export default function AnalyzePage() {
  const [step, setStep] = useState(1);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");
  const { toFarmInput } = useWizard();
  const { lang } = useLanguage();
  const router = useRouter();

  const CurrentStep = STEPS[step - 1].component;

  const handleGenerate = async () => {
    setLoading(true);
    setError("");
    try {
      const farm = toFarmInput();
      const report = await api.generateReport(farm);
      sessionStorage.setItem("agrigrow_report", JSON.stringify(report));
      router.push("/report");
    } catch (e) {
      setError(e instanceof Error ? e.message : "Failed to generate report. Is the backend running?");
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="max-w-2xl mx-auto px-4 py-8">
      {loading && <AnalyzeLoadingOverlay />}
      <StepIndicator
        currentStep={step}
        totalSteps={STEPS.length}
        labels={STEPS.map((s) => s.label)}
      />

      <p className="text-sm text-gray-400 mb-4 text-center">
        {t(lang, "step")} {step} {t(lang, "of")} {STEPS.length}
      </p>

      <CurrentStep />

      {error && (
        <div className="mt-4 p-4 bg-red-50 text-red-700 rounded-xl text-sm">
          {error}
        </div>
      )}

      <div className="flex justify-between mt-8 gap-4">
        {step > 1 ? (
          <Button variant="outline" onClick={() => setStep(step - 1)}>
            <ArrowLeft className="w-4 h-4 mr-2" />
            {t(lang, "back")}
          </Button>
        ) : (
          <div />
        )}

        {step < STEPS.length ? (
          <Button onClick={() => setStep(step + 1)}>
            {t(lang, "next")}
            <ArrowRight className="w-4 h-4 ml-2" />
          </Button>
        ) : (
          <Button onClick={handleGenerate} disabled={loading} size="lg">
            {t(lang, "generate")}
          </Button>
        )}
      </div>
    </div>
  );
}
