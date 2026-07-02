import os
import customtkinter as ctk
from tkinter import messagebox
from PIL import Image

from theme import *
from database import (
    delete_pop,
    is_favorit,
    set_favorit,
    get_bild
)
from pages.neuer_pop import NeuerPopFenster


class PopCard(ctk.CTkFrame):

    def __init__(self, master, pop_id, name, nummer, sticker):

        super().__init__(
            master,
            width=220,
            height=390,
            fg_color=CARD,
            corner_radius=15
        )

        self.pop_id = pop_id
        self.pack_propagate(False)

        # Favoritenstatus
        self.favorit = bool(is_favorit(pop_id))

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

        # Bildbereich
        self.bild_frame = ctk.CTkFrame(
            self,
            width=140,
            height=140,
            corner_radius=10
        )
        self.bild_frame.pack(pady=(0, 10))
        self.bild_frame.pack_propagate(False)

        dateiname = get_bild(self.pop_id)

        if dateiname:

            pfad = os.path.join("images", dateiname)

            if os.path.exists(pfad):

                bild = ctk.CTkImage(
                    light_image=Image.open(pfad),
                    dark_image=Image.open(pfad),
                    size=(130, 130)
                )

                bild_label = ctk.CTkLabel(
                    self.bild_frame,
                    image=bild,
                    text=""
                )

                bild_label.image = bild

            else:

                bild_label = ctk.CTkLabel(
                    self.bild_frame,
                    text="🖼️\nKein Bild",
                    font=("Arial", 16)
                )

        else:

            bild_label = ctk.CTkLabel(
                self.bild_frame,
                text="🖼️\nKein Bild",
                font=("Arial", 16)
            )

        bild_label.pack(expand=True)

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

        NeuerPopFenster(
            self.master.master,
            callback=self.master.master.lade_pops,
            pop_id=self.pop_id
        )

    def loeschen(self):

        if not messagebox.askyesno(
            "Pop löschen",
            "Möchtest du diesen Funko Pop wirklich löschen?"
        ):
            return

        delete_pop(self.pop_id)

        self.master.master.lade_pops()