# -*- coding: utf-8 -*-
s = open('gen.py', encoding='utf-8').read()
old = "@media(min-width:700px){\n  .grid{grid-template-columns:repeat(3,1fr);gap:16px}"
assert old in s
s = s.replace(old, "@media(min-width:700px){\n  .chips{flex-wrap:wrap;overflow:visible}\n  .grid{grid-template-columns:repeat(3,1fr);gap:16px}")
open('gen.py', 'w', encoding='utf-8').write(s)
print('patched4')
