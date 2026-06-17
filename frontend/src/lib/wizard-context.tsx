"use client";

import { createContext, useContext, useState, useCallback, ReactNode } from "react";
import { FarmInput } from "./api";

export interface WizardData {
  country: string;
  province: string;
  district: string;
  land_area_acres: number;
  nitrogen?: number;
  phosphorus?: number;
  potassium?: number;
  ph?: number;
  moisture?: number;
  organic_matter?: number;
  water_source: string;
  planting_month: number;
}

const defaultData: WizardData = {
  country: "Pakistan",
  province: "punjab",
  district: "Lahore",
  land_area_acres: 5,
  water_source: "canal",
  planting_month: new Date().getMonth() + 1,
};

interface WizardContextType {
  data: WizardData;
  updateData: (partial: Partial<WizardData>) => void;
  toFarmInput: () => FarmInput;
  reset: () => void;
}

const WizardContext = createContext<WizardContextType>({
  data: defaultData,
  updateData: () => {},
  toFarmInput: () => ({} as FarmInput),
  reset: () => {},
});

export function WizardProvider({ children }: { children: ReactNode }) {
  const [data, setData] = useState<WizardData>(defaultData);

  const updateData = useCallback((partial: Partial<WizardData>) => {
    setData((prev) => ({ ...prev, ...partial }));
  }, []);

  const toFarmInput = useCallback((): FarmInput => ({
    location: {
      country: data.country,
      province: data.province,
      district: data.district,
    },
    land_area_acres: data.land_area_acres,
    soil: {
      nitrogen: data.nitrogen,
      phosphorus: data.phosphorus,
      potassium: data.potassium,
      ph: data.ph,
      moisture: data.moisture,
      organic_matter: data.organic_matter,
    },
    water_source: data.water_source,
    planting_month: data.planting_month,
  }), [data]);

  const reset = useCallback(() => setData(defaultData), []);

  return (
    <WizardContext.Provider value={{ data, updateData, toFarmInput, reset }}>
      {children}
    </WizardContext.Provider>
  );
}

export function useWizard() {
  return useContext(WizardContext);
}
