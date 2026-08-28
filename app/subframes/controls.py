"""
Defines the frame which will display the controls of the application.

Author: Ivan Tranquilan
Project: Grid world search
Date Created: 28-08-2026
"""

from tkinter import ttk


class ControlsFrame(ttk.Frame):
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
