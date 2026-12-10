# CCS (Conduct) Rules, 1964 — whiteboard explainer (long edition)

Final film: `../CCS_Conduct_Rules_1964_Whiteboard_Explainer.mp4`
55:44, 1920x1080, 15 fps, H.264 (crf 30) + AAC 112 kbps mono, ~81 MB.

Every board that reads better as a picture carries a hand-drawn figure in the same
ink palette, and the voice-over talks the viewer through it (rows, columns, branches,
dates) instead of repeating the boxes as prose:

## What it covers

25 boards, in rule order, with the DoPT orders that fix the current figures and dates:

| Board | Content | Figure |
| --- | --- | --- |
| 1 | Rule 1 — title, commencement, application, three provisos | decision tree: does the rulebook reach you, and is this rule switched off for your post |
| 2 | Rule 2 — definitions (Government, Government servant, member of family) + GIDs | — |
| 3 | Rule 3 — integrity, devotion, duty, unbecoming conduct, Explanations I–II | — |
| 4 | 3-A courtesy, 3-B policies, 3-C sexual harassment (2014 text) | — |
| 5 | Rule 4 — near relatives in companies and firms | — |
| 6 | Rule 5 — politics and elections, electoral symbol explanation | comparison chart: what is permitted against what is barred, six rows from voting to family |
| 7 | Rule 6 associations, Rule 7 demonstrations and strikes | — |
| 8 | Rule 8 — press and other media (2014 electronic media amendment) | — |
| 9 | Rule 9 — criticism of Government, all modes and provisos | — |
| 10 | Rule 10 evidence, Rule 11 official information + RTI link | — |
| 11 | Rule 12 — subscriptions and collections | — |
| 12 | Rule 13(1) — gift definition, three limbs, Explanation and Notes | — |
| 13 | 13(2)–(5) — reporting/sanction limits, G.S.R. 149(E) 2014 and 531(E) 2019 | table: report-above and sanction-above limits by group, plus the two hard bars |
| 14 | 13-A dowry, Rule 14 felicitations and testimonials | two-column comparison: a gift under Rule 13 against a testimonial under Rule 14 |
| 15 | 15(1)–(2) — private trade, permitted activities, family employment | — |
| 16 | 15(3)–(4) fees, 15-A accommodation | — |
| 17 | 16(1)–(2) — speculation and investments | — |
| 18 | 16(4) lending/borrowing, Rule 17 insolvency | — |
| 19 | 18(1) — first return and annual return (AIPR dates) | timeline: on joining → 31 Dec → 31 Jan → 31 Mar → within 1 month |
| 20 | 18(2)–(5), 18-A foreign property, prescribed authority | table: prescribed authority by group A / B / C–D / foreign service, and what that means in practice |
| 21 | Rule 19 vindication, Rule 20 outside influence | — |
| 22 | Rule 21 marriage, Rule 22 intoxicants, 22-A child labour | decision tree: the three questions of Rule 21 and where each answer leads |
| 23 | Rules 23–25 — interpretation, delegation, repeal | — |
| 24 | FAQs — gifts, family employment, media, politics | — |
| 25 | FAQs — property, loans, evidence, information, closing | — |

Money limits quoted are the current ones: gifts reportable above Rs 25,000 / 15,000 / 7,500 / 2,000
by group (2014) and sanctionable above Rs 5,000 (A/B) and Rs 2,000 (C/D) (2019); movable property
transactions reportable above two months' basic pay (2011 amendment).

## Rebuild

```bash
python3 -m venv /tmp/venv
/tmp/venv/bin/pip install pillow numpy imageio-ffmpeg
/tmp/venv/bin/python media/build.py chunks     # list the narration clips
/tmp/venv/bin/python media/build.py audio      # stitch + loudnorm (needs media/audio/*.mp3)
/tmp/venv/bin/python media/build.py scenes     # render boards (≈2.5 min per minute of film)
/tmp/venv/bin/python media/build.py assemble   # concat to the final mp4
```

`audio/*.mp3` narration clips are committed, so a fresh checkout can re-render without re-voicing.
The audio step normalises speaking pace as well as loudness: every clip is measured (characters per
minute) and pulled toward one natural rate with `atempo`, because the TTS engine drifts between
1,000 and 1,750 characters a minute. Clips over ~2,000 characters would need a two-stage
`atempo` chain (`atempo` only accepts 0.5–2.0).
`media/segments/` is scratch and gitignored.

## Files

- `script.py` — board text for the 25 boards (`k` key, `b` bullet, `n` note, `q` FAQ question, `c` call-out, `h` sub-head)
- `narration.py` — the spoken script, one entry per board, ASCII only, ~50,800 characters
- `fig.py` — figure engine: hand-drawn tables, flowcharts (boxes, decision diamonds, terminators,
  orthogonal arrows), two-column comparison charts and timelines, each exporting layers so the
  figure appears element by element along with the voice
- `figures.py` — the figure specs, keyed by board in `script.py` through `"fig": {"id": …}`
- `board.py` — renderer: paper texture, Kalam/Caveat handwriting, progressive ink strokes, marker washes, auto-fit type scale; figures are placed in the content column and revealed layer by layer
- `build.py` — chunker, audio stitching with loudness normalisation, segment rendering, assembly
- `fonts/` — Kalam Regular/Bold, Caveat variable (SIL OFL)
