"""
Defines the frame which will display the statistics of the
search algorithm.

Author: Ivan Tranquilan
Project: Grid world search
Date Created: 28-08-2026
"""

from tkinter import ttk


class StatsFrame(ttk.Frame):
    """Frame which will display the statistics of the
    search algorithm.

    Args:
        ttk (Frame): Frame class of Themed TK
    """

    def __init__(self, master: ttk.Frame, **kwargs) -> None:
        """Constructor for StatsFrame

        Args:
            master (ttk.Frame): Parent of the StatsFrame
        """
        super().__init__(master=master, **kwargs)

    def _create_frame(self):
        """_summary_"""
