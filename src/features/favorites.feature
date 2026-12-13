# language: sv
@US4
Egenskap: Se mina valda böcker
  Scenario: Jag har ännu inte valt någon bok
    När jag öppnar "Mina böcker"
    Så visas en tom lista med information om hur jag får favoriter

  Scenario: Behåll bara de titlar jag fortfarande har markerat
    När jag klickar på hjärtat för "The Bugs are Coming"
    Och jag klickar på hjärtat för "Agile Is a Feeling"
    Och jag öppnar "Mina böcker"
    Så visas bara följande favoriter i katalogens ordning
      | titel               |
      | Agile Is a Feeling  |
      | The Bugs are Coming |
    När jag öppnar "Katalog"
    Och jag klickar på hjärtat för "Agile Is a Feeling"
    Och jag öppnar "Mina böcker"
    Så finns det 1 exemplar av "The Bugs are Coming" och inga andra böcker
    När jag öppnar "Katalog"
    Och jag klickar på hjärtat för "The Bugs are Coming"
    Och jag öppnar "Mina böcker"
    Så visas en tom lista med information om hur jag får favoriter
