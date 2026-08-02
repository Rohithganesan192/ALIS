import tkinter as tk
import customtkinter as ctk
from tkinter import ttk



class TopicExplorer(ttk.Frame):

    def __init__(
        self,
        parent,
        theme,
        on_question_selected,
        width=500
    ):

        super().__init__(parent, width=width)

        self.theme = theme

        self.callback = on_question_selected

        self.chatbot = None

        self.all_questions = []

        self.filtered_questions = []

        self.tooltip = None
        self.tooltip_item = None

        self.build_ui()

    # -----------------------------------------------------

    def build_ui(self):

        self.title = ttk.Label(
            self,
            style="Explorer.TLabel",
            text="Knowledge Navigator",
            font=("Segoe UI", 12, "bold")
        )

        self.title.pack(
            anchor="w",
            padx=10,
            pady=(10, 6)
        )

        self.search_var = tk.StringVar()

        self.search_var.trace_add(
            "write",
            self.on_search
        )

        self.search_entry = ttk.Entry(
            self,
            textvariable=self.search_var
        )

        self.search_entry.pack(
            fill="x",
            padx=10,
            pady=(0, 8)
        )

        container = ttk.Frame(
            self,
            style="Explorer.TFrame"
        )

        container.pack(
            fill="both",
            expand=True,
            padx=10,
            pady=(0, 10)
        )

        self.tree = ttk.Treeview(
            container,
            show="tree",
            style="Explorer.Treeview"
        )

        scrollbar = ttk.Scrollbar(
            container,
            orient="vertical",
            command=self.tree.yview
        )

        self.tree.configure(
            yscrollcommand=scrollbar.set
        )

        self.tree.pack(
            side="left",
            fill="both",
            expand=True
        )

        scrollbar.pack(
            side="right",
            fill="y"
        )

        self.tree.bind(
            "<Double-1>",
            self.on_item_double_click
        )

        self.tree.bind(
            "<Motion>",
            self.show_tooltip
        )

        self.tree.bind(
            "<Leave>",
            self.hide_tooltip
        )

        self.tooltip = None

    # -----------------------------------------------------

    def load_engine(self, chatbot):

        self.chatbot = chatbot

        self.populate_tree()

    # -----------------------------------------------------

    def populate_tree(self):

        self.tree.delete(*self.tree.get_children())

        self.all_questions.clear()

        if self.chatbot is None:
            return

        categories = self.chatbot.get_categories()

        for category in categories:

            questions = self.chatbot.get_questions_by_category(category)

            parent = self.tree.insert(
                "",
                "end",
                text=f"{category} ({len(questions)})",
                open=False
            )

            for question in questions:

                self.tree.insert(
                    parent,
                    "end",
                    text=question
                )

                self.all_questions.append(
                    (category, question)
                )

    # -----------------------------------------------------

    def on_search(self, *_):

        keyword = self.search_var.get().strip().lower()

        self.tree.delete(*self.tree.get_children())

        if keyword == "":

            self.populate_tree()

            return

        grouped = {}

        for category, question in self.all_questions:

            if keyword in question.lower():

                grouped.setdefault(
                    category,
                    []
                ).append(question)

        for category in sorted(grouped):

            parent = self.tree.insert(
                "",
                "end",
                text=f"{category} ({len(grouped[category])})",
                open=True
            )

            for question in grouped[category]:

                self.tree.insert(
                    parent,
                    "end",
                    text=question
                )

    # -----------------------------------------------------

    def on_item_double_click(self, event):

        selected = self.tree.focus()

        if not selected:
            return

        if self.tree.parent(selected) == "":
            return

        question = self.tree.item(
            selected,
            "text"
        )

        self.callback(question)

    def search(self, keyword):
        self.search_var.set(keyword)
    
    def refresh_theme(self):

        background = self.theme.get_color("surface")
        text = self.theme.get_color("text")

        self.configure(style="Explorer.TFrame")

        style = ttk.Style()

        font = (
            self.theme.settings.get("font_family"),
            self.theme.settings.get("font_size")
        )

        style.configure(
            "Explorer.TFrame",
            background=background
        )

        style.configure(
            "Explorer.TLabel",
            background=background,
            foreground=text,
            font=font
        )

        style.configure(
            "Explorer.Treeview",
            background=background,
            foreground=text,
            fieldbackground=background,
            font=font
        )

        style.map(
            "Explorer.Treeview",
            background=[("selected", self.theme.get_color("accent"))],
            foreground=[("selected", "#FFFFFF")]
        )

        self.tree.configure(
            style="Explorer.Treeview"
        )

    def show_tooltip(self, event):

        item = self.tree.identify_row(event.y)

        if not item:
            self.hide_tooltip()
            return

        if self.tree.parent(item) == "":
            self.hide_tooltip()
            return

        text = self.tree.item(item, "text")

        if self.tooltip:
            self.tooltip.destroy()

        self.tooltip = tk.Toplevel(self)

        self.tooltip.wm_overrideredirect(True)

        self.tooltip.geometry(
            f"+{event.x_root+15}+{event.y_root+10}"
        )

        label = tk.Label(
            self.tooltip,
            text=text,
            background="#ffffe0",
            relief="solid",
            borderwidth=1,
            padx=8,
            pady=4,
            justify="left",
            wraplength=450
        )

        label.pack()


    def hide_tooltip(self, event=None):

        if self.tooltip:

            self.tooltip.destroy()

            self.tooltip = None