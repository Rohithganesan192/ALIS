"""
=========================================================
ALIS - Chat Area Widget
=========================================================
"""

import customtkinter as ctk
from gui.widgets.related_questions import RelatedQuestions
from gui.widgets.message_bubble import MessageBubble
from gui.chatbot_engine import ChatbotEngine

class ChatArea(ctk.CTkFrame):

    def __init__(
        self,
        master,
        engine,
        theme
    ):

        super().__init__(master)

        self.engine = engine
        self.theme = theme

        self.create_widgets()
    
    def refresh_theme(self):

        text = self.theme.get_color("text")

        background = self.theme.get_color("background")

        button = self.theme.get_color("button")

        hover = self.theme.get_color("button_hover")

        self.configure(
            fg_color=background
        )

        self.chat_container.configure(
            fg_color=background
        )

        self.input_box.configure(
            placeholder_text_color=self.theme.get_color("text")
        )
        
        self.heading.configure(
            text_color=text,
            font=(
                self.theme.settings.get("font_family"),
                24,
                "bold"
            )
        )

        buttons = [
            self.safety_btn,
            self.equipment_btn,
            self.emergency_btn,
            self.roles_btn,
            self.send_button
        ]

        for btn in buttons:

            btn.configure(
                fg_color=button,
                hover_color=hover,
                text_color="white"
            )

        self.input_box.configure(
            text_color=text,
            fg_color=background,
            border_color=button
        )

        for child in self.chat_container.winfo_children():

            if hasattr(child, "refresh_theme"):

                child.refresh_theme()

    # ======================================================
    # Create UI
    # ======================================================

    def create_widgets(self):

        self.grid_columnconfigure(0, weight=1)

        self.grid_rowconfigure(0, weight=0)
        self.grid_rowconfigure(1, weight=1)
        self.grid_rowconfigure(2, weight=0)
        self.grid_rowconfigure(3, weight=0)
        self.grid_rowconfigure(4, weight=0)

        # ---------------- Heading ----------------

        self.heading = ctk.CTkLabel(
            self,
            text="ALIS Chat Assistant",
            font=("Segoe UI", 26, "bold")
        )

        self.heading.grid(
            row=0,
            column=0,
            sticky="ew",
            pady=(20, 10)
        )

