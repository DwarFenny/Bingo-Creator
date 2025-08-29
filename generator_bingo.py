import json
import random
import os
import customtkinter as ctk
import textwrap
from tkinter import messagebox
from tkinter import filedialog
from PIL import Image, ImageTk

# --- Stałe ---
PLIK_Z_HASLAMI = "hasla.txt"
PLIK_ZAPISU = "zapis_bingo.json"
ROZMIAR_PLANSZY = 5
SRODEK_PLANSZY = ROZMIAR_PLANSZY // 2

# --- Kolory Aplikacji ---
KOLOR_TLA_NORMALNY = ("#EAEAEA", "#343638")
KOLOR_TLA_NORMALNY_HOVER = ("#D5D5D5", "#2A2D2E")
KOLOR_TLA_ZAZNACZONY = ("#2ECC71", "#29B363")
KOLOR_TLA_ZAZNACZONY_HOVER = ("#27AE60", "#249954")
KOLOR_TLA_DARMOWY = ("#3498DB", "#3B8ED0")

KOLOR_TEKSTU_NORMALNY = ("#171717", "#DCE4EE")
KOLOR_TEKSTU_JASNY = "#FFFFFF"

# --- Logika Gry ---
def wczytaj_hasla(nazwa_pliku=PLIK_Z_HASLAMI):
    if not os.path.exists(nazwa_pliku):
        messagebox.showerror("Błąd", f"Plik z hasłami '{nazwa_pliku}' nie został znaleziony.")
        return []
    return [linia.strip() for linia in open(nazwa_pliku, 'r', encoding='utf-8') if linia.strip()]

def zapisz_stan_gry(plansza, zaznaczenia, nazwa_pliku=PLIK_ZAPISU):
    stan_gry = {"plansza": plansza, "zaznaczenia": zaznaczenia}
    with open(nazwa_pliku, 'w', encoding='utf-8') as plik:
        json.dump(stan_gry, plik, ensure_ascii=False, indent=4)
    messagebox.showinfo("Sukces", f"Gra została zapisana w pliku '{nazwa_pliku}'.")

def wczytaj_stan_gry(nazwa_pliku=PLIK_ZAPISU):
    if not os.path.exists(nazwa_pliku):
        return None, None
    try:
        with open(nazwa_pliku, 'r', encoding='utf-8') as plik:
            stan_gry = json.load(plik)
            return stan_gry.get("plansza"), stan_gry.get("zaznaczenia")
    except (json.JSONDecodeError, AttributeError):
        messagebox.showerror("Błąd", f"Plik zapisu '{nazwa_pliku}' jest uszkodzony.")
        return None, None

