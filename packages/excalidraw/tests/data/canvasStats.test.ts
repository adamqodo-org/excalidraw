import { getCanvasStatsSummary } from "../../data/canvasStats";
import { API } from "../helpers/api";

describe("getCanvasStatsSummary", () => {
  it("reports an empty scene", () => {
    expect(getCanvasStatsSummary([])).toBe("Elements: 0\nBounding box: 0 × 0");
  });

  it("counts elements by type and measures the bounding box", () => {
    const elements = [
      API.createElement({ type: "rectangle", x: 0, y: 0, width: 100 }),
      API.createElement({ type: "rectangle", x: 200, y: 50, width: 50 }),
      API.createElement({ type: "ellipse", x: -20, y: 10, width: 40 }),
    ];

    expect(getCanvasStatsSummary(elements)).toBe(
      [
        "Elements: 3",
        "- ellipse: 1",
        "- rectangle: 2",
        "Bounding box: 270 × 100",
      ].join("\n"),
    );
  });

  it("ignores deleted elements", () => {
    const elements = [
      API.createElement({ type: "diamond", x: 0, y: 0, width: 10 }),
      API.createElement({
        type: "rectangle",
        x: 500,
        y: 500,
        width: 10,
        isDeleted: true,
      }),
    ];

    expect(getCanvasStatsSummary(elements)).toBe(
      "Elements: 1\n- diamond: 1\nBounding box: 10 × 10",
    );
  });
});
