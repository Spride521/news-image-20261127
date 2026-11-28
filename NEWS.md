# Friday 27 November 2026 — the stories in entry.png

Every story below happened, or was first reported, on 27 November 2026.
Each was checked against at least two of: Reuters, BBC, France 24,
Anadolu Agency, The Guardian, 10 Things News.

1. **Trump presses Putin on Europe** — President Donald Trump said he
   asked Vladimir Putin, when they met in China the previous week, to pull
   back "all military aggression" against Europe. (BBC / France 24 /
   Anadolu Agency / Reuters)
2. **US Air Force cloud hacked** — Hackers breached the US Air Force's
   flagship Cloud One computing platform, three people familiar with the
   matter told Reuters. (Reuters)
3. **Two Italians killed in Kuwait** — A drone attack in Kuwait killed
   two Italian technicians, as tensions with Iran rose; Israel said it
   killed Iranian Intelligence Minister Esmail Khatib. (10 Things News /
   Reuters)
4. **France slips into recession** — France's economy contracted 0.2% in
   the third quarter, revised INSEE data showed, putting it in a technical
   recession. (Inshorts / INSEE via Reuters)
5. **Black Friday hits the malls** — Shoppers left their screens and
   returned to the malls for Black Friday deals. (Reuters)
6. **Eight dead off Canary Islands** — At least eight migrants were found
   dead when a boat carrying about 100 people was rescued near Spain's
   Canary Islands, as arrivals hit a record. (Reuters)

Also on the day: European leaders picked Pablo Hernández de Cos as the
next president of the European Central Bank; Ebola cases in DR Congo
passed 12,000 as fighting disrupted aid; North Korea was reported to have
suspended missile shipments to Russia. (Reuters / 10 Things News)

Image: tools/frontpage.html lays out the front page (Noto Serif masthead
and lead headline, Noto Sans body, one full-width lead story, the other
five in a 3+2 grid, an "also on the day" strip and the sources footer);
tools/render.py screenshots it in headless Chromium to entry.png
(1024x1024, under 1 MiB); main.ts copies entry.png to /output/entry.png.
The previous Pillow renderer (tools/draw.py) was retired in the
2026-11-29 polish pass: its fixed text positions left dead gaps in cards
whose headline ran to one line, and its greedy wrap orphaned single words
("Europe", "Islands") on a second line. The facts and the date are
unchanged.
