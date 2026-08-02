"""
=========================================================
ALIS Toolbar
=========================================================
"""

import customtkinter as ctk


class Toolbar(ctk.CTkFrame):

    def __init__(
        self,
        master,
        theme,
        on_settings=None
    ):

        self.theme = theme

        super().__init__(
            master,
            height=50
        )

        self.search_callback = None

        self.grid_columnconfigure(
            2,
            weight=1
        )

        self.build(
            on_settings
        )

        self.refresh_theme()

    # =====================================================

    def build(
        self,
        on_settings
    ):

        self.logo = ctk.CTkLabel(

            self,

            text="ALIS",

            font=(
                "Segoe UI",
                22,
                "bold"
            )
        )

        self.logo.grid(

            row=0,

            column=0,

            padx=(15, 25),

            pady=10
        )

        

        self.settings = ctk.CTkButton(

            self,

            text="Settings",

            width=120,

            command=on_settings
        )

        self.settings.grid(

            row=0,

            column=1,

            padx=5
        )

        

        

        self.search = ctk.CTkEntry(

            self,

            width=320,

            placeholder_text="Search knowledge base..."
        )

        self.search.grid(

            row=0,

            column=2,

            padx=15,

            sticky="e"
        )

        self.search.bind(
            "<KeyRelease>",
            self.on_search
        )

    # =====================================================

    def refresh_theme(self):

        text = self.theme.get_color("text")

        button = self.theme.get_color("button")

        hover = self.theme.get_color("button_hover")

        background = self.theme.get_color("surface")

        self.configure(
            fg_color=background
        )

        self.logo.configure(
            text_color=text
        )

        buttons = [

            self.settings

        ]

        for btn in buttons:

            btn.configure(

                fg_color=button,

                hover_color=hover,

                text_color="white"
            )

        self.search.configure(

            text_color=text,

            fg_color=self.theme.get_color("background"),

            border_color=button,

            placeholder_text_color=text
        )

    # =====================================================

    def set_search_callback(
        self,
        callback
    ):

        self.search_callback = callback

    # =====================================================

    def on_search(
        self,
        event=None
    ):

        if self.search_callback:

            self.search_callback(

                self.search.get()

            )