# -*- coding: utf-8 -*-
s = open('gen.py', encoding='utf-8').read()
old = ".topbar .cta{display:inline-flex;align-items:center;gap:7px;background:var(--orange);\n  color:#fff;font-weight:600;font-size:14px;padding:9px 14px;border-radius:999px}"
assert old in s
s = s.replace(old, old + "\n.topbar .cta svg{width:17px;height:17px;flex:0 0 17px}")
old2 = ".cat-head h2{font-size:21px;font-weight:800;margin:0}"
assert old2 in s
s = s.replace(old2, ".cat-head h2{font-size:21px;font-weight:800;margin:0;white-space:nowrap}")
old3 = ".cat-head span{font-size:12.5px;color:var(--ink-soft)}"
assert old3 in s
s = s.replace(old3, ".cat-head span{font-size:12.5px;color:var(--ink-soft);text-align:left;flex:0 1 auto}")
open('gen.py', 'w', encoding='utf-8').write(s)
print('patched3')
