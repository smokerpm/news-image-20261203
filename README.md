# The World Today — Thursday, 3 December 2026

A single front page that sums up the world news of 3 December 2026 in one
image: a newspaper-style page with the masthead **THE WORLD TODAY**, the
dateline **THURSDAY, 3 DECEMBER 2026**, six main stories in two columns, and
a strip of three shorter items along the foot of the page.

## The six main stories

1. **Kim ends Beijing visit after Xi talks.** North Korea's leader wraps up
   his first state visit to China since 1982. He arrived by armoured train,
   was received with a ceremony at the Great Hall of the People, heard Xi
   promise unwavering support, and shared tea with him at Zhongnanhai
   before leaving Beijing for Tianjin.
2. **224 dead as migrant boat sinks off Mauritania.** A wooden boat carrying
   395 people from Bargny, Senegal, capsized off Nouadhibou on 1 December.
   Only 171 people survived, making it the worst disaster on the Atlantic
   migrant route in 2026.
3. **Epstein files bill reaches Trump's desk.** After the House passed the
   Epstein Files Transparency Act II by 419–4, the Senate approved it by
   unanimous consent on 2 December. The bill lets survivors and state
   attorneys general sue the Justice Department over withheld files; it now
   awaits the President's signature.
4. **Bougainville independence bid rejected.** Papua New Guinea's parliament
   declined to ratify the result of Bougainville's independence referendum,
   in which 97.7% voted in favour. Bougainville's president, Ishmael
   Toroama, vowed to keep pressing the case, while PNG's prime minister
   promised a pathway toward independence.
5. **California counts the cost of a record storm.** An El Niño storm broke
   rainfall records on 1–2 December — Thousand Oaks recorded 10.11 inches
   in a single day. Dozens of people were rescued from floods, a 72-year-old
   man is missing and feared dead after being buried by a mudflow at Lake
   Sherwood, and the landslide threat continues.
6. **Supreme Court signals AR-15 bans may fall.** After more than two hours
   of argument on 2 December, the Court's conservative majority indicated
   that bans on AR-15 rifles in Connecticut and Cook County, Illinois, could
   be struck down. Justice Barrett looks like the deciding vote, a ruling is
   expected in June, and about eleven states have similar bans.

## The footer strip

- **India** — the Lok Sabha passed a delimitation and women's reservation
  bill with 363 votes; parliament grows to 850 seats, with a 33% quota for
  women.
- **Israel** — the military demolished six Jewish settler outposts in the
  West Bank in a rare crackdown on settler violence.
- **Germany** — a €6.7 billion (about $7.3 billion) space-defence package is
  planned for the armed forces.

## The image

`entry.png` is the front page itself as a 1024×1024 JPEG: masthead,
dateline, six stories and footer strip laid out as one newspaper page
(330,160 bytes, SHA-256
`5854f74a16db4b079f44ad771e60b483b056a1721bbcdb40ca56a0ccd3339047`).

## How to run

`main.py` needs Python 3.13 and nothing else — standard library only, no
network, no clock, no randomness. It copies `entry.png` into the output
directory and verifies the copy byte for byte.

```sh
MAKEFUN_OUTPUT_DIR=/output python3 main.py
```

The output directory defaults to `/output` when `MAKEFUN_OUTPUT_DIR` is not
set. The script checks the source file's size and SHA-256 digest, checks
that it is a JPEG (starts with `FFD8`, ends with `FFD9`), copies it, and
then checks the copy the same way. If any check fails it prints an error
and exits with code 1. A date other than `2026-12-03` — passed with
`MAKEFUN_DATE` or as the first argument — is refused the same way, because
this entry covers 3 December 2026 only. Running the script twice gives a
byte-identical `entry.png` both times.
