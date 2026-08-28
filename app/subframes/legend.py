"""
Defines the frame which will display the legend.

Author: Ivan Tranquilan
Project: Grid world search
Date Created: 28-08-2026
"""

from tkinter import ttk


class LegendFrame(ttk.Frame):
    """Frame which will display the legend.

    Args:
        ttk (Frame): Frame class of Themed TK
    """

    def __init__(self, master: ttk.Frame, **kwargs) -> None:
        """Constructor for LegendFrame

        Args:
            master (ttk.Frame): Parent of the LegendFrame
        """
        super().__init__(master=master, **kwargs)

    def _create_frame(self):
        """_summary_"""
