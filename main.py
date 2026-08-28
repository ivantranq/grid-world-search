"""
Main file defining the top level application window.

Author: Ivan Tranquilan
Project: Grid world search
Date Created: 25-08-2026
"""

from app.app import GridWorldSearchApplication

if __name__ == "__main__":
    app = GridWorldSearchApplication(padding=(3, 3, 12, 12))
    app.launch()
