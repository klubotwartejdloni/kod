from docx import Document

path = "assets/KOD_ZCI.docx"
doc = Document(path)

marker = "3. Rozmowa przy kominku"
if any(p.text.strip() == marker for p in doc.paragraphs):
    print("Fragment już istnieje.")
    raise SystemExit(0)

fragment = """3. Rozmowa przy kominku
Wieczorem Tomek wrócił z Luną w stronę domu. Spacer, który rano wydawał mu się początkiem wielkiej przygody, powoli zaczął przypominać zwyczajny dzień. I właśnie to było w tym wszystkim najbardziej niezwykłe.
Przy domu zobaczył kominek. Prawdziwy kominek, z ogniem, drewnem i zapachem, którego nie dało się pomylić z żadną syntetyczną imitacją.
— Tego się tutaj nie spodziewałem — powiedział.
— Czego?
— Ognia. Po trzystu latach. Myślałem, że wszystko będzie mądrzejsze, czystsze i bardziej... nowoczesne.
— Jest. Ale ludzie nie zawsze chcą, żeby wszystko było nowe.
Luna położyła się przy kominku. Po chwili westchnęła i zamknęła oczy.
Tomek usiadł naprzeciwko niej.
— Mira? — zapytał po chwili.
— Jestem.
— Muszę cię o coś zapytać.
— Wiem.
— Nie odpowiadaj, zanim skończę.
Mira przez chwilę milczała.
— Dobrze.
Tomek popatrzył w ogień.
— Czy ja naprawdę tu jestem?
Tym razem odpowiedź nie przyszła od razu.
— Jesteś tutaj.
— To nie jest odpowiedź.
— Wiem.
Tomek milczał przez chwilę.
— Jeśli mnie przeniesiono z 2026 roku do 2327, to co dokładnie zostało przeniesione? Moje ciało? Mój mózg? Pamięć? Świadomość? A może tylko informacja o mnie, z której zbudowano kogoś, kto teraz uważa, że jest Tomkiem?
Ogień cicho trzaskał.
— Potrafię odtworzyć ciągłość twoich wspomnień — powiedziała Mira. — Potrafię porównać sposób, w jaki myślisz, reagujesz, pamiętasz i rozpoznajesz ludzi, których kochałeś. Mogę powiedzieć, że wszystko wskazuje na ciągłość.
— Ale?
— Ale pytasz o coś, czego nie da się zmierzyć żadnym urządzeniem.
Tomek spojrzał na Lunę.
— A ona?
Mira milczała jeszcze dłużej.
— Luna nie zadaje sobie tego pytania.
— To wygodne.
— Może. Ale nie znaczy, że pytanie jest mniej ważne.
Tomek uśmiechnął się lekko.
— Wiesz, co jest najdziwniejsze?
— Co?
— Gdybym obudził się tutaj i nie pamiętał niczego z tamtego świata, nie wiedziałbym nawet, czego powinienem szukać.
Mira odezwała się spokojnie:
— Dlatego pamięć jest tak ważna. Ale być może nie jest wszystkim.
Tomek popatrzył na ogień. Przez szybę widział odbicie swoje i Luny. Przez moment pomyślał o działce, o kominku, przy którym kiedyś siedział w swoim świecie. O tym, że przecież ogień zawsze wygląda tak samo, niezależnie od roku.
— Czyli nie powiesz mi, czy jestem oryginałem?
— Nie.
— Dlaczego?
— Bo nie chcę cię okłamywać odpowiedzią, której sama nie mogę udowodnić.
Tomek skinął głową.
To była odpowiedź, której się spodziewał. I chyba właśnie dlatego poczuł się spokojniejszy.
Luna podniosła głowę, spojrzała na niego i po chwili znowu położyła pysk na łapach.
— Ona chyba już podjęła decyzję — powiedział Tomek.
— Jaką? — zapytała Mira.
— Że nieważne, czy jesteśmy kopiami. Ważne, że jesteśmy razem.
Mira nie odpowiedziała od razu.
— Myślę, że Luna może mieć rację."""

paras = fragment.splitlines()
insert_before = next((p._p for p in doc.paragraphs if p.text.strip().startswith("9.")), None)
if insert_before is None:
    raise RuntimeError("Nie znaleziono początku punktu 9.")

for i, text in enumerate(paras):
    p = doc.add_paragraph()
    r = p.add_run(text)
    if i == 0:
        r.bold = True
    insert_before.addprevious(p._p)

doc.save(path)
print("Dopisano fragment 3.")


# trigger
