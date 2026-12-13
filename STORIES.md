# User stories för Läslistan

Varje berättelse har en egen feature-fil med samma märkning. Scenarierna utgår från en ny session på [Läslistan](https://tap-vt26-testautomatisering.github.io/exam/).

## US1 Navigering

Som läsare vill jag kunna växla mellan de fyra vyerna och se vilken jag är i, så att jag enkelt hittar tillbaka till katalogen.

**Acceptanskriterier.** Katalog visas när sidan öppnas. Knappen för den aktuella vyn är inaktiv. De tre andra knapparna går att använda och visar rätt innehåll. Endast en vy visas åt gången. Byter jag vy finns mina val kvar. Laddar jag om sidan återgår jag till den ursprungliga katalogen och favoritlistan töms.

[Scenarier för navigering](src/features/navigation.feature)

## US2 Katalog

Som student vill jag se titel och författare för varje bok, så att jag kan välja vad jag vill läsa.

**Acceptanskriterier.** De 13 böckerna i startkatalogen visas med rätt titel och författare. Varje bok har ett eget hjärta och ingen bok är markerad från början.

[Scenarier för katalogen](src/features/catalog.feature)

## US3 Favoritmarkering

Som läsare vill jag kunna markera och avmarkera en bok direkt i katalogen, så att jag kan ändra mitt val utan att påverka andra böcker.

**Acceptanskriterier.** När jag pekar på en bok visas ett svagt hjärta. Om jag väljer boken blir hjärtat tydligare och finns kvar när jag flyttar pekaren. Varje klick växlar markeringen. Efter ett eller tre klick är boken vald och efter två är den avvald. Ett dubbelklick på en redan vald bok ska lämna den vald utan att skapa en dubblett. Markeringen finns kvar när jag byter vy och går tillbaka. Böcker med samma titel ska gå att välja var för sig.

[Scenarier för hjärtan](src/features/hearts.feature)

## US4 Mina böcker

Som student vill jag se mina valda titlar samlade, så att jag slipper leta i hela katalogen.

**Acceptanskriterier.** En tom lista visar en förklarande text. När jag väljer flera böcker visas bara de valda titlarna i katalogens ordning. Om jag tar bort ett val i katalogen finns övriga titlar kvar. När jag tar bort den sista visas den förklarande texten igen.

[Scenarier för Mina böcker](src/features/favorites.feature)

## US5 Lägg till bok

Som läsare vill jag kunna lägga till en bok med titel och författare, så att jag kan välja den som favorit även om den saknades i katalogen.

**Acceptanskriterier.** Knappen är inaktiv så länge något fält är tomt. När jag sparar läggs boken till utan markering och formuläret töms. Jag kan lägga till fler böcker direkt. Om jag lämnar vyn utan att spara ska katalogen vara oförändrad och formuläret tomt när jag kommer tillbaka.

**Observerat beteende.** Sidan tillåter identiska poster och aktiverar knappen även om titeln bara innehåller ett mellanslag. Två scenarier dokumenterar detta så att en framtida ändring av valideringen blir synlig.

[Scenarier för formuläret](src/features/add_book.feature)

## US6 Statistik

Som läsare vill jag se hur många böcker katalogen innehåller och hur många jag har markerat, så att jag kan jämföra mitt urval med hela utbudet.

**Acceptanskriterier.** Från början visas 13 böcker och 0 favoriter. En ny bok ökar bara totalen. Ett klick på ett hjärta ändrar bara antalet favoriter. Siffrorna ska stämma även när alla eller inga böcker är valda.

[Scenarier för Statistik](src/features/statistics.feature)
