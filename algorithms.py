from __future__ import annotations

import ctypes
from typing import Any


# ==============================================================================
# COMMIT 3 (Problem 1): 2D Grid Without Aliasing & DynamicArray Core
# ==============================================================================


def make_grid(rows: int, cols: int, fill: Any = 0) -> list[list[Any]]:
    """Return a 2D grid (list of lists) with `rows` rows and `cols` columns."""
    return [[fill for _ in range(cols)] for _ in range(rows)]


class DynamicArray:
    """A dynamic array using ctypes.py_object."""

    def __init__(self) -> None:
        self._n: int = 0
        self._capacity: int = 1
        self._A = self._make_array(self._capacity)

    def __len__(self) -> int:
        return self._n

    def _make_array(self, c: int) -> Any:
        return (c * ctypes.py_object)()

    def __getitem__(self, k: int) -> Any:
        if k < 0:
            k += self._n

        if k < 0 or k >= self._n:
          raise IndexError("invalid index")

        return self._A[k]

    def append(self, obj: Any) -> None:
        if self._n == self._capacity:
            self._resize(2 * self._capacity)

        self._A[self._n] = obj
        self._n += 1

    def _resize(self, c: int) -> None:
        B = self._make_array(c)

        for k in range(self._n):
            B[k] = self._A[k]

        self._A = B
        self._capacity = c

    # --- Commit 4 (Problem 2: insert & pop with shrinking) ---

    def insert(self, k: int, value: Any) -> None:
        """Insert value at index k, shifting subsequent elements right."""

        if k < 0 or k > self._n:
            raise IndexError("invalid index")

        if self._n == self._capacity:
            self._resize(2 * self._capacity)

        for j in range(self._n, k, -1):
            self._A[j] = self._A[j - 1]

        self._A[k] = value
        self._n += 1

    def pop(self) -> Any:
        if self._n == 0:
            raise IndexError("pop from empty DynamicArray")

        value = self._A[self._n - 1]

        self._A[self._n - 1] = None

        self._n -= 1

        if (
            0 < self._n < self._capacity // 4
            and self._capacity > 1
        ):
           self._resize(self._capacity // 2)

        return value


# ==============================================================================
# COMMIT 5 (Problem 3): Stable In-Place Insertion Sort
# ==============================================================================


    def sort_records_insertion(records: list[tuple[Any, ...]], key_index: int = 0) -> None:
        """Sort records using stable in-place insertion sort."""

        for i in range(1, len(records)):
            current = records[i]
            cur_key = current[key_index]

            j = i - 1

            while j >= 0 and records[j][key_index] > cur_key:
                records[j + 1] = records[j]
                j -= 1

            records[j + 1] = current