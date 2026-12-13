# language: sv
@US6
Egenskap: Följa antalet böcker och favoriter
  Scenario: Visa katalogens storlek innan jag har gjort något val
    När jag öppnar "Statistik"
    Så visar statistiken 13 böcker och 0 favoriter

  Scenario: Favoritmarkeringar ändrar bara antalet valda böcker
    När jag klickar på hjärtat för "The Bugs are Coming"
    Och jag klickar på hjärtat för "Agile Is a Feeling"
    Och jag öppnar "Statistik"
    Så visar statistiken 13 böcker och 2 favoriter
    När jag öppnar "Katalog"
    Och jag klickar på hjärtat för "The Bugs are Coming"
    Och jag öppnar "Statistik"
    Så visar statistiken 13 böcker och 1 favorit
    När jag öppnar "Katalog"
    Och jag klickar på hjärtat för "Agile Is a Feeling"
    Och jag öppnar "Statistik"
    Så visar statistiken 13 böcker och 0 favoriter

  Scenario: Välj alla böcker i katalogen
    När jag markerar alla böcker i katalogen
    Och jag öppnar "Statistik"
    Så visar statistiken 13 böcker och 13 favoriter

  Scenario: En ny bok ökar totalen direkt och favoritantalet först när jag väljer den
    När jag klickar på hjärtat för "Agile Is a Feeling"
    Och jag öppnar "Lägg till bok"
    Och jag lägger till "Raskens" av "Vilhelm Moberg"
    Och jag öppnar "Statistik"
    Så visar statistiken 14 böcker och 1 favorit
    När jag öppnar "Katalog"
    Och jag klickar på hjärtat för "Raskens"
    Och jag öppnar "Statistik"
    Så visar statistiken 14 böcker och 2 favoriter
    När jag öppnar "Mina böcker"
    Så visas bara följande favoriter i katalogens ordning
      | titel              |
      | Agile Is a Feeling |
      | Raskens            |
