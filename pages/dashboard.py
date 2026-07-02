import customtkinter as ctk

from theme import *
from pages.neuer_pop import NeuerPopFenster


class Dashboard(ctk.CTkFrame):

    def __init__(self, master):

        super().__init__(
            master,
            fg_color=BACKGROUND
        )

        title = ctk.CTkLabel(
            self,
            text="🏠 Dashboard",
            font=("Arial", 34, "bold")
        )
        title.pack(pady=(30, 10))

        subtitle = ctk.CTkLabel(
            self,
            text="Willkommen bei Mike's Pop Vault",
            font=("Arial", 20)
        )
        subtitle.pack(pady=(0, 30))

        neuer_pop = ctk.CTkButton(
            self,
            text="➕ Neuer Pop",
            width=220,
            height=45,
            command=self.neuer_pop
        )
        neuer_pop.pack()

    def neuer_pop(self):
        NeuerPopFenster(self)