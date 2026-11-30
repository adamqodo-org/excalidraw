import { t } from "@excalidraw/excalidraw/i18n";
import { useState } from "react";

import { ROOM_REACTIONS } from "../app_constants";

import "./ReactionPicker.scss";

import type { Reaction } from "../app_constants";

export const ReactionPicker = ({
  onReact,
}: {
  onReact: (emoji: Reaction) => void;
}) => {
  const [isOpen, setIsOpen] = useState(false);

  return (
    <div className="reaction-picker">
      <button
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
        <div className="reaction-picker__menu" role="menu">
          {ROOM_REACTIONS.map((emoji) => (
            <button
              key={emoji}
              type="button"
              role="menuitem"
              className="reaction-picker__option"
              onClick={() => {
                onReact(emoji);
                setIsOpen(false);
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
