from __future__ import annotations

from copy import deepcopy

from app.models.book_state import BookState


class HistoryState:
    """
    Один снимок состояния книги.

    Хранит полную копию BookState.
    """

    def __init__(self, state: BookState):

        self.state = deepcopy(state)

    # ---------------------------------------------------------

    def restore(self) -> BookState:

        return deepcopy(self.state)