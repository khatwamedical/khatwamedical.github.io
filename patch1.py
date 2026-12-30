# -*- coding: utf-8 -*-
s = open('gen.py', encoding='utf-8').read()
old = '''        cards = "".join(card(p) for p in items)'''
assert old in s
new = '''        parts = [card(p) for p in items]
        if len(parts) % 2 == 1 and len(parts) > 1:
            parts[-1] = parts[-1].replace('class="card"', 'class="card wide"')
        cards = "".join(parts)'''
s = s.replace(old, new)
css_add = '''
.card.wide{grid-column:1/-1;flex-direction:row;align-items:stretch}
.card.wide .ph{flex:0 0 42%;aspect-ratio:1/1;border-inline-end:1px solid var(--line)}
.card.wide .bd{flex:1;justify-content:center}
.card.wide h3{min-height:0}
.card.wide .wa{margin-top:8px}
'''
s = s.replace('.block{background:#fff;', css_add + '.block{background:#fff;')
open('gen.py', 'w', encoding='utf-8').write(s)
print('patched')
