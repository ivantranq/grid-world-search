"""
Main file defining the top level application window.

Author: Ivan Tranquilan
Project: Grid world search
Date Created: 25-08-2026
"""

import tkinter as tk
from tkinter import ttk


class GridWorldSearchApplication(ttk.Frame):
    """
    Top level application window of Grid World Search
    """

    def __init__(self, title="Grid World Search"):
        """_summary_

        Args:
            title (str, optional): _description_. Defaults to "Grid World Search".
            master (_type_, optional): _description_. Defaults to None.
        """
        self.root = tk.Tk()
        self.root.title = title

        self.frame = super().__init__(master=self.root)

    def create_widgets(self):
        pass
