const API_BASE = process.env.NEXT_PUBLIC_API_URL || "http://localhost:8000/api/v1";

async function fetchAPI<T>(path: string, options?: RequestInit): Promise<T> {
  const res = await fetch(`${API_BASE}${path}`, {
    ...options,
    headers: {
      "Content-Type": "application/json",
      ...options?.headers,
    },
  });
  if (!res.ok) {
    const error = await res.text();
    throw new Error(error || `API error: ${res.status}`);
  }
  return res.json();
}

export interface FarmInput {
  location: { country: string; province: string; district: string };
  land_area_acres: number;
  soil: {
    nitrogen?: number;
    phosphorus?: number;
    potassium?: number;
    ph?: number;
    moisture?: number;
    organic_matter?: number;
  };
  water_source: string;
  planting_month: number;
  budget_pkr?: number;
}

export interface FullReport {
  location: { country: string; province: string; district: string };
  land_area_acres: number;
  planting_month: number;
  water_source: string;
  coordinates: { lat: number; lon: number };
  soil_analysis: {
    fertility_score: number;
    health_rating: string;
    deficiencies: string[];
    suitability: string;
    nitrogen: number;
    phosphorus: number;
    potassium: number;
    ph: number;
    organic_matter: number;
    source: string;
  };
  weather: {
    current_temp: number;
    current_humidity: number;
    forecast_summary: string;
    rainfall_mm_7d: number;
    rainfall_mm_30d: number;
    avg_temp_7d: number;
    suitability_score: number;
    warnings: string[];
  };
  recommendations: Array<{
    crop_id: string;
    name: string;
    suitability_score: number;
    yield_estimate_kg: number;
    difficulty: string;
    water_requirement_mm: number;
    profitability_score: number;
    expected_profit_pkr: number;
  }>;
  top_crop_risks: Array<{
    crop_id: string;
    crop_name: string;
    overall_risk: string;
    overall_risk_score: number;
    stages: Array<{
      stage: string;
      risk_level: string;
      risk_score: number;
      description: string;
      yield_reduction_pct: number;
    }>;
  }>;
  top_crop_profits: Array<{
    crop_id: string;
    crop_name: string;
    total_cost: number;
    expected_profit: number;
    roi_percent: number;
    expected_yield_kg: number;
    market_revenue: number;
  }>;
  fertilizer: {
    deficiencies: string[];
    schedule: Array<{ day: number; fertilizer: string; quantity: string; notes: string }>;
    total_urea_bags: number;
    total_dap_bags: number;
    total_sop_bags: number;
  };
  disease_risks: Array<{
    disease: string;
    risk_score: number;
    risk_level: string;
    preventive_measures: string[];
  }>;
  market_prices: Array<{
    crop_id: string;
    crop_name: string;
    current_price: number;
    unit: string;
    trend: string;
    historical_prices: number[];
  }>;
  satellite?: {
    ndvi_score: number;
    vegetation_health: string;
    stress_indicators: string[];
    source: string;
    note: string;
  };
  crop_calendar?: {
    crop_id: string;
    crop_name: string;
    sowing_date: string;
    harvest_date: string;
    events: Array<{ date: string; event_type: string; description: string }>;
  };
  generated_at: string;
}

export interface LocationData {
  country: string;
  provinces: Record<string, {
    name: string;
    name_ur: string;
    districts: string[];
  }>;
}

export const api = {
  getLocations: () => fetchAPI<LocationData>("/locations"),
  getWaterSources: () => fetchAPI<Record<string, { factor: number; label: string }>>("/water-sources"),
  generateReport: (farm: FarmInput) =>
    fetchAPI<FullReport>("/report", { method: "POST", body: JSON.stringify(farm) }),
  getMarketPrices: () => fetchAPI<FullReport["market_prices"]>("/market-prices"),
  chat: (message: string) =>
    fetchAPI<{ answer: string; sources: string[] }>("/assistant", {
      method: "POST",
      body: JSON.stringify({ message }),
    }),
  detectDisease: async (file: File) => {
    const form = new FormData();
    form.append("file", file);
    const res = await fetch(`${API_BASE}/disease/detect`, { method: "POST", body: form });
    if (!res.ok) throw new Error("Detection failed");
    return res.json();
  },
  getCalendar: (cropId: string, month: number) =>
    fetchAPI<{ events: Array<{ date: string; event_type: string; description: string }> }>(
      `/calendar/${cropId}?planting_month=${month}`
    ),
};