# --- Klasa Aplikacji GUI ---
class BingoApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("Generator Bingo")
        self.geometry("900x750")
        ctk.set_appearance_mode("System")
        ctk.set_default_color_theme("blue")

        self.bg_image = None
        self.setup_background()

        self.plansza, self.zaznaczenia = None, None
        self.przyciski_planszy = []
        self.gra_wygrana = False
        self.wszystkie_hasla = wczytaj_hasla()

        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(0, weight=1)

        grid_color = "#B0B0B0" if self.bg_image is None else "transparent"
        self.ramka_planszy = ctk.CTkFrame(self, fg_color=grid_color)
        self.ramka_planszy.grid(row=0, column=0, padx=20, pady=20, sticky="nsew")

        separator = ctk.CTkFrame(self, height=2, fg_color="#D3D3D3")
        separator.grid(row=1, column=0, padx=20, pady=5, sticky="ew")

        self.ramka_kontrolna = ctk.CTkFrame(self, fg_color="transparent")
        self.ramka_kontrolna.grid(row=2, column=0, padx=20, pady=(5, 20), sticky="ew")

        self.stworz_przyciski_kontrolne()
        self.uruchom_gre()

    def setup_background(self):
        bg_path = None
        if os.path.exists("theme.png"):
            bg_path = "theme.png"
        elif os.path.exists("theme.jpg"):
            bg_path = "theme.jpg"

        if bg_path:
            try:
                image = Image.open(bg_path)
                self.bg_image = ImageTk.PhotoImage(image)
                bg_label = ctk.CTkLabel(self, image=self.bg_image, text="")
                bg_label.place(x=0, y=0, relwidth=1, relheight=1)
                bg_label.lower()
            except Exception as e:
                print(f"Nie udało się wczytać tła: {e}")
                self.bg_image = None

    def uruchom_gre(self):
        plansza, zaznaczenia = wczytaj_stan_gry()
        if plansza and zaznaczenia and messagebox.askyesno("Wczytywanie Gry", "Znaleziono zapisaną grę. Czy chcesz ją wczytać?"):
            self.plansza, self.zaznaczenia = plansza, zaznaczenia
            self.gra_wygrana = self.sprawdz_bingo(sprawdz_tylko=True)
            self.stworz_plansze_graficzna()
        else:
            self.nowa_gra()

    def stworz_plansze_graficzna(self):
        for widget in self.ramka_planszy.winfo_children():
            widget.destroy()
        self.przyciski_planszy = []

        if not self.plansza: return

        padding = 1 if self.bg_image is None else 5

        for i in range(ROZMIAR_PLANSZY):
            self.ramka_planszy.grid_rowconfigure(i, weight=1, uniform="row_col")
            rzad_przyciskow = []
            for j in range(ROZMIAR_PLANSZY):
                self.ramka_planszy.grid_columnconfigure(j, weight=1, uniform="row_col")
                haslo = self.plansza[i][j]
                sformatowane_haslo = textwrap.fill(haslo, width=20)
                zaznaczony = self.zaznaczenia[i][j]

                przycisk = ctk.CTkButton(self.ramka_planszy, text=sformatowane_haslo, font=("Verdana", 14), corner_radius=10)
                przycisk.grid(row=i, column=j, padx=padding, pady=padding, sticky="nsew")

                if i == SRODEK_PLANSZY and j == SRODEK_PLANSZY:
                    przycisk.configure(fg_color=KOLOR_TLA_DARMOWY, text="DARMOWE", state="disabled", text_color=KOLOR_TEKSTU_JASNY)
                else:
                    kolor_tla = KOLOR_TLA_ZAZNACZONY if zaznaczony else KOLOR_TLA_NORMALNY
                    kolor_tla_hover = KOLOR_TLA_ZAZNACZONY_HOVER if zaznaczony else KOLOR_TLA_NORMALNY_HOVER
                    kolor_tekstu = KOLOR_TEKSTU_JASNY if zaznaczony else KOLOR_TEKSTU_NORMALNY
                    przycisk.configure(command=lambda i=i, j=j: self.przelacz_pole(i, j), fg_color=kolor_tla, hover_color=kolor_tla_hover, text_color=kolor_tekstu)
                
                rzad_przyciskow.append(przycisk)
            self.przyciski_planszy.append(rzad_przyciskow)

    def stworz_przyciski_kontrolne(self):
        self.ramka_kontrolna.grid_columnconfigure((0, 1, 2), weight=1)
        self.ramka_kontrolna.grid_rowconfigure((0, 1), weight=1)
        
        ctk.CTkButton(self.ramka_kontrolna, text="Nowa Gra", command=self.nowa_gra, height=40).grid(row=0, column=0, padx=10, pady=5, sticky="ew")
        ctk.CTkButton(self.ramka_kontrolna, text="Zapisz Grę", command=self.zapisz_gre, height=40).grid(row=0, column=1, padx=10, pady=5, sticky="ew")
        ctk.CTkButton(self.ramka_kontrolna, text="Wczytaj Grę", command=self.wczytaj_gre, height=40).grid(row=0, column=2, padx=10, pady=5, sticky="ew")
        ctk.CTkButton(self.ramka_kontrolna, text="Wybierz plik z hasłami", command=self.wybierz_plik_hasel, height=40).grid(row=1, column=0, columnspan=2, padx=10, pady=5, sticky="ew")
        ctk.CTkButton(self.ramka_kontrolna, text="Zmień motyw", command=self.zmien_motyw, height=40).grid(row=1, column=2, padx=10, pady=5, sticky="ew")

    def zmien_motyw(self):
        new_mode = "Light" if ctk.get_appearance_mode() == "Dark" else "Dark"
        ctk.set_appearance_mode(new_mode)

    def wybierz_plik_hasel(self):
        file_path = filedialog.askopenfilename(
            title="Wybierz plik z hasłami",
            filetypes=(("Pliki tekstowe", "*.txt"), ("Wszystkie pliki", "*.*"))
        )
        if file_path:
            self.wszystkie_hasla = wczytaj_hasla(nazwa_pliku=file_path)
            messagebox.showinfo("Sukces", f"Załadowano {len(self.wszystkie_hasla)} haseł z pliku {os.path.basename(file_path)}.")

    def przelacz_pole(self, i, j):
        if self.gra_wygrana: return
        self.zaznaczenia[i][j] = not self.zaznaczenia[i][j]
        zaznaczony = self.zaznaczenia[i][j]
        kolor_tla = KOLOR_TLA_ZAZNACZONY if zaznaczony else KOLOR_TLA_NORMALNY
        kolor_tla_hover = KOLOR_TLA_ZAZNACZONY_HOVER if zaznaczony else KOLOR_TLA_NORMALNY_HOVER
        kolor_tekstu = KOLOR_TEKSTU_JASNY if zaznaczony else KOLOR_TEKSTU_NORMALNY
        self.przyciski_planszy[i][j].configure(fg_color=kolor_tla, hover_color=kolor_tla_hover, text_color=kolor_tekstu)
        self.sprawdz_bingo()

    def sprawdz_bingo(self, sprawdz_tylko=False):
        if self.gra_wygrana: return True
        for i in range(ROZMIAR_PLANSZY):
            if all(self.zaznaczenia[i]) or all(self.zaznaczenia[j][i] for j in range(ROZMIAR_PLANSZY)):
                if not sprawdz_tylko: self.wygrana()
                return True
        if all(self.zaznaczenia[i][i] for i in range(ROZMIAR_PLANSZY)) or \
           all(self.zaznaczenia[i][ROZMIAR_PLANSZY - 1 - i] for i in range(ROZMIAR_PLANSZY)):
            if not sprawdz_tylko: self.wygrana()
            return True
        return False

    def wygrana(self):
        self.gra_wygrana = True
        popup = ctk.CTkToplevel(self)
        popup.title("Gratulacje!")
        popup.geometry("300x150")
        popup.transient(self); popup.grab_set()
        popup.grid_columnconfigure(0, weight=1); popup.grid_rowconfigure(0, weight=1)
        ctk.CTkLabel(popup, text="BINGO!", font=("Verdana Bold", 40)).grid(row=0, column=0, padx=20, pady=20, sticky="nsew")
        ctk.CTkButton(popup, text="Zagraj jeszcze raz", command=lambda: [popup.destroy(), self.nowa_gra()]).grid(row=1, column=0, padx=20, pady=(0,20))

    def nowa_gra(self):
        liczba_wymagana = ROZMIAR_PLANSZY**2 - 1
        if not self.wszystkie_hasla or len(self.wszystkie_hasla) < liczba_wymagana:
            messagebox.showerror("Błąd", f"Potrzeba co najmniej {liczba_wymagana} haseł. Proszę wczytać plik z hasłami.")
            return
        self.gra_wygrana = False
        hasla_na_plansze = random.sample(self.wszystkie_hasla, liczba_wymagana)
        self.plansza = []
        for i in range(ROZMIAR_PLANSZY):
            rzad = []
            for j in range(ROZMIAR_PLANSZY):
                if i == SRODEK_PLANSZY and j == SRODEK_PLANSZY:
                    rzad.append("DARMOWE")
                else:
                    rzad.append(hasla_na_plansze.pop())
            self.plansza.append(rzad)
        self.zaznaczenia = [[False for _ in range(ROZMIAR_PLANSZY)] for _ in range(ROZMIAR_PLANSZY)]
        self.zaznaczenia[SRODEK_PLANSZY][SRODEK_PLANSZY] = True
        self.stworz_plansze_graficzna()

    def zapisz_gre(self):
        if not self.plansza or not self.zaznaczenia:
            messagebox.showwarning("Ostrzeżenie", "Nie ma aktywnej gry do zapisania.")
            return
        
        file_path = filedialog.asksaveasfilename(
            title="Zapisz stan gry",
            defaultextension=".json",
            filetypes=(("Pliki JSON", "*.json"), ("Wszystkie pliki", "*.*"))
        )
        if file_path:
            zapisz_stan_gry(self.plansza, self.zaznaczenia, nazwa_pliku=file_path)

    def wczytaj_gre(self):
        file_path = filedialog.askopenfilename(
            title="Wczytaj stan gry",
            filetypes=(("Pliki JSON", "*.json"), ("Wszystkie pliki", "*.*"))
        )
        if not file_path:
            return

        plansza, zaznaczenia = wczytaj_stan_gry(nazwa_pliku=file_path)
        if plansza and zaznaczenia:
            self.plansza, self.zaznaczenia = plansza, zaznaczenia
            self.gra_wygrana = self.sprawdz_bingo(sprawdz_tylko=True)
            self.stworz_plansze_graficzna()
            messagebox.showinfo("Sukces", f"Pomyślnie wczytano grę z pliku {os.path.basename(file_path)}.")

if __name__ == "__main__":
    app = BingoApp()
    app.mainloop()