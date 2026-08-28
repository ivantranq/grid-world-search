"""
Main file defining the top level application window.

Author: Ivan Tranquilan
Project: Grid world search
Date Created: 26-08-2026
"""

import tkinter as tk
from tkinter import ttk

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
        self._create_frames()

    def _create_frames(self):
        """Creates the frames and lays out the grid"""
        self.grid_frame = GridFrame(master=self)

    def launch(self):
        """Run application"""
        self.root.mainloop()
