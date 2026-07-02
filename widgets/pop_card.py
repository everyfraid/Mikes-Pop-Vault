import customtkinter as ctk
from tkinter import messagebox

from theme import *
from database import delete_pop
from pages.neuer_pop import NeuerPopFenster


class PopCard(ctk.CTkFrame):

    def __init__(self, master, pop_id, name, nummer, sticker):

        super().__init__(
            master,
            width=220,
            height=330,
            fg_color=CARD,
            corner_radius=15
        )

        self.pop_id = pop_id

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
            text=sticker if sticker else "Standard",
            text_color=YELLOW
        )
        sticker_label.pack(pady=(5, 15))

        bearbeiten = ctk.CTkButton(
            self,
            text="✏️ Bearbeiten",
            command=self.bearbeiten
        )
        bearbeiten.pack(fill="x", padx=15, pady=(0, 8))

        loeschen = ctk.CTkButton(
            self,
            text="🗑️ Löschen",
            fg_color="#b22222",
            hover_color="#8b1a1a",
            command=self.loeschen
        )
        loeschen.pack(fill="x", padx=15)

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