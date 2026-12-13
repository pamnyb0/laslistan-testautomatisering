# Läslistan

Pamela Nyberg | TAP VT26D | Testautomatisering och testverktyg

Examinationsprojekt för G- och VG-kraven. Pythonmodellen hanterar en egen boklista i minnet. Webbläsartesterna körs mot [Läslistan](https://tap-vt26-testautomatisering.github.io/exam/) och behöver ingen lokal webbserver.

## Installation och körning

Python 3.12 (CI) eller 3.14 (testat lokalt). Kör från projektets rotmapp i PowerShell:

```powershell
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m playwright install chromium
.\.venv\Scripts\python.exe -m pytest -q
.\.venv\Scripts\python.exe -m behave
```

På macOS/Linux används `python3 -m venv .venv` och `.venv/bin/python` för övriga kommandon. På Linux kan `.venv/bin/python -m playwright install --with-deps chromium` behövas. Internetanslutning krävs.

## Vad testas?

| Testsvit | Innehåll | Antal |
| --- | --- | ---: |
| Pytest: enhetstest | Alla fyra metoderna, validering, id:n och favoriter | 14 |
| Pytest: integrationstest | Samspel mellan BookStore och FavoriteBooks | 7 |
| Behave + Playwright | Katalog, formulär, favoriter, statistik, navigering och omladdning | 35 scenarier |

Jag använder Pytest för att testa Pythonkoden och Behave och Playwright för att testa webbsidan. Med Page Objects kan jag återanvända kod. Scenariomallar gör att jag kan testa flera olika fall med samma scenario. Varje scenario börjar med en ny webbläsarsession.

I [STORIES.md](STORIES.md) finns mina user stories och i [ANSWERS.md](ANSWERS.md) finns svaren på teorifrågorna.

## CI

[GitHub Actions](.github/workflows/tests.yml) kör alla tester automatiskt när jag pushar till `main`. Testerna körs även vid pull requests till `main` och kan startas manuellt.

Källor: [Läslistans källkod](https://github.com/tap-vt26-testautomatisering/exam) och [kursens Playwright/BDD-exempel](https://github.com/tap-vt26-testautomatisering/08_playwright_bdd).
