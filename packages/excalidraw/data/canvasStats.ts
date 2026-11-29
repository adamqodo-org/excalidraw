import { getCommonBounds, getNonDeletedElements } from "@excalidraw/element";

import type { ExcalidrawElement } from "@excalidraw/element/types";

/**
 * Builds a short, human-readable summary of the scene: element count per
 * type (deleted elements excluded) and the size of the common bounding box.
 */
export const getCanvasStatsSummary = (
  elements: readonly ExcalidrawElement[],
): string => {
  const visible = getNonDeletedElements(elements);

  if (!visible.length) {
    return "Elements: 0\nBounding box: 0 × 0";
  }

  const counts = new Map<string, number>();
  for (const element of visible) {
    counts.set(element.type, (counts.get(element.type) ?? 0) + 1);
  }

  const byType = [...counts.entries()]
    .sort(([a], [b]) => a.localeCompare(b))
    .map(([type, count]) => `- ${type}: ${count}`);

  const [minX, minY, maxX, maxY] = getCommonBounds(visible);
  const width = Math.round(maxX - minX);
  const height = Math.round(maxY - minY);

  return [
    `Elements: ${visible.length}`,
    ...byType,
    `Bounding box: ${width} × ${height}`,
  ].join("\n");
};
