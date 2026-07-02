from __future__ import annotations

from app.core.history.history_state import HistoryState


class HistoryManager:
    """
    История изменений BookState.

    Поддерживает:

        Undo
        Redo
    """

    MAX_HISTORY = 100

    def __init__(self):

        self.undo_stack = []
        self.redo_stack = []

    # ---------------------------------------------------------

    def clear(self):

        self.undo_stack.clear()
        self.redo_stack.clear()

    # ---------------------------------------------------------

    def push(self, state):

        self.undo_stack.append(
            HistoryState(state)
        )

        if len(self.undo_stack) > self.MAX_HISTORY:
            self.undo_stack.pop(0)

        self.redo_stack.clear()

    # ---------------------------------------------------------

    def can_undo(self):

        return len(self.undo_stack) > 0

    # ---------------------------------------------------------

    def can_redo(self):

        return len(self.redo_stack) > 0

    # ---------------------------------------------------------

    def undo(self, current_state):

        if not self.can_undo():
            return None

        self.redo_stack.append(
            HistoryState(current_state)
        )

        state = self.undo_stack.pop()

        return state.restore()

    # ---------------------------------------------------------

    def redo(self, current_state):

        if not self.can_redo():
            return None

        self.undo_stack.append(
            HistoryState(current_state)
        )

        state = self.redo_stack.pop()

        return state.restore()