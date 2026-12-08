#!/usr/bin/env python3
"""Embed the built-in word sets into ../index.html.

Run after editing any file in sets/:  python3 sets/build.py
The page reads them from the BUILTIN_SETS constant between the SETS markers,
so it keeps working as a single file (artifact, GitHub Pages, or opened locally).
"""
import json, pathlib, re
here = pathlib.Path(__file__).resolve().parent
ORDER = ['biochemistry', 'physiology', 'histology', 'anatomy', 'neuroscience']
sets = [{'id': n, 'text': (here / f'{n}.txt').read_text(encoding='utf-8')} for n in ORDER]
tpl = (here / 'template.txt').read_text(encoding='utf-8')
js = lambda v: json.dumps(v, ensure_ascii=False).replace('</', '<\\/')
block = f"/*SETS:BEGIN*/const BUILTIN_SETS={js(sets)},SET_TEMPLATE={js(tpl)};/*SETS:END*/"
page = here.parent / 'index.html'
html = page.read_text(encoding='utf-8')
new, n = re.subn(r'/\*SETS:BEGIN\*/.*?/\*SETS:END\*/', lambda m: block, html, flags=re.S)
assert n == 1, 'SETS markers not found in index.html'
page.write_text(new, encoding='utf-8')
print(f'embedded {len(sets)} sets, index.html is {len(new.encode())//1024} KB')
