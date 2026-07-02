import customtkinter as ctk
from theme import *

class Sidebar(ctk.CTkFrame):
    def __init__(self, master, show_page):

        super().__init__(
            master,
            width=260,
            fg_color=SIDEBAR,
            corner_radius=0
        )

        self.pack_propagate(False)

        title = ctk.CTkLabel(
            self,
            text="📦\nMike's\nPop Vault",
            font=("Arial", 24, "bold"),
            text_color=YELLOW
        )

        title.pack(pady=30)

        menu = [
            ("🏠 Dashboard", "dashboard"),
            ("📚 Sammlung", "sammlung"),
            ("❤️ Favoriten", "favoriten"),
            ("🎯 Wunschliste", "wunschliste"),
            ("📊 Statistik", "statistik"),
            ("⚙️ Einstellungen", "einstellungen")
        ]

        for text, page in menu:

            button = ctk.CTkButton(
                self,
                text=text,
                height=45,
                fg_color="transparent",
                hover_color="#333333",
                anchor="w",
                command=lambda p=page: show_page(p)
            )

            button.pack(fill="x", padx=15, pady=6)