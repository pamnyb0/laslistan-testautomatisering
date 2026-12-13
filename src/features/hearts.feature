# language: sv
@US3
Egenskap: Välja och välja bort böcker i katalogen
  Scenariomall: <antal> klick på samma hjärta
    Givet att jag befinner mig i "Katalog"
    När jag gör <antal> klick på hjärtat för "Agile Is a Feeling"
    Så är hjärtat för "Agile Is a Feeling" <läge>
    Och är hjärtat för "The Bugs are Coming" omarkerat
    När jag öppnar "Mina böcker"
    Så finns det <rader> exemplar av "Agile Is a Feeling" och inga andra böcker
    När jag öppnar "Katalog"
    Så är hjärtat för "Agile Is a Feeling" <läge>

    Exempel:
      | antal | läge       | rader |
      | 1     | markerat   | 1     |
      | 2     | omarkerat  | 0     |
      | 3     | markerat   | 1     |

  Scenario: Markera den ena av två böcker med samma titel
    Givet att jag befinner mig i "Lägg till bok"
    När jag lägger till "Hemresan" av "Anna Berg"
    Och jag lägger till "Hemresan" av "Erik Lind"
    Och jag öppnar "Katalog"
    Och jag väljer hjärtat på raden för "Hemresan" av "Erik Lind"
    Så är hjärtat på raden för "Hemresan" av "Anna Berg" omarkerat
    Och är hjärtat på raden för "Hemresan" av "Erik Lind" markerat
    När jag öppnar "Mina böcker"
    Så finns det 1 exemplar av "Hemresan" och inga andra böcker

  Scenario: Hjärtat syns när jag pekar på boken och stannar kvar om jag väljer den
    Givet att jag befinner mig i "Katalog"
    Så är hjärtat för "Why Your Tests Are Lying to You" omarkerat
    När jag pekar på raden för "Why Your Tests Are Lying to You" av "Kent Backdoor"
    Så visas en svagare markering för "Why Your Tests Are Lying to You"
    När jag flyttar bort pekaren från böckerna
    Så är hjärtat för "Why Your Tests Are Lying to You" omarkerat
    När jag klickar på hjärtat för "Why Your Tests Are Lying to You"
    Så är hjärtat för "Why Your Tests Are Lying to You" markerat

  Scenario: Ett snabbt dubbelklick på en vald bok behåller den som enda favorit
    Givet att jag befinner mig i "Katalog"
    När jag klickar på hjärtat för "Agile Is a Feeling"
    Så är hjärtat för "Agile Is a Feeling" markerat
    När jag dubbelklickar på hjärtat för "Agile Is a Feeling"
    Så är hjärtat för "Agile Is a Feeling" markerat
    När jag öppnar "Mina böcker"
    Så finns det 1 exemplar av "Agile Is a Feeling" och inga andra böcker
