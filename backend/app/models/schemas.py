from pydantic import BaseModel, Field
from typing import Optional


class LocationInput(BaseModel):
    country: str = "Pakistan"
    province: str
    district: str


class SoilInput(BaseModel):
    nitrogen: Optional[float] = None
    phosphorus: Optional[float] = None
    potassium: Optional[float] = None
    ph: Optional[float] = None
    moisture: Optional[float] = None
    organic_matter: Optional[float] = None
    latitude: Optional[float] = None
    longitude: Optional[float] = None


class FarmInput(BaseModel):
    location: LocationInput
    land_area_acres: float = Field(gt=0, le=10000)
    soil: SoilInput
    water_source: str = "canal"
    planting_month: int = Field(ge=1, le=12)
    budget_pkr: Optional[float] = None


class CropRecommendation(BaseModel):
    crop_id: str
    name: str
    suitability_score: float
    yield_estimate_kg: float
    difficulty: str
    water_requirement_mm: float
    profitability_score: float
    expected_profit_pkr: float


class SoilAnalysis(BaseModel):
    fertility_score: float
    health_rating: str
    deficiencies: list[str]
    suitability: str
    nitrogen: float
    phosphorus: float
    potassium: float
    ph: float
    organic_matter: float
    source: str


class WeatherData(BaseModel):
    current_temp: float
    current_humidity: float
    forecast_summary: str
    rainfall_mm_7d: float
    rainfall_mm_30d: float
    avg_temp_7d: float
    suitability_score: float
    warnings: list[str]


class StageRisk(BaseModel):
    stage: str
    risk_level: str
    risk_score: float
    description: str
    yield_reduction_pct: float


class CropRiskAnalysis(BaseModel):
    crop_id: str
    crop_name: str
    overall_risk: str
    overall_risk_score: float
    stages: list[StageRisk]


class ProfitEstimate(BaseModel):
    crop_id: str
    crop_name: str
    land_area_acres: float
    seed_cost: float
    fertilizer_cost: float
    labor_cost: float
    water_cost: float
    pesticide_cost: float
    total_cost: float
    expected_yield_kg: float
    market_revenue: float
    expected_profit: float
    roi_percent: float


class FertilizerScheduleItem(BaseModel):
    day: int
    fertilizer: str
    quantity: str
    notes: str


class FertilizerRecommendation(BaseModel):
    deficiencies: list[str]
    schedule: list[FertilizerScheduleItem]
    total_urea_bags: float
    total_dap_bags: float
    total_sop_bags: float


class DiseaseRisk(BaseModel):
    disease: str
    risk_score: float
    risk_level: str
    preventive_measures: list[str]


class DiseaseDetectionResult(BaseModel):
    disease: str
    confidence: float
    crop: str
    treatment: str
    preventive_measures: list[str]


class CalendarEvent(BaseModel):
    date: str
    event_type: str
    description: str


class CropCalendar(BaseModel):
    crop_id: str
    crop_name: str
    sowing_date: str
    harvest_date: str
    events: list[CalendarEvent]


class MarketPrice(BaseModel):
    crop_id: str
    crop_name: str
    current_price: float
    unit: str
    trend: str
    historical_prices: list[float]


class SatelliteData(BaseModel):
    ndvi_score: float
    vegetation_health: str
    stress_indicators: list[str]
    latitude: float
    longitude: float
    note: str


class AssistantMessage(BaseModel):
    message: str
    context: Optional[dict] = None


class AssistantResponse(BaseModel):
    answer: str
    sources: list[str]


class FullReport(BaseModel):
    location: LocationInput
    land_area_acres: float
    planting_month: int
    water_source: str
    soil_analysis: SoilAnalysis
    weather: WeatherData
    recommendations: list[CropRecommendation]
    top_crop_risks: list[CropRiskAnalysis]
    top_crop_profits: list[ProfitEstimate]
    fertilizer: FertilizerRecommendation
    disease_risks: list[DiseaseRisk]
    market_prices: list[MarketPrice]
    generated_at: str
