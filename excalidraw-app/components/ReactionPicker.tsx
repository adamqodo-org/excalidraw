import { EVENT, KEYS } from "@excalidraw/common";
import { useOutsideClick } from "@excalidraw/excalidraw/hooks/useOutsideClick";
import { t } from "@excalidraw/excalidraw/i18n";
import { useEffect, useRef, useState } from "react";

import { ROOM_REACTIONS } from "../app_constants";

import "./ReactionPicker.scss";

import type { Reaction } from "../app_constants";

export const ReactionPicker = ({
  onReact,
}: {
  onReact: (emoji: Reaction) => void;
}) => {
  const [isOpen, setIsOpen] = useState(false);
  const containerRef = useRef<HTMLDivElement>(null);
  const triggerRef = useRef<HTMLButtonElement>(null);

  useOutsideClick(containerRef, () => setIsOpen(false));

  useEffect(() => {
    if (!isOpen) {
      return;
    }
    const onKeyDown = (event: KeyboardEvent) => {
      if (event.key === KEYS.ESCAPE) {
        // keep the editor from also handling this Escape
        event.stopImmediatePropagation();
        setIsOpen(false);
        triggerRef.current?.focus();
      }
    };
    document.addEventListener(EVENT.KEYDOWN, onKeyDown, { capture: true });
    return () =>
      document.removeEventListener(EVENT.KEYDOWN, onKeyDown, {
        capture: true,
      });
  }, [isOpen]);

  return (
    <div className="reaction-picker" ref={containerRef}>
      <button
        ref={triggerRef}
        type="button"
        className="reaction-picker__trigger"
        title={t("labels.sendReaction")}
        aria-label={t("labels.sendReaction")}
        aria-expanded={isOpen}
        onClick={() => setIsOpen(!isOpen)}
      >
        🙂
      </button>
      {isOpen && (
        <div
          className="reaction-picker__menu"
          role="group"
          aria-label={t("labels.sendReaction")}
        >
          {ROOM_REACTIONS.map((emoji) => (
            <button
              key={emoji}
              type="button"
              className="reaction-picker__option"
              onClick={() => {
                onReact(emoji);
                setIsOpen(false);
                triggerRef.current?.focus();
              }}
            >
              {emoji}
            </button>
          ))}
        </div>
      )}
    </div>
  );
};
