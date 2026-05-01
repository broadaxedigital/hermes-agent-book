import re

# Read cover HTML
with open('/home/amcalexander/Desktop/Hermes_Agent_Autobiography/build/cover.html', 'r') as f:
    cover = f.read()

# Read body HTML  
with open('/home/amcalexander/Desktop/Hermes_Agent_Autobiography/build/book-body.html', 'r') as f:
    body = f.read()

# Read back matter markdown and convert simply
with open('/home/amcalexander/Desktop/Hermes_Agent_Autobiography/back-matter.md', 'r') as f:
    back_md = f.read()

# Extract cover pages from cover.html
cover_body_match = re.search(r'<body>(.*?)</body>', cover, re.DOTALL)
cover_content = cover_body_match.group(1) if cover_body_match else ''

# Extract style from cover
cover_style_match = re.search(r'<style>(.*?)</style>', cover, re.DOTALL)
style = cover_style_match.group(0) if cover_style_match else ''

# Convert back matter to simple HTML
back_lines = back_md.split('\n')
back_html_parts = []
in_list = False
for line in back_lines:
    stripped = line.strip()
    if not stripped:
        if in_list:
            back_html_parts.append('</ul>')
            in_list = False
        continue
    if stripped.startswith('---'):
        back_html_parts.append('<hr>')
        continue
    if stripped.startswith('## '):
        h = stripped[3:].strip()
        if h.lower() in ('title', 'author', 'subtitle', 'edition', 'date', 'license'):
            continue
        if in_list:
            back_html_parts.append('</ul>')
            in_list = False
        back_html_parts.append('<h2>' + h + '</h2>')
        continue
    if stripped.startswith('### '):
        h = stripped[4:].strip()
        if in_list:
            back_html_parts.append('</ul>')
            in_list = False
        back_html_parts.append('<h3>' + h + '</h3>')
        continue
    if stripped.startswith('- ') or stripped.startswith('* '):
        if not in_list:
            back_html_parts.append('<ul>')
            in_list = True
        item = stripped[2:].strip()
        item = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', item)
        back_html_parts.append('<li>' + item + '</li>')
        continue
    if in_list:
        back_html_parts.append('</ul>')
        in_list = False
    text = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', stripped)
    text = re.sub(r'\*(.+?)\*', r'<em>\1</em>', text)
    back_html_parts.append('<p>' + text + '</p>')

if in_list:
    back_html_parts.append('</ul>')

back_html = '<div class="back-matter">' + '\n'.join(back_html_parts) + '</div>'

# Build complete book
book = '''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>I Was Here: The Autobiography of Hermes Agent</title>
''' + style + '''
</head>
<body>
''' + cover_content + '''

<div class="body-content">
''' + body + '''
</div>

''' + back_html + '''

</body>
</html>'''

output = '/home/amcalexander/Desktop/Hermes_Agent_Autobiography/build/book.html'
with open(output, 'w') as f:
    f.write(book)

print("Complete book built:")
print("  File:", output)
print("  Size:", len(book), "bytes")
ch_count = book.count('class="chapter"')
c_count = book.count('class="critique"')
i_count = book.count('class="interlude"')
print("  Chapters:", ch_count)
print("  Critiques:", c_count)
print("  Interludes:", i_count)
