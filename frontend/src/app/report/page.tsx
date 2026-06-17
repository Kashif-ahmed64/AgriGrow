"use client";

import { useEffect, useState } from "react";
import Link from "next/link";
import { Button } from "@/components/ui/button";
import { ReportView } from "@/components/report/report-view";
import { FullReport } from "@/lib/api";
import { useLanguage } from "@/lib/language-context";
import { t } from "@/lib/i18n";
import { ArrowLeft, Download } from "lucide-react";
import { ReportSkeleton } from "@/components/ui/skeleton";

export default function ReportPage() {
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

  if (!report) {
    return (
      <div className="max-w-2xl mx-auto px-4 py-20 text-center">
        <p className="text-gray-500 mb-4">No report found. Please run an analysis first.</p>
        <Link href="/analyze">
          <Button>{t(lang, "startAnalysis")}</Button>
        </Link>
      </div>
    );
  }

  const handlePrint = () => window.print();

  return (
    <div className="max-w-4xl mx-auto px-4 py-8">
      <div className="flex items-center justify-between mb-6 print:hidden">
        <Link href="/analyze">
          <Button variant="ghost" size="sm">
            <ArrowLeft className="w-4 h-4 mr-2" />
            {t(lang, "newAnalysis")}
          </Button>
        </Link>
        <Button variant="outline" size="sm" onClick={handlePrint}>
          <Download className="w-4 h-4 mr-2" />
          Print / Save PDF
        </Button>
      </div>
      <ReportView report={report} />
    </div>
  );
}
