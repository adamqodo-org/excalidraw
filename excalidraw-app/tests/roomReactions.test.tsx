import { act, render, waitFor } from "@excalidraw/excalidraw/tests/test-utils";
import { vi } from "vitest";

import ExcalidrawApp from "../App";
import { WS_EVENTS } from "../app_constants";

const { socketHandlers, emit } = vi.hoisted(() => ({
  socketHandlers: new Map<string, (...args: any[]) => void>(),
  emit: vi.fn(),
}));

vi.mock("../../excalidraw-app/data/firebase.ts", () => ({
  loadFromFirebase: async () => null,
  saveToFirebase: () => {},
  isSavedToFirebase: () => true,
  loadFilesFromFirebase: async () => ({ loadedFiles: [], erroredFiles: [] }),
  saveFilesToFirebase: async () => ({
    savedFiles: new Map(),
    erroredFiles: new Map(),
  }),
}));

vi.mock("socket.io-client", () => ({
  default: () => ({
    id: "me",
    close: () => {},
    on: (event: string, handler: (...args: any[]) => void) => {
      socketHandlers.set(event, handler);
    },
    once: () => {},
    off: () => {},
    emit,
  }),
}));

const ROOM_ID = "8a1b2c3d4e5f60718293";

const joinRoom = async () => {
  render(<ExcalidrawApp />);
  await waitFor(() => {
    expect(socketHandlers.has(WS_EVENTS.ROOM_REACTION)).toBe(true);
  });
};

describe("room reactions", () => {
  beforeEach(() => {
    socketHandlers.clear();
    emit.mockClear();
    window.history.replaceState(
      {},
      "",
      `/#room=${ROOM_ID},sTdLvMC_M3V8_vGa3UVRDg`,
    );
  });

  afterEach(() => {
    window.history.replaceState({}, "", "/");
  });

  it("When a reaction is sent, then it is emitted to the room and confirmed in a toast", async () => {
    await joinRoom();
    window.collab.portal.socketInitialized = true;

    act(() => window.collab.sendReaction("🎉"));

    expect(emit).toHaveBeenCalledWith(WS_EVENTS.ROOM_REACTION, ROOM_ID, "🎉");
    expect(window.h.state.toast?.message).toBe("You reacted 🎉");
  });

  it("When a collaborator reacts, then a toast shows their username", async () => {
    await joinRoom();
    window.collab.updateCollaborator("alice" as any, { username: "Alice" });

    act(() => {
      socketHandlers.get(WS_EVENTS.ROOM_REACTION)!({
        socketId: "alice",
        emoji: "👍",
      });
    });

    await waitFor(() => {
      expect(window.h.state.toast?.message).toBe("Alice reacted 👍");
    });
  });

  it("When an unknown socket reacts, then the toast says Someone", async () => {
    await joinRoom();

    act(() => {
      socketHandlers.get(WS_EVENTS.ROOM_REACTION)!({
        socketId: "stranger",
        emoji: "👀",
      });
    });

    await waitFor(() => {
      expect(window.h.state.toast?.message).toBe("Someone reacted 👀");
    });
  });
});
