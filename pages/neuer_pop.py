import customtkinter as ctk
from tkinter import messagebox

from database import add_pop


class NeuerPopFenster(ctk.CTkToplevel):

    def __init__(self, master, callback=None):

        super().__init__(master)
        self.callback = callback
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

        speichern = ctk.CTkButton(
            self,
            text="💾 Speichern",
            command=self.speichern
        )
        speichern.pack(pady=25)

    def speichern(self):

        if self.name.get().strip() == "":
            messagebox.showwarning(
                "Fehler",
                "Bitte gib mindestens einen Namen ein."
            )
            return

        add_pop(
            self.nummer.get().strip(),
            self.name.get().strip(),
            self.serie.get().strip()
        )

        messagebox.showinfo(
            "Gespeichert",
            f"{self.name.get()} wurde gespeichert."
        )

        if self.callback:
         self.callback()

        self.destroy()