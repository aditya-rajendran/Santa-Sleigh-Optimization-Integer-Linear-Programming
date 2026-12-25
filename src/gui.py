"""P4 | Gui"""
import tkinter as tk
from tkinter import ttk
from .contracts import Child, Result


class SleighApp(tk.Tk):
    def __init__(self) -> None:
        super().__init__()
        self.title("Santa's Sleigh")
        self.children_data: list[Child] = []
        # TODO P4 | Replace this starter label with the form, Treeview and buttons.
        ttk.Label(self, text="Santa's Sleigh • P4 starter", padding=32).pack()

    def add_child(self) -> None:
        """TODO P4 | Convert inputs to numbers, call P2 validation, append and refresh."""
        raise NotImplementedError("P4 | add_child")

    def edit_child(self) -> None:
        """TODO P4 | Replace the selected row after validation."""
        raise NotImplementedError("P4 | edit_child")

    def remove_child(self) -> None:
        """TODO P4 | Remove by row index so duplicate names work."""
        raise NotImplementedError("P4 | remove_child")

    def load_example(self) -> None:
        """TODO P4 | Load data/children.csv without IDs and set limits to 20 kg and 100 L."""
        raise NotImplementedError("P4 | load_example")

    def optimize_sleigh(self) -> None:
        """TODO P4 | Call P3 optimize in a worker. Handle errors and update Tk on the main thread."""
        raise NotImplementedError("P4 | optimize_sleigh")

    def display_results(self, result: Result) -> None:
        """TODO P4 | Map C1 to the first submitted row and show all totals and selections."""
        raise NotImplementedError("P4 | display_results")

    def reset(self) -> None:
        """TODO P4 | Clear children, form, table and stale results."""
        raise NotImplementedError("P4 | reset")
