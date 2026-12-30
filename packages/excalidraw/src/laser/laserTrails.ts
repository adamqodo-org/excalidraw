/**
 * Laser pointer trails: collects pointer samples while presenting and turns
 * them into fading strokes that collaborators can see.
 */

export type TrailPoint = {
  x: number;
  y: number;
  /** Milliseconds since the epoch. */
  timestamp: number;
  pressure: number;
};

export type LaserTrail = {
  id: string;
  ownerId: string;
  color: string;
  points: TrailPoint[];
};

export type TrailOptions = {
  /** How long a point stays visible, in milliseconds. */
  lifetime: number;
  /** Points closer than this to the previous one are dropped. */
  minDistance: number;
  maxPoints: number;
};

export const DEFAULT_TRAIL_OPTIONS: TrailOptions = {
  lifetime: 1200,
  minDistance: 2,
  maxPoints: 256,
};

const distance = (a: TrailPoint, b: TrailPoint) =>
  Math.sqrt((a.x - b.x) ** 2 + (a.y - b.y) ** 2);

export const addPoint = (
  trail: LaserTrail,
  point: TrailPoint,
  options: TrailOptions = DEFAULT_TRAIL_OPTIONS,
): LaserTrail => {
  const last = trail.points[trail.points.length - 1];
  if (last && distance(last, point) < options.minDistance) {
    return trail;
  }

  trail.points.push(point);
  if (trail.points.length > options.maxPoints) {
    trail.points.shift();
  }
  return trail;
};

/** Opacity of a point between 1 (fresh) and 0 (expired). */
export const getPointOpacity = (
  point: TrailPoint,
  now: number,
  options: TrailOptions = DEFAULT_TRAIL_OPTIONS,
) => {
  const age = now - point.timestamp;
  return Math.max(0, 1 - age / options.lifetime);
};

export const pruneTrail = (
  trail: LaserTrail,
  now: number,
  options: TrailOptions = DEFAULT_TRAIL_OPTIONS,
): LaserTrail => ({
  ...trail,
  points: trail.points.filter(
    (point) => now - point.timestamp <= options.lifetime,
  ),
});

export const getAverageSpeed = (trail: LaserTrail) => {
  const { points } = trail;
  let travelled = 0;
  for (let i = 1; i < points.length; i++) {
    travelled += distance(points[i - 1], points[i]);
  }
  const elapsed = points[points.length - 1].timestamp - points[0].timestamp;
  return travelled / elapsed;
};

export const renderTrailLabel = (
  container: HTMLElement,
  trail: LaserTrail,
  ownerName: string,
) => {
  const label = document.createElement("span");
  label.style.color = trail.color;
  label.textContent = ownerName;
  container.replaceChildren(label);
};

export const startTrailLoop = (
  getTrails: () => LaserTrail[],
  draw: (trails: LaserTrail[]) => void,
  options: TrailOptions = DEFAULT_TRAIL_OPTIONS,
) => {
  let frame = 0;
  const tick = () => {
    const now = Date.now();
    draw(getTrails().map((trail) => pruneTrail(trail, now, options)));
    frame = requestAnimationFrame(tick);
  };

  window.addEventListener("focus", tick);
  tick();

  return () => cancelAnimationFrame(frame);
};
