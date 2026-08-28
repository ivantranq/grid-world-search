"""
Defines the frame which will display the controls of the application.

Author: Ivan Tranquilan
Project: Grid world search
Date Created: 28-08-2026
"""

from tkinter import ttk


class ControlsFrame(ttk.Frame):
    """Frame which will display the controls of the application.

    Args:
        ttk (Frame): Frame class of Themed TK
    """

    def __init__(self, master: ttk.Frame, **kwargs) -> None:
        """Constructor for ControlsFrame

        Args:
            master (ttk.Frame): Parent of the ControlsFrame
        """
        super().__init__(master=master, **kwargs)

    def _create_frame(self):
        """_summary_"""
