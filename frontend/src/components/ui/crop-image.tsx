"use client";

import Image from "next/image";
import { cn } from "@/lib/utils";
import { getCropImage } from "@/lib/crop-images";

interface CropImageProps {
  cropId: string;
  name?: string;
  size?: "sm" | "md" | "lg" | "xl" | "full";
  className?: string;
  priority?: boolean;
}

const sizes = {
  sm: { box: "w-12 h-12", px: 48 },
  md: { box: "w-16 h-16", px: 64 },
  lg: { box: "w-24 h-24", px: 96 },
  xl: { box: "w-32 h-32", px: 128 },
  full: { box: "w-full h-full", px: 400 },
};

export function CropImage({ cropId, name, size = "md", className, priority }: CropImageProps) {
  const s = sizes[size];
  return (
    <div
      className={cn(
        "relative rounded-xl overflow-hidden flex-shrink-0 bg-gray-100 ring-1 ring-black/5 shadow-sm",
        s.box,
        className
      )}
    >
      <Image
        src={getCropImage(cropId)}
        alt={name ?? cropId}
        width={s.px}
        height={s.px}
        className="object-cover w-full h-full"
        priority={priority}
      />
    </div>
  );
}

interface CropImageBannerProps {
  cropId: string;
  name: string;
  className?: string;
}

export function CropImageBanner({ cropId, name, className }: CropImageBannerProps) {
  return (
    <div className={cn("relative w-full h-36 rounded-xl overflow-hidden ring-1 ring-black/5", className)}>
      <Image
        src={getCropImage(cropId)}
        alt={name}
        fill
        className="object-cover"
        sizes="(max-width: 768px) 100vw, 400px"
      />
      <div className="absolute inset-0 bg-gradient-to-t from-black/50 to-transparent" />
      <p className="absolute bottom-3 left-3 text-white font-semibold text-lg drop-shadow">{name}</p>
    </div>
  );
}
