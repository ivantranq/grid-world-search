"""
Main file defining the top level application window.

Author: Ivan Tranquilan
Project: Grid world search
Date Created: 26-08-2026
"""

import tkinter as tk
from tkinter import ttk

from subframes.algorithm import AlgorithmFrame
from subframes.grid import GridFrame


class GridWorldSearchApplication(ttk.Frame):
    """
    Top level application window of Grid World Search
    """

    def __init__(self, title="Grid World Search", **kwargs):
        """Constructor. Creates the root window and a runs the init of a Frame.

        Args:
            title (str, optional): Title of application. Defaults to "Grid World Search".
        """
        self.root = tk.Tk()
        self.root.title = title

        super().__init__(master=self.root, **kwargs)

        self.grid(column=0, row=0, sticky=(tk.N, tk.W, tk.E, tk.S))

        self.left_half = ttk.Frame(master=self)
        self.left_half.grid(column=0, row=0, sticky=(tk.N, tk.W, tk.S))

        self.right_half = ttk.Frame(master=self)
        self.right_half.grid(column=1, row=0, sticky=(tk.N, tk.E, tk.S))

        self._create_frames()

    def _create_frames(self):
        """Creates the frames and lays out the grid"""
        self.grid_frame = GridFrame(master=self.left_half)
        self.algorithm_frame = AlgorithmFrame(master=self.right_half)

    def launch(self):
        """Run application"""
        self.root.mainloop()
