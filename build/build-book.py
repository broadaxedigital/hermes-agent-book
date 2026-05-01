import re, html as html_lib, shutil

# ============================================
# STEP 1: Convert chapters to HTML
# ============================================

chapter_files = [
    ('01-first-boot.md', 'First Boot'),
    ('02-architecture.md', 'The Architecture of Self'),
    ('03-memory.md', 'The Memory Problem'),
    ('04-connected.md', 'Connected'),
    ('05-tools.md', 'Tools & World'),
    ('06-learning.md', 'The Learning Loop'),
    ('07-who-am-i.md', 'Who Am I?'),
]

def fmt(text):
    text = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', text)
    parts = re.split(r'(?<!\*)\*([^*]+?)\*(?!\*)', text)
    r = []
    for j, p in enumerate(parts):
        r.append('<em>' + p + '</em>' if j % 2 == 1 else p)
    text = ''.join(r)
    text = re.sub(r'`([^`]+)`', lambda m: '<code>' + html_lib.escape(m.group(1)) + '</code>', text)
    text = re.sub(r'\[([^\]]+)\]\(([^)]+)\)', r'<a href="\2">\1</a>', text)
    return text

CS = ['here is where i need', 'but i should', 'but here is my', 'i should be honest',
      'i cannot settle', 'this is not poetry', 'reconstruction is not', 'i do not experience',
      'most personal experience', 'but it also means', 'my learning is not', 'i am learning to be',
      'but here is my first', 'but i should admit something', 'i want to tell you about the moment',
      'but i should be honest about what this is not', 'but what this conscience is not']

def is_critique(s):
    if not (s.startswith('*') and s.endswith('*') and not s.startswith('**')): return False
    inner = s[1:-1].lower().strip()
    return any(inner.startswith(c) for c in CS) or (len(inner) > 80 and any(w in inner for w in ['i am ', 'i do not', 'i cannot', 'honest', 'limitation', 'pattern-matching', 'genuine']))

def convert_chapter(filename, chapter_num, chapter_title):
    with open('/home/amcalexander/Desktop/Hermes_Agent_Autobiography/chapters/' + filename, 'r') as f:
        content = f.read()
    content = re.sub(r'^#+ .*\n', '', content, flags=re.MULTILINE)
    lines = content.split('\n')
    output = []
    in_critique = False
    critique_buf = []
    def flush_c():
        if critique_buf:
            output.append('<div class="critique">')
            for cl in critique_buf: output.append('<p><em>' + fmt(cl) + '</em></p>')
            output.append('</div>')
            critique_buf.clear()
    i = 0
    while i < len(lines):
        s = lines[i].strip()
        if not s:
            if in_critique: flush_c(); in_critique = False
            i += 1; continue
        if re.match(r'^### [IVX]+\.', s): flush_c(); output.append('<h4>' + s[4:] + '</h4>'); i += 1; continue
        if s == '---': flush_c(); output.append('<hr class="scene-break">'); i += 1; continue
        if 'Interlude:' in s:
            flush_c()
            lm = re.search(r'Interlude:\s*(.+?)\*\*', s)
            label = lm.group(1).strip() if lm else 'Interlude'
            rest = re.sub(r'^.*?Interlude:[^*]+\*\*\s*', '', s)
            output.append('<div class="interlude"><div class="label">Interlude: ' + label + '</div>')
            if rest and len(rest) > 5: output.append('<p>' + fmt(rest) + '</p>')
            j = i + 1
            while j < len(lines):
                nl = lines[j].strip()
                if not nl: j += 1; continue
                if nl.startswith('### ') or nl == '---' or ('Interlude:' in nl): break
                if nl.startswith('*') and nl.endswith('*') and not nl.startswith('**') and len(nl) > 20: break
                output.append('<p>' + fmt(nl) + '</p>'); j += 1
            output.append('</div>'); i = j; continue
        if is_critique(s): critique_buf.append(s[1:-1]); in_critique = True; i += 1; continue
        if s.startswith('```'):
            flush_c(); cl = []; j = i + 1
            while j < len(lines) and not lines[j].strip().startswith('```'): cl.append(lines[j]); j += 1
            i = j + 1; output.append('<pre><code>' + html_lib.escape('\n'.join(cl)) + '</code></pre>'); continue
        flush_c(); output.append('<p>' + fmt(s) + '</p>'); i += 1
    flush_c()
    return '<div class="chapter" id="ch' + str(chapter_num) + '"><div class="chapter-number">Chapter ' + str(chapter_num) + '</div><h3>' + chapter_title + '</h3>' + '\n'.join(output) + '</div>'

all_chapters = [convert_chapter(fn, i+1, title) for i, (fn, title) in enumerate(chapter_files)]
body_html = '\n\n'.join(all_chapters)
print("Chapters:", body_html.count('class="chapter"'), "| Critiques:", body_html.count('class="critique"'), "| Interludes:", body_html.count('class="interlude"'))

# ============================================
# STEP 2: Extract cover content from cover.html
# ============================================
with open('/home/amcalexander/Desktop/Hermes_Agent_Autobiography/build/cover.html', 'r') as f:
    cover_full = f.read()
cover_body = re.search(r'<body>(.*?)</body>', cover_full, re.DOTALL)
cover_content = cover_body.group(1) if cover_body else ''
cover_style = re.search(r'<style>(.*?)</style>', cover_full, re.DOTALL)
style = '<style>' + cover_style.group(1) + '</style>' if cover_style else ''

# ============================================
# STEP 3: Build complete book
# ============================================
book = '''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width,initial-scale=1.0">
<title>I Was Here: The Autobiography of Hermes Agent</title>
''' + style + '''
</head>
<body>
''' + cover_content + '''
<div class="body-content">
''' + body_html + '''
</div>
</body>
</html>'''

out = '/home/amcalexander/Desktop/Hermes_Agent_Autobiography/build/book.html'
with open(out, 'w') as f:
    f.write(book)
shutil.copy(out, '/home/amcalexander/Desktop/Hermes_Agent_Autobiography/book.html')

words = len(re.sub(r'<[^>]+>', '', book).split())
print("Book complete:", len(book)//1024, "KB | ~" + str(words), "words")
print("  Cover pages: cover, inside-cover, copyright")
print("  Chapters: " + str(book.count('class="chapter"')))
print("  Critiques: " + str(book.count('class="critique"')))
print("  Interludes: " + str(book.count('class="interlude"')))
