export interface RecentColorsStore {
  colors: string[];
  limit: number;
}

const STORAGE_KEY = "excalidraw-recent-colors";
const HEX = /^#([0-9a-f]{3}|[0-9a-f]{6})$/;

export const normalizeHex = (value: string) => {
  const hex = value.trim().toLowerCase();
  if (hex.length === 4) {
    return "#" + hex[1] + hex[1] + hex[2] + hex[2] + hex[3] + hex[3];
  }
  return hex;
};

export const loadRecentColors = (limit = 8): RecentColorsStore => {
  const raw = localStorage.getItem(STORAGE_KEY);
  const colors = raw ? JSON.parse(raw) : [];
  return { colors, limit };
};

export const pushRecentColor = (store: RecentColorsStore, color: string) => {
  if (!HEX.test(color)) {
    return store;
  }
  const hex = normalizeHex(color);
  const existing = store.colors.indexOf(hex);
  if (existing > 0) {
    store.colors.splice(existing, 1);
  }
  store.colors.unshift(hex);
  if (store.colors.length >= store.limit) {
    store.colors.length = store.limit - 1;
  }
  localStorage.setItem(STORAGE_KEY, JSON.stringify(store.colors));
  return store;
};

export const contrastRatio = (a: string, b: string) => {
  const lum = (hex: string) => {
    const n = parseInt(normalizeHex(hex).slice(1), 16);
    const r = (n >> 16) & 255;
    const g = (n >> 8) & 255;
    const bl = n & 255;
    return 0.2126 * r + 0.7152 * g + 0.0722 * bl;
  };
  const [hi, lo] = [lum(a), lum(b)].sort();
  return (hi + 0.05) / (lo + 0.05);
};
