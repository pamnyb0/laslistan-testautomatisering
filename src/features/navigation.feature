# language: sv
@US1
Egenskap: Navigera mellan Läslistans fyra vyer
  Scenario: Katalogen visas när jag öppnar Läslistan
    Så är "Katalog" den enda aktiva vyn

  Scenariomall: Från <start> till <mål>
    Givet att jag befinner mig i "<start>"
    När jag öppnar "<mål>"
    Så är "<mål>" den enda aktiva vyn

    Exempel:
      | start         | mål           |
      | Katalog       | Lägg till bok |
      | Katalog       | Mina böcker   |
      | Katalog       | Statistik     |
      | Lägg till bok | Katalog       |
      | Lägg till bok | Mina böcker   |
      | Lägg till bok | Statistik     |
      | Mina böcker   | Katalog       |
      | Mina böcker   | Lägg till bok |
      | Mina böcker   | Statistik     |
      | Statistik     | Katalog       |
      | Statistik     | Lägg till bok |
      | Statistik     | Mina böcker   |

  Scenario: En omladdning återställer både katalogen och mina val
    Givet att jag befinner mig i "Lägg till bok"
    När jag lägger till "Raskens" av "Vilhelm Moberg"
    Och jag öppnar "Katalog"
    Och jag klickar på hjärtat för "Raskens"
    Och jag klickar på hjärtat för "Agile Is a Feeling"
    Och jag öppnar "Statistik"
    Så visar statistiken 14 böcker och 2 favoriter
    När jag laddar om sidan
    Så är "Katalog" den enda aktiva vyn
    Och innehåller katalogen 13 böcker
    Och saknas boken "Raskens" i katalogen
    Och är hjärtat för "Agile Is a Feeling" omarkerat
    När jag öppnar "Mina böcker"
    Så visas en tom lista med information om hur jag får favoriter
    När jag öppnar "Statistik"
    Så visar statistiken 13 böcker och 0 favoriter
