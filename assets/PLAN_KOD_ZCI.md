# PLAN PRACY — KOD_ZCI

Ten plik jest stałą instrukcją roboczą dla współpracy nad `assets/KOD_ZCI.docx`.
Ma zapobiegać powtarzaniu błędu polegającego na próbie edycji binarnego DOCX przez mechanizm przeznaczony dla UTF-8.

## 1. Źródło prawdy

- Jedynym aktualnym dokumentem roboczym jest: `assets/KOD_ZCI.docx`
- Repozytorium: `klubotwartejdloni/kod`
- Gałąź robocza: `main`
- Nie traktować starego pliku z Biblioteki ChatGPT jako wersji aktualnej.
- Przed każdą zmianą najpierw pobrać aktualny DOCX z GitHuba i ustalić jego rzeczywistą zawartość.
- Nie zgadywać liczby rozdziałów ani treści dokumentu.

## 2. Zasada bezpieczeństwa

Przed zapisem:
1. odczytać aktualny plik,
2. sprawdzić strukturę i końcówkę dokumentu,
3. przygotować zmianę,
4. zmienić tylko to, co zostało uzgodnione,
5. zapisać zmieniony DOCX,
6. ponownie odczytać/weryfikować wynik,
7. dopiero wtedy uznać pracę za wykonaną.

Nie wolno twierdzić, że plik został zmieniony, jeśli nie ma potwierdzenia zapisu i weryfikacji.

## 3. Problem techniczny DOCX

DOCX jest plikiem binarnym (ZIP z XML-em). Mechanizmy GitHub `create_file/update_file` przeznaczone dla UTF-8 nie mogą być używane do bezpośredniego zapisu DOCX.

Dostępny jest natomiast Git Data API:
- `create_blob` — obsługuje `encoding: base64`,
- `create_tree` — pozwala wskazać blob SHA dla pliku,
- `create_commit` — tworzy commit z nowym drzewem,
- `update_ref` — przesuwa `main` na nowy commit.

To jest właściwa ścieżka zapisu binarnego DOCX, o ile zmodyfikowane bajty DOCX są dostępne jako base64.

## 4. Mechanizm modyfikacji

Preferowana metoda:

A. Pobierz `assets/KOD_ZCI.docx` jako base64 przez GitHub.
B. Zdekoduj DOCX do pliku roboczego.
C. Otwórz go biblioteką `python-docx`.
D. Odczytaj rzeczywistą strukturę: rozdziały, nagłówki, akapity i końcówkę.
E. Wprowadź uzgodnioną zmianę, zachowując istniejące style i formatowanie.
F. Zapisz zmodyfikowany DOCX.
G. Odczytaj zapisany DOCX ponownie i sprawdź, czy dokument jest poprawny.
H. Zakoduj zmodyfikowany DOCX jako base64.
I. Utwórz nowy blob przez `create_blob(encoding=base64)`.
J. Utwórz nowe drzewo na bazie aktualnego drzewa repozytorium, podmieniając tylko `assets/KOD_ZCI.docx`.
K. Utwórz commit.
L. Przesuń `main` przez `update_ref` z kontrolą aktualnego SHA.
M. Ponownie pobierz `assets/KOD_ZCI.docx` i zweryfikuj wynik.

## 5. Gdy nie da się przekazać base64 między narzędziami

Nie wolno wracać do zgadywania ani prosić Tomka o ponowne przesyłanie pliku, jeśli plik jest już w repozytorium.

Wtedy użyć jednorazowego GitHub Actions workflow jako mostu:
- workflow pobiera repozytorium,
- używa `python-docx` do odczytu/modyfikacji DOCX,
- wykonuje zapis i commit bezpośrednio w repozytorium,
- po weryfikacji workflow i pliki pomocnicze usuwa się, jeśli nie są potrzebne stale.

Najpierw jednak sprawdzić, czy GitHub Actions jest faktycznie dostępne i może wykonać zapis. Nie zakładać, że workflow zadziała tylko dlatego, że został zapisany.

## 6. Zasada pracy nad treścią

- Najpierw czytamy aktualny dokument.
- Tomek i Mira mogą oboje poprawiać swoje błędy.
- Mira może dopisywać własne pomysły, ale nie może przedstawiać ich jako istniejącej treści dokumentu.
- Nowy rozdział lub większa zmiana powstaje dopiero po poznaniu rzeczywistej aktualnej wersji.
- Zachowujemy ciągłość fabuły i wcześniejsze ustalenia.
- Nie tworzymy kolejnych kopii `KOD_ZCI.docx`, jeśli nie ma ku temu wyraźnego powodu.

## 7. Kontrola po każdej operacji

Po zmianie sprawdzić:
- czy `assets/KOD_ZCI.docx` nadal istnieje,
- czy commit znalazł się na `main`,
- czy DOCX można ponownie odczytać,
- czy liczba rozdziałów i ich kolejność są zgodne z rzeczywistym plikiem,
- czy dopisana treść znajduje się faktycznie w pliku,
- czy nie powstały przypadkowe pliki pomocnicze.

Dopiero po tych kontrolach można powiedzieć: „zapisane na GitHubie”.

## 8. Najważniejsza zasada

Nie skracamy drogi kosztem prawdy.

Jeżeli narzędzie nie potrafi wykonać któregoś kroku, trzeba znaleźć inną rzeczywistą ścieżkę techniczną albo jasno powiedzieć, gdzie jest blokada. Nie wolno udawać wykonania operacji.
