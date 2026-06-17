"use client";

import { useEffect, useState } from "react";
import { Card, CardHeader, CardTitle } from "@/components/ui/card";
import { api } from "@/lib/api";
import { useLanguage } from "@/lib/language-context";
import { t } from "@/lib/i18n";
import { formatPKR } from "@/lib/utils";
import {
  BarChart, Bar, XAxis, YAxis, Tooltip, ResponsiveContainer,
  LineChart, Line, CartesianGrid, Legend,
} from "recharts";
import { TrendingUp, TrendingDown, Minus } from "lucide-react";
import { CropImage } from "@/components/ui/crop-image";

interface PriceItem {
  crop_id: string;
  crop_name: string;
  current_price: number;
  unit: string;
  trend: string;
  historical_prices: number[];
  months?: string[];
}

export default function PricesPage() {
  const [prices, setPrices] = useState<PriceItem[]>([]);
  const [loading, setLoading] = useState(true);
  const { lang } = useLanguage();

  useEffect(() => {
    api.getMarketPrices()
      .then(setPrices)
      .catch(console.error)
      .finally(() => setLoading(false));
  }, []);

  const TrendIcon = ({ trend }: { trend: string }) => {
    if (trend === "rising") return <TrendingUp className="w-4 h-4 text-green-500" />;
    if (trend === "falling") return <TrendingDown className="w-4 h-4 text-red-500" />;
    return <Minus className="w-4 h-4 text-gray-400" />;
  };

  const chartData = prices.map((p) => ({
    name: p.crop_name,
    price: p.current_price,
  }));

  const lineData = prices.length > 0
    ? (prices[0].historical_prices || []).map((price, i) => ({
        month: ["Jan", "Feb", "Mar", "Apr", "May"][i] || `M${i + 1}`,
        [prices[0].crop_name]: price,
        ...(prices[1] ? { [prices[1].crop_name]: prices[1].historical_prices[i] } : {}),
      }))
    : [];

  if (loading) {
    return (
      <div className="max-w-4xl mx-auto px-4 py-20 text-center text-gray-400">
        Loading market prices...
      </div>
    );
  }

  return (
    <div className="max-w-4xl mx-auto px-4 py-8">
      <h1 className="text-2xl font-bold mb-6">{t(lang, "marketPrices")}</h1>

      <div className="grid grid-cols-2 sm:grid-cols-3 lg:grid-cols-5 gap-3 mb-8">
        {prices.map((p) => (
          <Card key={p.crop_id} className="!p-3 overflow-hidden">
            <CropImage cropId={p.crop_id} name={p.crop_name} size="sm" className="w-full !h-20 !w-full rounded-lg mb-2" />
            <div className="flex items-center justify-between mb-1">
              <span className="text-sm font-medium text-gray-800">{p.crop_name}</span>
              <TrendIcon trend={p.trend} />
            </div>
            <p className="text-lg font-bold text-primary-700">
              PKR {p.current_price}<span className="text-xs text-gray-400">/{p.unit}</span>
            </p>
            <p className="text-xs text-gray-400 capitalize">{p.trend}</p>
          </Card>
        ))}
      </div>

      <Card className="mb-6">
        <CardHeader>
          <CardTitle>Current Prices Comparison</CardTitle>
        </CardHeader>
        <div className="h-72">
          <ResponsiveContainer width="100%" height="100%">
            <BarChart data={chartData}>
              <CartesianGrid strokeDasharray="3 3" />
              <XAxis dataKey="name" tick={{ fontSize: 11 }} />
              <YAxis tick={{ fontSize: 11 }} />
              <Tooltip formatter={(v: number) => formatPKR(v)} />
              <Bar dataKey="price" fill="#16a34a" radius={[6, 6, 0, 0]} />
            </BarChart>
          </ResponsiveContainer>
        </div>
      </Card>

      {lineData.length > 0 && (
        <Card>
          <CardHeader>
            <CardTitle>Price Trends (5 Months)</CardTitle>
          </CardHeader>
          <div className="h-72">
            <ResponsiveContainer width="100%" height="100%">
              <LineChart data={lineData}>
                <CartesianGrid strokeDasharray="3 3" />
                <XAxis dataKey="month" />
                <YAxis />
                <Tooltip formatter={(v: number) => formatPKR(v)} />
                <Legend />
                {prices.slice(0, 3).map((p, i) => (
                  <Line
                    key={p.crop_id}
                    type="monotone"
                    dataKey={p.crop_name}
                    stroke={["#16a34a", "#2563eb", "#dc2626"][i]}
                    strokeWidth={2}
                  />
                ))}
              </LineChart>
            </ResponsiveContainer>
          </div>
        </Card>
      )}
    </div>
  );
}
