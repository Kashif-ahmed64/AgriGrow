/** Real crop photograph paths (Wikimedia Commons, stored in /public/crops/) */
export const CROP_IMAGES: Record<string, string> = {
  wheat: "/crops/wheat.jpg",
  cotton: "/crops/cotton.jpg",
  rice: "/crops/rice.jpg",
  sugarcane: "/crops/sugarcane.jpg",
  maize: "/crops/maize.jpg",
  mango: "/crops/mango.jpg",
  potato: "/crops/potato.jpg",
  sunflower: "/crops/sunflower.jpg",
  chickpea: "/crops/chickpea.jpg",
  onion: "/crops/onion.jpg",
  tomato: "/crops/tomato.jpg",
  chili: "/crops/chili.jpg",
  banana: "/crops/banana.jpg",
  mustard: "/crops/mustard.jpg",
  lentil: "/crops/lentil.jpg",
};

export function getCropImage(cropId: string): string {
  return CROP_IMAGES[cropId] ?? "/crops/wheat.jpg";
}

export const ALL_CROP_IDS = Object.keys(CROP_IMAGES);
