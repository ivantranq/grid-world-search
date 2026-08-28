"""
Defines the frame which will display the available algorithms
and current algorithm seleted.

Author: Ivan Tranquilan
Project: Grid world search
Date Created: 28-08-2026
"""

from tkinter import ttk


class AlgirthmFrame(ttk.Frame):
    """Frame which will display the available algorithms
    and current algorithm seleted.

    Args:
        ttk (Frame): Frame class of Themed TK
    """

    def __init__(self, master: ttk.Frame, **kwargs) -> None:
        """Constructor for AlgirthmFrame

        Args:
            master (ttk.Frame): Parent of the AlgirthmFrame
        """
        super().__init__(master=master, **kwargs)

    def _create_frame(self):
        """_summary_"""
