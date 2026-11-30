import { CaptureUpdateAction } from "@excalidraw/element";

import { copyTextToSystemClipboard } from "../clipboard";
import { abacusIcon } from "../components/icons";
import { getCanvasStatsSummary } from "../data/canvasStats";
import { t } from "../i18n";

import { register } from "./register";

export const actionCopyCanvasStats = register({
  name: "copyCanvasStats",
  label: "labels.copyCanvasStats",
  icon: abacusIcon,
  viewMode: true,
  trackEvent: { category: "menu" },
  perform: async (elements) => {
    try {
      await copyTextToSystemClipboard(getCanvasStatsSummary(elements));
    } catch (error: any) {
      return {
        appState: { errorMessage: error.message },
        captureUpdate: CaptureUpdateAction.EVENTUALLY,
      };
    }

    return {
      appState: {
        toast: { message: t("toast.canvasStatsCopied"), closable: true },
      },
      captureUpdate: CaptureUpdateAction.EVENTUALLY,
    };
  },
});
