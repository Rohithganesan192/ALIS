import customtkinter as ctk


class RelatedQuestions(ctk.CTkFrame):

    def __init__(self, master, on_question):

        super().__init__(master)

        self.on_question = on_question

        self.title = ctk.CTkLabel(
            self,
            text="Suggested Questions",
            font=("Segoe UI", 16, "bold")
        )

        self.title.pack(
            anchor="w",
            padx=5,
            pady=(5, 10)
        )

        self.container = ctk.CTkFrame(
            self,
            height=140,
            fg_color="transparent"
        )

        self.container.pack(
            fill="x",
            expand=False
        )

    def clear(self):

        for widget in self.container.winfo_children():
            widget.destroy()

    def update_questions(self, questions):

        self.clear()

        if not questions:
            return

        for question in questions:

            button = ctk.CTkButton(
                self.container,
                text=question,
                anchor="w",
                height=36,
                command=lambda q=question: self.single_click(q)
            )

            button.pack(
                fill="x",
                padx=5,
                pady=3
            )

            button.bind(
                "<Double-Button-1>",
                lambda e, q=question: self.double_click(q)
            )

    def single_click(self, question):

        self.on_question(question, False)

    def double_click(self, question):

        self.on_question(question, True)