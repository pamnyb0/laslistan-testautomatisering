# language: sv
@US2
Egenskap: Se vilka böcker som finns i katalogen
  Scenario: Varje bok har en titel, en författare och ett omarkerat hjärta
    Givet att jag befinner mig i "Katalog"
    Så innehåller katalogen följande böcker utan favoritmarkering
      | titel                                   | författare              |
      | Ormar på ett plan: En Python-berättelse | Guido van Rossum        |
      | The Pragmatic Procrastinator            | Dave Thomasson          |
      | Python för folk som hatar ormar         | Monty Pythonsson        |
      | Why Your Tests Are Lying to You         | Kent Backdoor           |
      | Playwright: Click It Till You Make It   | Microslop Browserdóttir |
      | Git Blame and Other Ways to Lose Friends | Linus Torvalds          |
      | Learn Python in 21 Years                | Sams Teachyourself      |
      | Agile Is a Feeling                      | Jeff Sutherland         |
      | Playwright: Waiting for Selectors       | Samuel Barclay Beckett  |
      | Stack Overflow: A Love Story            | Copy Pasta              |
      | My First Regex (And Last)               | Larry Wallström         |
      | The Developer Who Knew Nothing          | George R.R. Martin      |
      | The Bugs are Coming                     | George R.R. Martin      |
