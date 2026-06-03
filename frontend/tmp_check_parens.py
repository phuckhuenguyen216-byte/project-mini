from pathlib import Path

text = Path('src/components/project/pages/ShopPage.jsx').read_text(encoding='utf-8')
paren = 0
in_s = None
escaped = False
for idx, ch in enumerate(text, 1):
    if in_s:
        if escaped:
            escaped = False
            continue
        if ch == '\\':
            escaped = True
            continue
        if ch == in_s:
            in_s = None
        continue
    if ch in ('"', "'", '`'):
        in_s = ch
        continue
    if ch == '(':
        paren += 1
    elif ch == ')':
        paren -= 1
        if paren < 0:
            print('negative at', idx)
            break
else:
    print('final paren balance', paren)
