# Teorifrågor om testautomatisering

## 1. Vad skiljer testtyperna åt?

Ett **enhetstest** kontrollerar en liten del av koden för sig. Jag kan till exempel testa att `FavoriteBooks.add` bara sparar en favorit när jag lägger till samma bok två gånger. Ett **integrationstest** kontrollerar samspelet mellan flera delar. När jag anropar `BookStore.toggleFavorite` vill jag se att rätt bok faktiskt hamnar i `FavoriteBooks` och att den finns kvar i katalogen när jag tar bort markeringen.

Ett **regressionstest** kontrollerar att något som fungerade tidigare fortfarande fungerar efter en ändring. Därför kan jag återanvända enhets- och integrationstester eller skriva ett nytt test som fångar en tidigare bugg om den kommer tillbaka. Ett **prestandatest** mäter exempelvis hur svarstiden påverkas när fler studenter hämtar katalogen samtidigt och om tjänsten förblir stabil under belastning.

## 2. Hur arbetar man med TDD?

Jag börjar med ett litet test för ett beteende som saknas och kör det för att se att det misslyckas av rätt anledning. Sedan skriver jag så lite kod som behövs för att testet ska gå igenom. När testerna är gröna kan jag förenkla koden och köra dem igen. Därefter tar jag nästa fall, till exempel vad som ska hända när samma bok markeras en andra gång. Stegen brukar kallas rött, grönt och refaktorering.

## 3. Hur skiljer sig BDD från TDD?

Med TDD låter jag ett misslyckat test styra nästa ändring i koden. BDD bygger vidare på samma idé. Jag beskriver det önskade beteendet med konkreta exempel som utvecklare, testare och beställare kan diskutera tillsammans. Ett exempel är att jag har två favoriter, tar bort den ena och fortfarande ser den andra i Mina böcker. Jag skriver scenariot i Gherkin med Givet, När och Så. Behave kopplar sedan varje steg till en Pythonfunktion som går att återanvända i fler scenarier. Jag kan sedan använda TDD när jag bygger metoderna som gör beteendet möjligt.

## 4. Vilka tester skulle jag välja för en liknande webbsida?

Jag skulle lägga flest enhetstester på reglerna för böcker och favoriter. Två böcker kan ha samma titel, så jag vill tidigt upptäcka om koden råkar välja båda när användaren bara klickar på den ena.

Om sidan hade ett API och en databas skulle jag även testa att rätt bok sparas på rätt konto och att valet finns kvar när listan hämtas på nytt. I webbläsaren skulle jag följa några hela flöden, till exempel lägga till en bok, markera den, kontrollera Mina böcker och jämföra med Statistik. Då kan jag upptäcka om en vy visar gamla uppgifter trots att backend har sparat ändringen.

Jag skulle köra de automatiska testerna vid varje ändring på main för att fånga regressioner. Inför en större lansering skulle jag också mäta svarstider med en stor katalog och flera samtidiga användare. Till sist skulle jag själv prova att välja en favorit med enbart tangentbordet. Ett lyckat musklick säger inget om huruvida det går att nå hjärtat med tabbtangenten.
