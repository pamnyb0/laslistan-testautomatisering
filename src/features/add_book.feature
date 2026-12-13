# language: sv
@US5
Egenskap: Lägga till böcker med titel och författare
  Bakgrund:
    Givet att jag befinner mig i "Lägg till bok"

  Scenario: Båda fälten behövs även om jag ändrar mig under inmatningen
    Så är formuläret tomt och knappen inaktiv
    När jag skriver "Raskens" i fältet "Titel"
    Så är knappen för att lägga till en bok inaktiv
    När jag skriver "Vilhelm Moberg" i fältet "Författare"
    Så är knappen för att lägga till en bok aktiv
    När jag tömmer fältet "Titel"
    Så är knappen för att lägga till en bok inaktiv
    När jag skriver "Utvandrarna" i fältet "Titel"
    Så är knappen för att lägga till en bok aktiv
    När jag tömmer fältet "Författare"
    Så är knappen för att lägga till en bok inaktiv
    När jag öppnar "Katalog"
    Så innehåller katalogen 13 böcker

  Scenario: Gå ifrån en osparad bok
    När jag skriver "Raskens" i fältet "Titel"
    Och jag skriver "Vilhelm Moberg" i fältet "Författare"
    Och jag öppnar "Katalog"
    Så innehåller katalogen 13 böcker
    När jag öppnar "Lägg till bok"
    Så är formuläret tomt och knappen inaktiv

  Scenariomall: Spara <titel> och välj den som favorit
    När jag lägger till "<titel>" av "<författare>"
    Så är formuläret tomt och knappen inaktiv
    När jag öppnar "Katalog"
    Så innehåller katalogen 14 böcker
    Och finns boken "<titel>" av "<författare>" i katalogen
    Och är hjärtat för "<titel>" omarkerat
    När jag klickar på hjärtat för "<titel>"
    Och jag öppnar "Mina böcker"
    Så finns det 1 exemplar av "<titel>" och inga andra böcker

    Exempel:
      | titel                      | författare     |
      | Raskens                    | Vilhelm Moberg |
      | Å, ä & ö: en liten övning! | Éva Åström     |
      | A                          | B              |

  Scenario: Spara två böcker i följd utan att skriva över den första
    När jag lägger till "Raskens" av "Vilhelm Moberg"
    Och jag lägger till "Gösta Berlings saga" av "Selma Lagerlöf"
    Och jag öppnar "Katalog"
    Så finns boken "Raskens" av "Vilhelm Moberg" i katalogen
    Och finns boken "Gösta Berlings saga" av "Selma Lagerlöf" i katalogen
    Och innehåller katalogen 15 böcker

  Scenario: Två identiska poster får var sin plats i katalogen
    När jag lägger till "Raskens" av "Vilhelm Moberg"
    Och jag lägger till "Raskens" av "Vilhelm Moberg"
    Och jag öppnar "Katalog"
    Så finns det 2 rader för "Raskens" av "Vilhelm Moberg"
    Och innehåller katalogen 15 böcker

  Scenario: Ett mellanslag räknas i dag som en ifylld titel
    När jag anger ett mellanslag som titel och en författare
    Så är knappen för att lägga till en bok aktiv
