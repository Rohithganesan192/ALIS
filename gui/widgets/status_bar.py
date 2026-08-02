"""
=========================================================
ALIS Status Bar
=========================================================
"""

import customtkinter as ctk


class StatusBar(ctk.CTkFrame):

    def __init__(
        self,
        master,
        theme
    ):

        self.theme = theme

        super().__init__(
            master,
            height=30
        )

        # Store latest values
        self.state = "Ready"
        self.current_theme = "System"
        self.records = 0

        self.label = ctk.CTkLabel(
            self,
            anchor="w"
        )

        self.label.pack(
            fill="x",
            padx=10,
            pady=4
        )

        self.refresh_theme()

        self.update_status()

    # =====================================================

    def update_status(
        self,
        state=None,
        theme=None,
        records=None
    ):

        if state is not None:
            self.state = state

        if theme is not None:
            self.current_theme = theme

        if records is not None:
            self.records = records

        self.label.configure(
            text=(
                f"{self.state}"
                f"    |    "
                f"Theme : {self.current_theme}"
                f"    |    "
                f"Records : {self.records}"
            )
        )

    # =====================================================

    def refresh_theme(self):

        background = self.theme.get_color("surface")
        text = self.theme.get_color("text")

        self.configure(
            fg_color=background
        )

        self.label.configure(
            text_color=text,
            font=(
                self.theme.settings.get(
                    "font_family"
                ),
                self.theme.settings.get(
                    "font_size"
                )
            )
        )