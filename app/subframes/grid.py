"""
Defines the frame which will display the grid

Author: Ivan Tranquilan
Project: Grid world search
Date Created: 26-08-2026
"""

import tkinter as tk
from tkinter import ttk


class GridFrame(ttk.Frame):
    """Frame which will display the grid

    Args:
        ttk (Frame): Frame class of Themed TK
    """

    def __init__(self, master: ttk.Frame, **kwargs):
        """Constructor for GridFrame

        Args:
            master (ttk.Frame): Parent of the GridFrame
        """
        super().__init__(master=master, **kwargs)
        self.grid(column=0, row=0, sticky=(tk.N, tk.W, tk.S, tk.E))
        self._create_grid()

    def _create_grid(self, num_row: int = 10, num_col: int = 10) -> None:
        """_summary_

        Args:
            num_row (int, optional): _description_. Defaults to 10.
            num_col (int, optional): _description_. Defaults to 10.
        """
        self.label = ttk.Label(self, text="Grid")
        self.label.grid(column=0, row=0, sticky=(tk.N, tk.S, tk.W, tk.E))