# ---------------- Chat History ----------------

        self.chat_container = ctk.CTkScrollableFrame(
            self,
            corner_radius=10
        )

        self.chat_container.grid(
            row=1,
            column=0,
            sticky="nsew",
            padx=20
        )

        self.chat_container.grid_columnconfigure(
            0,
            weight=1
        )

        self.message_count = 0

        welcome = MessageBubble(
            self.chat_container,
            self.theme,
            "ALIS",
            "Welcome to Assembly Line Information System.\n\nAsk any question related to the assembly shop."
        )

        welcome.grid(
            row=self.message_count,
            column=0,
            sticky="ew",
            padx=10,
            pady=5
        )

        self.message_count += 1

        # ---------------- Quick Actions ----------------

        actions = ctk.CTkFrame(
            self,
            fg_color="transparent"
        )

        actions.grid(
            row=2,
            column=0,
            sticky="ew",
            padx=20,
            pady=(10, 5)
        )

        for i in range(4):
            actions.grid_columnconfigure(i, weight=1)

        self.safety_btn = ctk.CTkButton(
            actions,
            text="🦺 Safety",
            command=lambda: self.load_quick_question(
                "What PPE should be worn in the assembly shop?"
            )
        )

        self.safety_btn.grid(
            row=0,
            column=0,
            padx=5
        )

        self.equipment_btn=ctk.CTkButton(
            actions,
            text="🛠 Equipment",
            command=lambda:
            self.load_quick_question(
                "What tools are used in assembly?"
            )
        )
        self.equipment_btn.grid(
            row=0, 
            column=1, 
            padx=5
        )

        self.emergency_btn=ctk.CTkButton(
            actions,
            text="⚠ Emergency",
            command=lambda:
            self.load_quick_question(
                "What should I do during an emergency?"
            )
        )
        self.emergency_btn.grid(
            row=0,
            column=2,
            padx=5
        )

        self.roles_btn=ctk.CTkButton(
            actions,
            text="👷 Roles",
            command=lambda:
            self.load_quick_question(
                "What are the operator responsibilities?"
            )
        )
        self.roles_btn.grid(
            row=0, 
            column=3, 
            padx=5
        )

        # ---------------- Related Questions ----------------

        self.related = RelatedQuestions(
            self,
            self.related_question_clicked
        )

        self.related.grid(
            row=3,
            column=0,
            sticky="nsew",
            padx=20,
            pady=(5, 0)
        )

        # ---------------- Input Area ----------------

        bottom = ctk.CTkFrame(self)

        bottom.grid(
            row=4,
            column=0,
            sticky="ew",
            padx=20,
            pady=20
        )

        bottom.grid_columnconfigure(0, weight=1)

        self.input_box = ctk.CTkEntry(
            bottom,
            placeholder_text="Type your question here..."
        )

        self.input_box.grid(
            row=0,
            column=0,
            sticky="ew",
            padx=(10, 10),
            pady=10
        )

        self.input_box.bind(
            "<Return>",
            self.send_message
        )

        self.send_button = ctk.CTkButton(
            bottom,
            text="Send",
            command=self.send_message
        )

        self.send_button.grid(
            row=0,
            column=1,
            padx=(0, 10)
        )

    # ======================================================
    # Quick Action
    # ======================================================

    def load_quick_question(self, question):

        self.input_box.delete(0, "end")
        self.input_box.insert(0, question)
    
    def ask_question(self, question):

        self.input_box.delete(0, "end")
        self.input_box.insert(0, question)
        self.send_message()

    # ======================================================
    # Add Message
    # ======================================================

    def add_message(self, sender, message):

        bubble = MessageBubble(
            self.chat_container,
            self.theme,
            sender,
            message
        )

        bubble.grid(
            row=self.message_count,
            column=0,
            sticky="ew",
            padx=10,
            pady=5
        )

        self.message_count += 1

        self.after(
            50,
            lambda: self.chat_container._parent_canvas.yview_moveto(1.0)
        )
    
        # ======================================================
    # Send Message
    # ======================================================

    def send_message(self, event=None):

        question = self.input_box.get().strip()

        if not question:
            return

        self.add_message("You", question)

        self.input_box.delete(0, "end")

        try:

            result = self.engine.ask(question)

            if not result["success"]:

                response = (
                    "❌ No relevant answer was found.\n\n"
                    "Try asking the question differently."
                )

                self.related.update_questions([])

            else:

                similarity = result["similarity"]

                if similarity >= 0.85:
                    confidence = "🟢 High"

                elif similarity >= 0.65:
                    confidence = "🟡 Medium"

                else:
                    confidence = "🔴 Low"

                response = (
                    "══════════════════════════════════════\n\n"

                    f"📂 Category : {result['category']}\n\n"

                    f"🎯 Confidence : {confidence} ({similarity:.2f})\n\n"

                    "💡 Answer\n"
                    "──────────────────────────────────────\n\n"

                    f"{result['answer']}\n\n"

                    f"🆔 Record ID : {result['record_id']}\n\n"

                    "══════════════════════════════════════"
                )

                related = self.engine.get_related_questions(
                    result["record_id"]
                )

                self.related.update_questions(related)

        except Exception as error:

            response = (
                "❌ An unexpected error occurred.\n\n"
                f"{error}"
            )

        self.add_message("ALIS", response)

    # ======================================================
    # Related Question Click
    # ======================================================

    def related_question_clicked(self, question, send):

        self.input_box.delete(0, "end")
        self.input_box.insert(0, question)

        if send:
            self.send_message()