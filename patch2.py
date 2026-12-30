# -*- coding: utf-8 -*-
s = open('gen.py', encoding='utf-8').read()

# wide card also when a section has a single item
old = "        if len(parts) % 2 == 1 and len(parts) > 1:"
assert old in s
s = s.replace(old, "        if len(parts) % 2 == 1:")

# add test strips product to the glucose category
anchor = '''    ("neb", "نيبولايزر منزلي"'''
assert anchor in s
strips = '''    ("strips", "شرائط اختبار السكر", "strips", "glucose",
     "شرائط اختبار لجهاز قياس السكر، بتتوفر بالعلبة حسب عدد الشرائط اللي محتاجها."),
'''
s = s.replace(anchor, strips + anchor)
open('gen.py', 'w', encoding='utf-8').write(s)
print('patched2')
