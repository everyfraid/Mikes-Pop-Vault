from database import create_database, add_pop
import customtkinter as ctk
from theme import *

ctk.set_appearance_mode("dark")
create_database()
def popup_neuer_pop():

    fenster = ctk.CTkToplevel(app)
    fenster.title("Neuen Funko Pop hinzufügen")
    fenster.geometry("450x420")

    nummer = ctk.CTkEntry(fenster, placeholder_text="Funko Nummer")
    nummer.pack(pady=10, padx=20, fill="x")

    name = ctk.CTkEntry(fenster, placeholder_text="Name")
    name.pack(pady=10, padx=20, fill="x")

    serie = ctk.CTkEntry(fenster, placeholder_text="Serie")
    serie.pack(pady=10, padx=20, fill="x")

    def speichern():

        add_pop(
            nummer.get(),
            name.get(),
            serie.get()
        )

        fenster.destroy()

    speichern_button = ctk.CTkButton(
        fenster,
        text="💾 Speichern",
        command=speichern
    )

    speichern_button.pack(pady=25)
app = ctk.CTk()
app.title("📦 Mike's Pop Vault")
app.geometry("1400x800")
app.configure(fg_color=BACKGROUND)

# ---------------- Sidebar ---------------- #

sidebar = ctk.CTkFrame(
    app,
    width=260,
    fg_color=SIDEBAR,
    corner_radius=0
)

sidebar.pack(side="left", fill="y")

title = ctk.CTkLabel(
    sidebar,
    text="📦\nMike's\nPop Vault",
    font=("Arial",24,"bold"),
    text_color=YELLOW
)

title.pack(pady=30)

buttons = [
    "🏠 Dashboard",
    "📚 Sammlung",
    "❤️ Favoriten",
    "🎯 Wunschliste",
    "📊 Statistik",
    "⚙️ Einstellungen"
]

for name in buttons:
    btn = ctk.CTkButton(
        sidebar,
        text=name,
        height=45,
        fg_color="transparent",
        hover_color="#333333",
        anchor="w"
    )

    btn.pack(fill="x", padx=15, pady=6)

# ---------------- Hauptbereich ---------------- #

content = ctk.CTkFrame(
    app,
    fg_color=BACKGROUND
)

content.pack(fill="both", expand=True)

headline = ctk.CTkLabel(
    content,
    text="Willkommen bei Mike's Pop Vault 👋",
    font=("Arial",34,"bold")
)

headline.pack(pady=40)
neuer_pop = ctk.CTkButton(
    content,
    text="➕ Neuer Pop",
    command=popup_neuer_pop,
    width=220,
    height=45
)

neuer_pop.pack(pady=30)
subtitle = ctk.CTkLabel(
    content,
    text="Deine persönliche Funko Pop Sammlung",
    font=("Arial",18)
)

subtitle.pack()
neuer_pop = ctk.CTkButton(
    content,
    text="➕ Neuer Pop",
    command=popup_neuer_pop,
    width=220,
    height=45
)

neuer_pop.pack(pady=30)
app.mainloop()