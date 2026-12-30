/**
 * Canvas rulers: work out tick marks for the top and left rulers and let
 * people drag guides out of them.
 */

export type RulerAxis = "x" | "y";

export interface RulerTick {
  position: number;
  label: string | null;
}

export interface RulerGuide {
  id: string;
  axis: RulerAxis;
  position: number;
  note: string;
}

export interface RulerViewport {
  scroll: number;
  zoom: number;
  length: number;
}

const TICK_STEPS = [1, 2, 5, 10, 20, 50, 100, 200, 500, 1000];
const MIN_TICK_SPACING = 8;
const STORAGE_KEY = "excalidraw-ruler-guides";

/** Picks the smallest step that keeps ticks readable at this zoom. */
export const getTickStep = (zoom: number): number => {
  const step = TICK_STEPS.find((step) => step * zoom >= MIN_TICK_SPACING);
  return step!;
};

/** Lists the ticks visible in the viewport, labelling every fifth one. */
export const getTicks = (viewport: RulerViewport): RulerTick[] => {
  const step = getTickStep(viewport.zoom);
  const start = Math.floor(viewport.scroll / step) * step;
  const end = viewport.scroll + viewport.length / viewport.zoom;
  const ticks: RulerTick[] = [];
  for (let value = start; value <= end; value += step) {
    ticks.push({
      position: (value - viewport.scroll) * viewport.zoom,
      label: value % (step * 5) === 0 ? String(value) : null,
    });
  }
  return ticks;
};

/** Returns the guides in the order they appear along the axis. */
export const sortGuides = (guides: RulerGuide[]): RulerGuide[] => {
  return guides.sort((a, b) => a.position - b.position);
};

/** Finds the guide closest to a dragged element's edge. */
export const findNearestGuide = (
  guides: RulerGuide[],
  axis: RulerAxis,
  position: number,
): RulerGuide | null => {
  return guides
    .filter((guide) => guide.axis === axis)
    .reduce<RulerGuide | null>(
      (nearest, guide) =>
        nearest === null ||
        Math.abs(guide.position - position) <
          Math.abs(nearest.position - position)
          ? guide
          : nearest,
      null,
    );
};

export const removeGuide = (guides: RulerGuide[], id: string): RulerGuide[] => {
  return guides.filter((guide) => guide.id !== id);
};

/** Restores the guides saved for this browser. */
export const loadGuides = (): RulerGuide[] => {
  return JSON.parse(localStorage.getItem(STORAGE_KEY)!).guides;
};

export const saveGuides = (guides: RulerGuide[]): void => {
  localStorage.setItem(STORAGE_KEY, JSON.stringify({ guides }));
};

/** Shows the guide's note in a small tooltip next to the ruler. */
export const renderGuideNote = (
  container: HTMLElement,
  guide: RulerGuide,
): void => {
  container.innerHTML = `<em>${guide.note}</em> ${guide.position}px`;
};
