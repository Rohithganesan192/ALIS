"""
Main GUI for ALIS.
"""

import customtkinter as ctk
from pathlib import Path
import sys
import tkinter as tk
from gui.chatbot_engine import ChatbotEngine
from gui.settings_manager import SettingsManager
from gui.theme_manager import ThemeManager

from gui.widgets.chat_area import ChatArea
from gui.widgets.toolbar import Toolbar
from gui.widgets.status_bar import StatusBar
from gui.widgets.topic_explorer import TopicExplorer
from gui.widgets.settings_dialog import SettingsDialog


class ALISApp(ctk.CTk):

    def __init__(self):
        super().__init__()

        try:
            if getattr(sys, "frozen", False):
                base_path = Path(sys.executable).parent
            else:
                base_path = Path(__file__).resolve().parent.parent

            icon_path = base_path / "assets" / "icons" / "ALIS.ico"

            print(icon_path)
            print(icon_path.exists())
            
            if icon_path.exists():
                self.iconbitmap(icon_path)
        except Exception:
            pass

        self.title("Assembly Line Information System (ALIS)")
        self.geometry("1500x850")

        # ----------------------------
        # Managers
        # ----------------------------

        self.settings = SettingsManager()

        self.theme = ThemeManager(
            self.settings
        )

        self.theme.apply()

        # ----------------------------
        # Engine
        # ----------------------------

        self.engine = ChatbotEngine()

        # ----------------------------
        # Grid
        # ----------------------------

        self.grid_rowconfigure(1, weight=1)

        self.grid_columnconfigure(0, weight=0)
        self.grid_columnconfigure(1, weight=3)

        # ----------------------------
        # Toolbar
        # ----------------------------

        self.toolbar = Toolbar(
            self,
            self.theme,
            on_settings=self.open_settings
        )

        self.toolbar.grid(
            row=0,
            column=0,
            columnspan=2,
            sticky="ew",
            padx=10,
            pady=(10, 5)
        )

        # ----------------------------
        # Draggable Workspace
        # ----------------------------

        self.workspace = tk.PanedWindow(
            self,
            orient=tk.HORIZONTAL,
            sashrelief=tk.RAISED,
            sashwidth=6
        )

        self.workspace.grid(
            row=1,
            column=0,
            columnspan=2,
            sticky="nsew",
            padx=10,
            pady=5
        )

        # Left Panel
        self.navigator = TopicExplorer(
            self.workspace,
            self.theme,
            lambda q: None,
            width=420
        )

        # Right Panel
        self.chat = ChatArea(
            self.workspace,
            self.engine,
            self.theme
        )

        # Now connect callback correctly
        self.navigator.callback = self.chat.ask_question

        self.workspace.add(
            self.navigator,
            minsize=250
        )

        self.workspace.add(
            self.chat,
            minsize=700
        )

        self.navigator.load_engine(
            self.engine
        )

        self.toolbar.set_search_callback(
            self.navigator.search
        )

        self.toolbar.set_search_callback(
            self.navigator.search
        )

        
        # ----------------------------
        # Status Bar
        # ----------------------------

        self.status = StatusBar(
            self,
            self.theme
        )

        self.status.grid(
            row=2,
            column=0,
            columnspan=2,
            sticky="ew",
            padx=10,
            pady=(0, 10)
        )

        self.refresh_status()

    # ===================================================

    def refresh_status(self):

        self.status.update_status(

            state="Ready",

            theme=self.settings.get(
                "theme"
            ),

            records=len(
                self.engine.get_dataset()
            )
        )
    
    def refresh_theme(self):

        self.theme.apply()

        self.toolbar.refresh_theme()

        self.chat.refresh_theme()

        self.status.refresh_theme()

        self.navigator.refresh_theme()

        self.refresh_status()

    # ===================================================

    def ask_from_topic(self, question):

        self.chat.input_box.delete(
            0,
            "end"
        )

        self.chat.input_box.insert(
            0,
            question
        )

        self.chat.send_message()

    # ===================================================

    def open_settings(self):

        dialog = SettingsDialog(
            self,
            self.settings,
            self.theme
        )

        self.wait_window(dialog)

        self.refresh_theme()


if __name__ == "__main__":

    app = ALISApp()

    app.mainloop()