import customtkinter as ctk
from theme import *


class PopCard(ctk.CTkFrame):

    def __init__(self, master, name, nummer, sticker):

        super().__init__(
            master,
            width=220,
            height=260,
            fg_color=CARD,
            corner_radius=15
        )

        self.pack_propagate(False)

        bild = ctk.CTkLabel(
            self,
            text="📦",
            font=("Arial", 70)
        )

        bild.pack(pady=(20, 10))

        titel = ctk.CTkLabel(
            self,
            text=name,
            font=("Arial", 18, "bold")
        )

        titel.pack()

        nummer_label = ctk.CTkLabel(
            self,
            text=f"#{nummer}",
            text_color=TEXT_DARK
        )

        nummer_label.pack()

        sticker_label = ctk.CTkLabel(
            self,
            text=sticker,
            text_color=YELLOW
        )

        sticker_label.pack(pady=10)