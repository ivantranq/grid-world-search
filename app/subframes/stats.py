"""
Defines the frame which will display the statistics of the
search algorithm.

Author: Ivan Tranquilan
Project: Grid world search
Date Created: 28-08-2026
"""

from tkinter import ttk


class StatsFrame(ttk.Frame):
    """_summary_

    Args:
        ttk (_type_): _description_
    """

    def __init__(self, master: ttk.Frame, **kwargs) -> None:
        """_summary_

        Args:
            master (ttk.Frame): _description_
        """
        super().__init__(master=master, **kwargs)

    def _create_frame(self):
        """_summary_"""
