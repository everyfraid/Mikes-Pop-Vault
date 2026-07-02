import customtkinter as ctk

from theme import *
from widgets.pop_card import PopCard
from database import get_all_pops
from pages.neuer_pop import NeuerPopFenster


class Sammlung(ctk.CTkFrame):

    def __init__(self, master):

        super().__init__(
            master,
            fg_color=BACKGROUND
        )

        # Alle Pops zwischenspeichern
        self.alle_pops = []

        title = ctk.CTkLabel(
            self,
            text="📚 Meine Sammlung",
            font=("Arial", 34, "bold")
        )
        title.pack(pady=(20, 10))

        self.suche = ctk.CTkEntry(
            self,
            placeholder_text="🔍 Funko Pop suchen..."
        )
        self.suche.pack(fill="x", padx=20)

        # Jedes Mal wenn etwas getippt wird
        self.suche.bind("<KeyRelease>", self.suche_geaendert)

        button_frame = ctk.CTkFrame(
            self,
            fg_color="transparent"
        )
        button_frame.pack(fill="x", padx=20, pady=15)

        neuer_button = ctk.CTkButton(
            button_frame,
            text="➕ Neuer Pop",
            command=self.neuer_pop
        )
        neuer_button.pack(side="left")

        aktualisieren_button = ctk.CTkButton(
            button_frame,
            text="🔄 Aktualisieren",
            command=self.lade_pops
        )
        aktualisieren_button.pack(side="left", padx=10)

        self.cards = ctk.CTkFrame(
            self,
            fg_color="transparent"
        )
        self.cards.pack(fill="both", expand=True, padx=20)

        self.lade_pops()

    def neuer_pop(self):
        NeuerPopFenster(self, callback=self.lade_pops)

    def suche_geaendert(self, event=None):
        self.zeige_pops(self.suche.get())

    def lade_pops(self):

        self.alle_pops = get_all_pops()

        self.zeige_pops()

    def zeige_pops(self, suchtext=""):

        for widget in self.cards.winfo_children():
            widget.destroy()

        suchtext = suchtext.lower().strip()

        treffer = []

        for pop in self.alle_pops:

            name = pop[2].lower()

            if suchtext in name:
                treffer.append(pop)

        if len(treffer) == 0:

            leer = ctk.CTkLabel(
                self.cards,
                text="Keine Funko Pops gefunden.",
                font=("Arial", 18)
            )

            leer.pack(pady=50)
            return

        for i, pop in enumerate(treffer):

            pop_id = pop[0]
            nummer = pop[1]
            name = pop[2]
            sticker = pop[3]

            if not sticker:
                sticker = "Standard"

            karte = PopCard(
                self.cards,
                pop_id,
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