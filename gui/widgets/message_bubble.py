"""
=========================================================
ALIS Message Bubble
=========================================================
"""

import customtkinter as ctk


class MessageBubble(ctk.CTkFrame):

    def __init__(
        self,
        master,
        theme,
        sender,
        message
    ):

        super().__init__(
            master,
            fg_color="transparent"
        )

        self.theme = theme
        self.sender = sender

        self.grid_columnconfigure(
            0,
            weight=1
        )

        is_user = sender == "You"

        bubble_color = (
            self.theme.get_color("user_bubble")
            if is_user
            else self.theme.get_color("assistant_bubble")
        )

        text_color = self.theme.get_color("text")

        if is_user:

            anchor = "e"
            title = "👤 You"

        else:

            anchor = "w"
            title = "🤖 ALIS"

        self.name = ctk.CTkLabel(

            self,

            text=title,

            text_color=text_color,

            font=(
                "Segoe UI",
                12,
                "bold"
            )
        )

        self.name.grid(

            row=0,

            column=0,

            sticky=anchor,

            padx=15,

            pady=(5, 2)
        )

        self.bubble = ctk.CTkFrame(

            self,

            fg_color=bubble_color,

            corner_radius=18,

            border_width=0
        )

        self.bubble.grid(

            row=1,

            column=0,

            sticky=anchor,

            padx=15,

            pady=(0, 8)
        )

        self.label = ctk.CTkLabel(

            self.bubble,

            text=message,

            text_color=text_color,

            justify="left",

            wraplength=900,

            anchor="w",

            font=(
                "Segoe UI",
                15
            )
        )

        self.label.pack(

            padx=22,
            pady=16
        )

        self.bind(
            "<Configure>",
            self.update_wraplength
        )
    
    def refresh_theme(self):

        is_user = self.sender == "You"

        self.bubble_color = (
            self.theme.get_color("user_bubble")
            if is_user
            else self.theme.get_color("assistant_bubble")
        )

        text = self.theme.get_color("text")

        self.name.configure(
            text_color=text
        )

        self.label.configure(
            text_color=self.theme.get_color("text"),
            font=(
                self.theme.settings.get("font_family"),
                self.theme.settings.get("font_size")
            )
        )

        self.bubble.configure(
            fg_color=self.bubble_color
        )

    def update_wraplength(self, event=None):

            width = max(400, self.winfo_width() - 120)

            self.label.configure(
                wraplength=width
            )