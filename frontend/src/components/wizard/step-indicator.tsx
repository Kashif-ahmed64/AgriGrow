"use client";

import { cn } from "@/lib/utils";

interface StepIndicatorProps {
  currentStep: number;
  totalSteps: number;
  labels: string[];
}

export function StepIndicator({ currentStep, totalSteps, labels }: StepIndicatorProps) {
  return (
    <div className="mb-8">
      <div className="flex items-center justify-between mb-2">
        {labels.map((label, i) => {
          const step = i + 1;
          const isActive = step === currentStep;
          const isDone = step < currentStep;
          return (
            <div key={step} className="flex flex-col items-center flex-1">
              <div
                className={cn(
                  "w-10 h-10 rounded-full flex items-center justify-center text-sm font-bold transition-all",
                  isDone && "bg-primary-600 text-white",
                  isActive && "bg-primary-600 text-white ring-4 ring-primary-100",
                  !isDone && !isActive && "bg-gray-100 text-gray-400"
                )}
              >
                {isDone ? "✓" : step}
              </div>
              <span className={cn(
                "text-xs mt-1 text-center hidden sm:block",
                isActive ? "text-primary-700 font-medium" : "text-gray-400"
              )}>
                {label}
              </span>
            </div>
          );
        })}
      </div>
      <div className="relative h-1 bg-gray-100 rounded-full mx-5">
        <div
          className="absolute h-1 bg-primary-500 rounded-full transition-all duration-500"
          style={{ width: `${((currentStep - 1) / (totalSteps - 1)) * 100}%` }}
        />
      </div>
    </div>
  );
}
