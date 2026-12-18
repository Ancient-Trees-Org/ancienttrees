# Picking the weekly tree mail's photographs

You choose, nothing else. The mail is made and sent by scripts/weekly_mail.py.

1. Read `out/weekly/week.json`: the week's new trees, `n` is the number on the contact sheets.
2. Look at every `out/weekly/sheet-*.jpg`.
3. Write `out/weekly/pick.json`:

```json
{"best": ["<key>", "six of them"], "good": ["<key>", "..."], "skip": ["<key>", "..."], "focus": {"<key>": [0.5, 0.4]}}
```

- **best**: the six somebody would stop scrolling for, the strongest first. A tree you want to stand under: big, old or strange, filling the frame, in good light, with room for a 4:5 crop. Six different places, at least four countries, and not two of the same kind of picture next to each other (they stand two a row, in your order).
- **good**: every other tree whose photograph is fine to show, nicest first. People see two of these from their own country.
- **skip**: dark, blurred, a bark close-up, a sign, a person as the subject, or no tree to see.
- **focus**: only where a crop from the middle would cut the tree: the point to keep, left to right and top to bottom, 0 to 1.

Every key comes from week.json. Change no other file, commit nothing. Then run `python3 scripts/weekly_mail.py --check-pick` and fix what it says.
