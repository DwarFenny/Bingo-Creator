# Generator Bingo

Prosta i intuicyjna aplikacja do gry w Bingo, stworzona w Pythonie z użyciem biblioteki CustomTkinter.

## Funkcje

- **Generowanie Planszy Bingo:** Tworzy planszę 5x5 z losowych haseł wczytanych z pliku `.txt`.
- **Interaktywna Rozgrywka:** Klikaj na pola, aby je zaznaczyć. Środkowe pole jest zawsze darmowe!
- **Wykrywanie Wygranej:** Aplikacja automatycznie wykrywa "BINGO" w rzędzie, kolumnie lub po przekątnej.
- **Zapis i Odczyt Gry:** Możliwość zapisania aktualnego stanu gry do pliku `.json` i wczytania go później.
- **Wybór Plików:** Wygodne okna dialogowe do wyboru pliku z hasłami oraz plików zapisu/odczytu.
- **Motywy Jasny i Ciemny:**
  - Aplikacja automatycznie dostosowuje motyw do ustawień systemu.
  - Dostępny jest przycisk do ręcznego przełączania motywu.

## Jak Używać (Wersja .exe)

1.  Uruchom plik `BingoGenerator.exe`.
2.  Kliknij **"Wybierz plik z hasłami"**, aby załadować swój plik `.txt` (każde hasło w nowej linii).
3.  Naciśnij **"Nowa Gra"**, aby rozpocząć.
4.  Zapisuj i wczytuj postępy w grze za pomocą odpowiednich przycisków.

## Użyte Technologie

- Python
- [CustomTkinter](https://github.com/TomSchimansky/CustomTkinter) - do stworzenia nowoczesnego interfejsu graficznego.
- [Pillow (PIL)](https://python-pillow.org/) - do obsługi obrazów (tło).

## Dla Deweloperów

### Klonowanie Repozytorium
```bash
git clone [URL_TWOJEGO_REPOZYTORIUM]
cd Projekt-V2
```

### Instalacja Zależności
```bash
pip install -r requirements.txt
```

### Uruchomienie Aplikacji
```bash
python generator_bingo.py
```

### Budowanie Pliku .exe
Do budowania aplikacji użyto `pyinstaller`.
```bash
pyinstaller --onefile --windowed --name BingoGenerator generator_bingo.py
```
---
*To README zostało wygenerowane automatycznie.*