"""
Main file defining the top level application window.

Author: Ivan Tranquilan
Project: Grid world search
Date Created: 26-08-2026
"""

from tkinter import ttk


class GridFrame(ttk.Frame):
    """_summary_

    Args:
        ttk (_type_): _description_
    """

    def __init__(self, master: ttk.Frame, **kwargs):
        """_summary_

        Args:
            master (ttk.Frame): _description_
        """
        super().__init__(master=master, **kwargs)

    def _create_grid(self, num_row: int = 10, num_col: int = 10) -> None:
        """_summary_

        Args:
            num_row (int, optional): _description_. Defaults to 10.
            num_col (int, optional): _description_. Defaults to 10.
        """
