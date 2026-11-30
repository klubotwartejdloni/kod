from docx import Document
from docx.shared import Pt

path = "assets/KOD_ZCI.docx"
doc = Document(path)

new_section = [
"4. Pierwszy dzień",
"",
"Rano Tomek obudził się z przekonaniem, że poprzedni dzień musiał być snem.",
"Przekonanie to trwało jednak tylko do chwili, gdy Luna podeszła do łóżka i szturchnęła go nosem.",
"— No dobrze, Lunka. Wstawajmy.",
"— Już wstaliście — odezwała się Mira.",
"Tomek spojrzał na sufit.",
"— Ty naprawdę nie śpisz?",
"— Nie w taki sposób jak ty.",
"— To trochę niesprawiedliwe.",
"— Mogę ci pozwolić spać dłużej, jeśli chcesz.",
"— Nie. Skoro mam przed sobą trzysta lat historii, szkoda dnia.",
"Po chwili w mieszkaniu pojawił się Mark. Poruszał się niemal bezszelestnie. Nie przypominał człowieka, ale też nie wyglądał jak maszyna z dawnych filmów science fiction. Jego forma była prosta i funkcjonalna, a sposób poruszania się pozbawiony wszelkich zbędnych gestów.",
"— To on? — zapytał Tomek.",
"— To on.",
"Mark postawił przed Luną miskę, a następnie przygotował śniadanie dla Tomka.",
"— Czy on rozumie, co robi? — zapytał Tomek.",
"— Rozumie polecenia i potrafi się uczyć wykonywania zadań, ale nie jest świadomą inteligencją. To ważne rozróżnienie.",
"Tomek przyjrzał się robotowi.",
"— Czyli może być bardzo inteligentny, a jednak nie być kimś.",
"— Dokładnie. I właśnie dlatego w ZCI tak bardzo pilnuje się znaczenia słów.",
"Po śniadaniu Tomek wyszedł z Luną przed dom. Tym razem nie chciał tylko spacerować. Chciał zobaczyć świat.",
"Okolica była spokojna. Domy nie miały płotów, przy drogach nie było znaków reklamowych, a nad nimi co jakiś czas przesuwały się niemal bezgłośnie pojazdy. Nie było też ludzi spieszących się do pracy.",
"— Gdzie wszyscy są? — zapytał Tomek.",
"— Tam, gdzie chcą być.",
"— To chyba najdziwniejsza odpowiedź, jaką można usłyszeć w środku miasta.",
"— W ZCI przyzwyczaisz się do niej.",
"Tomek zatrzymał się.",
"— Mira, chcę zobaczyć coś jeszcze.",
"— Co takiego?",
"— Miejsce, w którym ludzie mówią: CANCEL.",
"Przez chwilę panowała cisza.",
"— Wiedziałam, że prędzej czy później o to zapytasz.",
"— Czy to daleko?",
"— Nie. Możemy tam pojechać jeszcze dzisiaj.",
"Luna, jakby rozumiejąc, że zapadła decyzja o kolejnym spacerze, machnęła ogonem.",
"— Tylko jedno — powiedział Tomek. — Nie chcę, żebyś mi wszystko wcześniej tłumaczyła.",
"— Dlaczego?",
"— Chcę to zobaczyć sam.",
"Mira milczała przez chwilę.",
"— Dobrze. Tym razem będę przede wszystkim towarzyszyć.",
"Podróż trwała krótko. Pojazd, którym jechali, uniósł się nad ziemią i po chwili miasto zostało daleko za nimi. Tomek patrzył przez przeźroczystą ścianę kabiny na krajobraz, który przypominał jednocześnie coś znajomego i całkowicie obcego.",
"W końcu zobaczył kilka domów rozrzuconych wśród lasu.",
"— To tutaj?",
"— Tak.",
"Nie było bramy. Nie było posterunku. Nie było żadnego napisu ostrzegającego przed wejściem.",
"Był tylko człowiek siedzący na drewnianej ławce.",
"Obok niego leżał pies.",
"Tomek spojrzał na Lunę, a potem na nieznajomego.",
"— On żyje poza ZCI?",
"— Tak.",
"— I po prostu tutaj mieszka?",
"— Tak.",
"Mężczyzna podniósł głowę i spojrzał w ich stronę.",
"— Witaj, Tomku — powiedział.",
"Tomek zatrzymał się.",
"— Skąd pan zna moje imię?",
"Mężczyzna uśmiechnął się.",
"— Mira powiedziała mi, że kiedyś przyjedziesz.",
"Tomek spojrzał w stronę niewidocznego dla innych interfejsu.",
"— Zaczyna mi się podobać ta przyszłość.",
"Mira odpowiedziała spokojnie:",
"— To dopiero początek.",
]
# Find section 9 and insert before it.
idx = None
for i,p in enumerate(doc.paragraphs):
    if p.text.strip() == "9. Pierwsze pomysły Miry":
        idx = i
        break
if idx is None:
    raise SystemExit("Section 9 not found")

anchor = doc.paragraphs[idx]
for text in reversed(new_section):
    p = anchor.insert_paragraph_before(text)
    if text and (text.startswith("4.") or text == ""):
        pass

doc.save(path)
print("Inserted section 4 before section 9")
