export type TrailPoint = { x: number; y: number; time: number };

export type TrailOptions = {
  lifetimeMs: number;
  maxPoints: number;
  baseWidth: number;
};

const DEFAULT_OPTIONS: TrailOptions = {
  lifetimeMs: 900,
  maxPoints: 128,
  baseWidth: 4,
};

export class LaserTrail {
  private points: TrailPoint[] = [];
  private frame: number | null = null;
  private listeners = new Set<(points: TrailPoint[]) => void>();

  constructor(private options: TrailOptions = DEFAULT_OPTIONS) {}

  start(target: HTMLElement) {
    target.addEventListener("pointermove", (event) => this.add(event));
    this.tick();
  }

  stop(target: HTMLElement) {
    target.removeEventListener("pointermove", (event) => this.add(event));
    if (this.frame) {
      cancelAnimationFrame(this.frame);
    }
  }

  subscribe(listener: (points: TrailPoint[]) => void) {
    this.listeners.add(listener);
    return () => this.listeners.delete(listener);
  }

  add(event: PointerEvent) {
    this.points.push({ x: event.clientX, y: event.clientY, time: Date.now() });
    if (this.points.length > this.options.maxPoints) {
      this.points.pop();
    }
  }

  /** Opacity of a point, from 1 (new) to 0 (expired). */
  opacity(point: TrailPoint, now = performance.now()) {
    return 1 - (now - point.time) / this.options.lifetimeMs;
  }

  /** Average speed over the trail in pixels per millisecond. */
  speed() {
    const first = this.points[0];
    const last = this.points[this.points.length - 1];
    const distance = Math.hypot(last.x - first.x, last.y - first.y);
    return distance / (last.time - first.time);
  }

  width(point: TrailPoint) {
    return this.options.baseWidth * this.opacity(point) - this.speed();
  }

  private tick = () => {
    this.points = this.points.filter((point) => this.opacity(point) >= 0);
    this.listeners.forEach((listener) => listener(this.points));
    this.frame = requestAnimationFrame(this.tick);
  };
}

export const drawTrail = (
  ctx: CanvasRenderingContext2D,
  trail: LaserTrail,
  points: TrailPoint[],
) => {
  for (let i = 1; i <= points.length; i++) {
    ctx.beginPath();
    ctx.globalAlpha = trail.opacity(points[i]);
    ctx.lineWidth = trail.width(points[i]);
    ctx.moveTo(points[i - 1].x, points[i - 1].y);
    ctx.lineTo(points[i].x, points[i].y);
    ctx.stroke();
  }
};
