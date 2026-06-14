import re

with open('pajarote.svg', 'r', encoding='utf-8') as f:
    content = f.read()

counter = [0]
def repl(m):
    counter[0] += 1
    return f'<path id="path_{counter[0]}"'

new_content = re.sub(r'<path\b', repl, content)

with open('pajarote.svg', 'w', encoding='utf-8') as f:
    f.write(new_content)

print(f'Added IDs to {counter[0]} paths.')
