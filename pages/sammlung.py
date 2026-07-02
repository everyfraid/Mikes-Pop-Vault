import customtkinter as ctk

from theme import *
from widgets.pop_card import PopCard
from database import get_all_pops


class Sammlung(ctk.CTkFrame):

    def __init__(self, master):

        super().__init__(
            master,
            fg_color=BACKGROUND
        )

        # Überschrift
        title = ctk.CTkLabel(
            self,
            text="📚 Meine Sammlung",
            font=("Arial", 34, "bold")
        )
        title.pack(pady=(20, 10))

        # Suchfeld
        suche = ctk.CTkEntry(
            self,
            placeholder_text="🔍 Funko Pop suchen..."
        )
        suche.pack(fill="x", padx=20, pady=(0, 20))

        # Bereich für die Karten
        cards = ctk.CTkFrame(
            self,
            fg_color="transparent"
        )
        cards.pack(fill="both", expand=True, padx=20)

        # Pops aus der Datenbank laden
        pops = get_all_pops()

        if len(pops) == 0:
            leer = ctk.CTkLabel(
                cards,
                text="Noch keine Funko Pops vorhanden.\n\nKlicke später auf 'Neuer Pop', um deine ersten Pops hinzuzufügen.",
                font=("Arial", 18)
            )
            leer.pack(pady=50)

        else:
            for i, pop in enumerate(pops):

                nummer = pop[0]
                name = pop[1]
                sticker = pop[2]

                if not sticker:
                    sticker = "Standard"

                karte = PopCard(
                    cards,
                    name,
                    nummer,
                    sticker
                )

                karte.grid(
                    row=i // 4,
                    column=i % 4,
                    padx=15,
                    pady=15
                )