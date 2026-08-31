"""
Defines the frame which will display the available algorithms
and current algorithm seleted.

Author: Ivan Tranquilan
Project: Grid world search
Date Created: 28-08-2026
"""

import tkinter as tk
from tkinter import ttk


class AlgorithmFrame(ttk.Frame):
    """Frame which will display the available algorithms
    and current algorithm seleted.

    Args:
        ttk (Frame): Frame class of Themed TK
    """

    def __init__(self, master: ttk.Frame, **kwargs) -> None:
        """Constructor for AlgorithmFrame

        Args:
            master (ttk.Frame): Parent of the AlgorithmFrame
        """
        super().__init__(master=master, **kwargs)
        self.grid(column=0, row=0, sticky=(tk.N,))

        self._create_frame()

    def _create_frame(self):
        """_summary_"""
        self.label = ttk.Label(self, text="Algorithm")
        self.label.grid(column=0, row=0, sticky=(tk.N, tk.S, tk.W, tk.E))
