import customtkinter as ctk



class SettingsDialog(ctk.CTkToplevel):

    def __init__(
        self,
        parent,
        settings_manager,
        theme_manager
    ):

        super().__init__(parent)

        self.settings = settings_manager
        self.theme_manager = theme_manager

        self.title("ALIS Settings")

        self.geometry("560x900")

        self.resizable(True, False)

        self.grab_set()

        self.build_ui()

    def build_ui(self):

        ctk.CTkLabel(
            self,
            text="ALIS Settings",
            font=("Segoe UI",22,"bold")
        ).pack(
            pady=(20,15)
        )

        # -----------------------------

        ctk.CTkLabel(
            self,
            text="Theme"
        ).pack(
            anchor="w",
            padx=30
        )

        self.theme_box = ctk.CTkComboBox(
            self,
            values=self.theme_manager.get_themes()
        )

        self.theme_box.pack(
            fill="x",
            padx=30,
            pady=(5,15)
        )

        self.theme_box.set(
            self.settings.get("theme")
        )

        # -----------------------------

        ctk.CTkLabel(
            self,
            text="Theme Preset"
        ).pack(
            anchor="w",
            padx=30
        )

        self.preset_box = ctk.CTkComboBox(
            self,
            values=self.theme_manager.get_presets()
        )

        self.preset_box.pack(
            fill="x",
            padx=30,
            pady=(5,15)
        )

        self.preset_box.set(
            self.settings.get("theme_preset")
        )

        # -----------------------------

        ctk.CTkLabel(
            self,
            text="Font Family"
        ).pack(
            anchor="w",
            padx=30
        )

        self.font_box = ctk.CTkComboBox(
            self,
            values=[
                "Segoe UI",
                "Arial",
                "Calibri",
                "Consolas",
                "Times New Roman"
            ]
        )

        self.font_box.pack(
            fill="x",
            padx=30,
            pady=(5,15)
        )

        self.font_box.set(
            self.settings.get("font_family")
        )

        # -----------------------------

        ctk.CTkLabel(
            self,
            text="Font Size"
        ).pack(
            anchor="w",
            padx=30
        )

        self.size_box = ctk.CTkComboBox(
            self,
            values=[
                "10","12","14","16",
                "18","20","22"
            ]
        )

        self.size_box.pack(
            fill="x",
            padx=30,
            pady=(5,15)
        )

        self.size_box.set(
            str(
                self.settings.get(
                    "font_size"
                )
            )
        )

        

        # -----------------------------
        

        frame = ctk.CTkFrame(
            self,
            fg_color="transparent"
        )

        frame.pack(
            fill="x",
            padx=25
        )

        

        ctk.CTkButton(
            frame,
            text="Apply",
            command=self.apply
        ).pack(
            side="right",
            padx=5
        )

        ctk.CTkButton(
            frame,
            text="Cancel",
            command=self.destroy
        ).pack(
            side="right",
            padx=5
        )


    def apply(self):

        self.settings.set(
            "theme",
            self.theme_box.get()
        )

        self.settings.set(
            "theme_preset",
            self.preset_box.get()
        )

        self.settings.set(
            "font_family",
            self.font_box.get()
        )

        self.settings.set(
            "font_size",
            int(
                self.size_box.get()
            )
        )

        self.theme_manager.apply()

        if hasattr(self.master, "refresh_theme"):
            self.master.refresh_theme()
        elif hasattr(self.master, "refresh_status"):
            self.master.refresh_status()

        self.destroy()