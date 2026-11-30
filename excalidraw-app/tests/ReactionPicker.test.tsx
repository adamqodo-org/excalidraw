import { KEYS } from "@excalidraw/common";
import { fireEvent, render, screen } from "@testing-library/react";
import { vi } from "vitest";

import { ReactionPicker } from "../components/ReactionPicker";

const openPicker = () => {
  const onReact = vi.fn();
  render(<ReactionPicker onReact={onReact} />);
  const trigger = screen.getByRole("button", { name: "Send a reaction" });
  fireEvent.click(trigger);
  return { onReact, trigger };
};

describe("ReactionPicker", () => {
  it("When a reaction is picked, then it is sent, the menu closes and focus returns to the button", () => {
    const { onReact, trigger } = openPicker();

    fireEvent.click(screen.getByRole("button", { name: "🎉" }));

    expect(onReact).toHaveBeenCalledWith("🎉");
    expect(screen.queryByRole("group")).toBeNull();
    expect(document.activeElement).toBe(trigger);
  });

  it("When Escape is pressed, then the menu closes and focus returns to the button", () => {
    const { trigger } = openPicker();

    fireEvent.keyDown(document, { key: KEYS.ESCAPE });

    expect(screen.queryByRole("group")).toBeNull();
    expect(document.activeElement).toBe(trigger);
  });

  it("When someone clicks outside the picker, then the menu closes", () => {
    openPicker();

    fireEvent.pointerDown(document.body);

    expect(screen.queryByRole("group")).toBeNull();
  });

  it("When the menu is open, then its options are a labelled group, not a menu", () => {
    openPicker();

    expect(screen.getByRole("group", { name: "Send a reaction" })).toBeTruthy();
    expect(screen.queryByRole("menu")).toBeNull();
  });
});
