import customtkinter as ctk
import os
import shutil
from tkinter import messagebox, filedialog

from database import (
    add_pop,
    update_pop,
    get_pop_by_id,
    set_bild
)


class NeuerPopFenster(ctk.CTkToplevel):

    def __init__(self, master, callback=None, pop_id=None):

        super().__init__(master)
        self.callback = callback
        self.pop_id = pop_id
        self.title("Neuen Funko Pop hinzufügen")
        self.geometry("450x420")
        self.resizable(False, False)

        self.grab_set()
        
        titel = ctk.CTkLabel(
            self,
            text="➕ Neuer Funko Pop",
            font=("Arial", 24, "bold")
        )
        titel.pack(pady=20)

        self.nummer = ctk.CTkEntry(
            self,
            placeholder_text="Funko Nummer"
        )
        self.nummer.pack(fill="x", padx=20, pady=8)

        self.name = ctk.CTkEntry(
            self,
            placeholder_text="Name"
        )
        self.name.pack(fill="x", padx=20, pady=8)

        self.serie = ctk.CTkEntry(
            self,
            placeholder_text="Serie"
        )
        self.serie.pack(fill="x", padx=20, pady=8)
        self.bild = None

        bild_button = ctk.CTkButton(
        self,
            text="🖼️ Bild auswählen",
            command=self.bild_auswaehlen
)
        bild_button.pack(pady=10)
        speichern = ctk.CTkButton(
            self,
            text="💾 Speichern",
            command=self.speichern
        )
        speichern.pack(pady=25)

        if self.pop_id is not None:
            self.lade_pop()

    def speichern(self):
        
       
        if self.name.get().strip() == "":
            messagebox.showwarning(
                "Fehler",
                "Bitte gib mindestens einen Namen ein."
            )
            return

        if self.pop_id is None:

            add_pop(
        self.nummer.get().strip(),
        self.name.get().strip(),
        self.serie.get().strip()
    )

        else:

            update_pop(
        self.pop_id,
        self.nummer.get().strip(),
        self.name.get().strip(),
        self.serie.get().strip()
    )
        if self.bild:

            os.makedirs("images", exist_ok=True)

            dateiname = os.path.basename(self.bild)

            ziel = os.path.join("images", dateiname)

            shutil.copy2(self.bild, ziel)
            if self.pop_id is not None:
                set_bild(self.pop_id, dateiname)

        if self.pop_id is None:

            messagebox.showinfo(
        "Gespeichert",
        f"{self.name.get()} wurde gespeichert."
    )
            
        else:

            messagebox.showinfo(
        "Aktualisiert",
        f"{self.name.get()} wurde aktualisiert."
    )

        if self.callback:
            self.callback()

        self.destroy()
    def lade_pop(self):
        
        pop = get_pop_by_id(self.pop_id)

        if not pop:
                return

        self.title("Funko Pop bearbeiten")

        self.nummer.delete(0, "end")
        self.nummer.insert(0, pop[1])

        self.name.delete(0, "end")
        self.name.insert(0, pop[2])

        self.serie.delete(0, "end")
        self.serie.insert(0, pop[3])    

    def bild_auswaehlen(self):

        datei = filedialog.askopenfilename(
        title="Bild auswählen",
        filetypes=[
            ("Bilder", "*.png *.jpg *.jpeg *.webp")
        ]
    )

        if datei:
            self.bild = datei
        
            messagebox.showinfo(
                "Bild gewählt",
                "Bild erfolgreich ausgewählt."
        )