import customtkinter as ctk
from tkinter import messagebox

from theme import *
from database import delete_pop, is_favorit, set_favorit
from pages.neuer_pop import NeuerPopFenster


class PopCard(ctk.CTkFrame):

    def __init__(self, master, pop_id, name, nummer, sticker):

        super().__init__(
            master,
            width=220,
            height=340,
            fg_color=CARD,
            corner_radius=15
        )

        self.pop_id = pop_id

        self.pack_propagate(False)

        # Favoritenstatus laden
        self.favorit = bool(is_favorit(pop_id))

        # Stern
        self.stern = ctk.CTkButton(
            self,
            text="⭐" if self.favorit else "☆",
            width=35,
            height=35,
            fg_color="transparent",
            hover_color="#333333",
            command=self.favorit_umschalten
        )
        self.stern.pack(anchor="ne", padx=10, pady=10)

        # Symbol
        bild = ctk.CTkLabel(
            self,
            text="📦",
            font=("Arial", 70)
        )
        bild.pack(pady=(0, 10))

        # Name
        titel = ctk.CTkLabel(
            self,
            text=name,
            font=("Arial", 18, "bold")
        )
        titel.pack()

        # Nummer
        nummer_label = ctk.CTkLabel(
            self,
            text=f"#{nummer}",
            text_color=TEXT_DARK
        )
        nummer_label.pack()

        # Sticker
        sticker_label = ctk.CTkLabel(
            self,
            text=sticker if sticker else "Standard",
            text_color=YELLOW
        )
        sticker_label.pack(pady=(5, 15))

        # Bearbeiten
        bearbeiten = ctk.CTkButton(
            self,
            text="✏️ Bearbeiten",
            command=self.bearbeiten
        )
        bearbeiten.pack(fill="x", padx=15, pady=(0, 8))

        # Löschen
        loeschen = ctk.CTkButton(
            self,
            text="🗑️ Löschen",
            fg_color="#b22222",
            hover_color="#8b1a1a",
            command=self.loeschen
        )
        loeschen.pack(fill="x", padx=15)

    def favorit_umschalten(self):

        self.favorit = not self.favorit

        if self.favorit:
            self.stern.configure(text="⭐")
            set_favorit(self.pop_id, 1)
        else:
            self.stern.configure(text="☆")
            set_favorit(self.pop_id, 0)

    def bearbeiten(self):
        NeuerPopFenster(self)

    def loeschen(self):

        antwort = messagebox.askyesno(
            "Pop löschen",
            "Möchtest du diesen Funko Pop wirklich löschen?"
        )

        if not antwort:
            return

        delete_pop(self.pop_id)

        self.destroy()