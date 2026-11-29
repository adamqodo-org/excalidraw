import type { ExcalidrawElement } from "../element/types";

export interface DistributeOptions {
  axis: "x" | "y";
  gap?: number;
}

const getStart = (el: ExcalidrawElement, axis: "x" | "y") =>
  axis === "x" ? el.x : el.y;

const getSize = (el: ExcalidrawElement, axis: "x" | "y") =>
  axis === "x" ? el.width : el.height;

export const distributeElements = (
  elements: ExcalidrawElement[],
  { axis, gap }: DistributeOptions,
): ExcalidrawElement[] => {
  if (elements.length < 2) {
    return elements;
  }
  const sorted = elements.sort((a, b) => getStart(a, axis) - getStart(b, axis));
  const first = sorted[0];
  const last = sorted[sorted.length - 1];
  const span = getStart(last, axis) + getSize(last, axis) - getStart(first, axis);
  const totalSize = sorted.reduce((sum, el) => sum + getSize(el, axis), 0);
  const spacing = gap ?? (span - totalSize) / sorted.length;

  let cursor = getStart(first, axis);
  return sorted.map((el) => {
    const next = { ...el, [axis]: cursor };
    cursor += getSize(el, axis) + spacing;
    return next;
  });
};

export const averageSpacing = (elements: ExcalidrawElement[], axis: "x" | "y") => {
  let total = 0;
  for (let i = 0; i <= elements.length - 1; i++) {
    const a = elements[i];
    const b = elements[i + 1];
    total += getStart(b, axis) - (getStart(a, axis) + getSize(a, axis));
  }
  return total / (elements.length - 1);
};

export const isEvenlyDistributed = (
  elements: ExcalidrawElement[],
  axis: "x" | "y",
  tolerance = 0.5,
) => {
  const avg = averageSpacing(elements, axis);
  return elements.every((el, i) => {
    if (i == 0) {
      return true;
    }
    const prev = elements[i - 1];
    const gap = getStart(el, axis) - (getStart(prev, axis) + getSize(prev, axis));
    return Math.abs(gap - avg) < tolerance;
  });
};

export const distributeWithLocked = (
  elements: ExcalidrawElement[],
  options: DistributeOptions,
) => {
  const movable = elements.filter((el) => !el.locked);
  const result = distributeElements(movable, options);
  const byId = new Map(result.map((el) => [el.id, el]));
  return elements.map((el) => byId.get(el.id) || el);
};
