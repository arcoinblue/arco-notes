# Word sets

Shortcuts and autocomplete words for Margin, one plain-text file per set.
Copy `template.txt` to start your own, then import it in the **Shortcuts** tab (**Import .txt**).

## Format (v1)

```
# title: 생리학 Physiology      ← names the set (optional; otherwise the file name)
# any other line starting with # is a note
rmp = resting membrane potential ← shortcut: "short = full", no spaces in "short"
na+ = Na⁺
action potential                 ← any other line is an autocomplete word or phrase
활동전위
```

- UTF-8 text, one entry per line, blank lines ignored.
- Shortcuts expand after a space or punctuation; Backspace right after undoes. They are case-sensitive.
- Words are offered while typing; **Tab** accepts. Korean needs 2 syllables typed, English 3 letters. Phrases match across spaces (`action po` → `action potential`).
- If two sets define the same shortcut, the later one in the list wins; your own list in the Shortcuts tab wins over all sets.
- Importing a file whose title matches an imported set replaces it.

## Built-in sets

On by default, each can be unticked in the Shortcuts tab.

| File | Set | Source |
| --- | --- | --- |
| `biochemistry.txt` | 생화학 | 2026 생화학2 (대사생화학) syllabus |
| `physiology.txt` | 생리학 | 2026-1 의학과 1학년 schedule |
| `histology.txt` | 조직학 | 2026-1 의학과 1학년 schedule |
| `anatomy.txt` | 해부학 | 2026-1 의학과 1학년 schedule (current Korean anatomy terms) |
| `neuroscience.txt` | 기초신경과학 | 2026-1 의학과 1학년 schedule (no syllabus) |

After editing any of these files run `python3 sets/build.py`, which embeds them into `index.html` so the page still works as one file.
