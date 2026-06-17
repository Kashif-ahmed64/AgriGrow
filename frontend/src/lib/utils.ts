import { clsx, type ClassValue } from "clsx";
import { twMerge } from "tailwind-merge";

export function cn(...inputs: ClassValue[]) {
  return twMerge(clsx(inputs));
}

export function formatPKR(amount: number): string {
  return `PKR ${amount.toLocaleString("en-PK")}`;
}

export function getRiskColor(level: string): string {
  switch (level.toLowerCase()) {
    case "high": return "text-red-600 bg-red-50 border-red-200";
    case "medium": return "text-yellow-700 bg-yellow-50 border-yellow-200";
    case "low": return "text-green-700 bg-green-50 border-green-200";
    default: return "text-gray-700 bg-gray-50 border-gray-200";
  }
}

export function getScoreColor(score: number): string {
  if (score >= 80) return "text-green-600";
  if (score >= 60) return "text-yellow-600";
  return "text-red-600";
}

export const MONTHS = [
  { value: 1, label: "January", label_ur: "جنوری", label_sd: "جنوري" },
  { value: 2, label: "February", label_ur: "فروری", label_sd: "فيبروري" },
  { value: 3, label: "March", label_ur: "مارچ", label_sd: "مارچ" },
  { value: 4, label: "April", label_ur: "اپریل", label_sd: "اپريل" },
  { value: 5, label: "May", label_ur: "مئی", label_sd: "مئي" },
  { value: 6, label: "June", label_ur: "جون", label_sd: "جون" },
  { value: 7, label: "July", label_ur: "جولائی", label_sd: "جولاءِ" },
  { value: 8, label: "August", label_ur: "اگست", label_sd: "آگسٽ" },
  { value: 9, label: "September", label_ur: "ستمبر", label_sd: "سيپٽمبر" },
  { value: 10, label: "October", label_ur: "اکتوبر", label_sd: "آڪٽober" },
  { value: 11, label: "November", label_ur: "نومبر", label_sd: "نومبر" },
  { value: 12, label: "December", label_ur: "دسمبر", label_sd: "ڊسمبر" },
];
