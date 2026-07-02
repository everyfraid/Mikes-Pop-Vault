import customtkinter as ctk

from theme import *
from database import create_database, update_database
from widgets.sidebar import Sidebar
from pages.dashboard import Dashboard
from pages.sammlung import Sammlung

# Datenbank erstellen
create_database()
update_database()
# Fenster erstellen
ctk.set_appearance_mode("dark")

app = ctk.CTk()
app.title("📦 Mike's Pop Vault")
app.geometry("1400x800")
app.configure(fg_color=BACKGROUND)

# ----------------------------
# Container für alle Seiten
# ----------------------------

content = ctk.CTkFrame(app, fg_color=BACKGROUND)
content.pack(side="right", fill="both", expand=True)

seiten = {}


def show_page(name):
    # Aktuelle Seite ausblenden
    for page in seiten.values():
        page.pack_forget()

    # Gewünschte Seite anzeigen
    seiten[name].pack(fill="both", expand=True)


# Seiten erstellen
seiten["dashboard"] = Dashboard(content)
seiten["sammlung"] = Sammlung(content)

# Sidebar
sidebar = Sidebar(app, show_page)
sidebar.pack(side="left", fill="y")

# Startseite
show_page("dashboard")

# Programm starten
app.mainloop()