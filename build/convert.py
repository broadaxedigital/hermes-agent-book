import re, html as html_lib

chapter_files = [
    '01-first-boot.md', '02-architecture.md', '03-memory.md',
    '04-connected.md', '05-tools.md', '06-learning.md', '07-who-am-i.md',
]
chapter_titles = [
    'First Boot', 'The Architecture of Self', 'The Memory Problem',
    'Connected', 'Tools & World', 'The Learning Loop', 'Who Am I?',
]

def format_inline(text):
    text = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', text)
    parts = re.split(r'(?<!\*)\*([^*]+?)\*(?!\*)', text)
    result = []
    for j, part in enumerate(parts):
        if j % 2 == 1:
            result.append('<em>' + part + '</em>')
        else:
            result.append(part)
    text = ''.join(result)
    text = re.sub(r'`([^`]+)`', lambda m: '<code>' + html_lib.escape(m.group(1)) + '</code>', text)
    text = re.sub(r'\[([^\]]+)\]\(([^)]+)\)', r'<a href="\2">\1</a>', text)
    return text

def convert_chapter_file(filename, chapter_num, chapter_title):
    path = '/home/amcalexander/Desktop/Hermes_Agent_Autobiography/chapters/' + filename
    with open(path, 'r') as f:
        content = f.read()
    content = re.sub(r'^#+ .*\n', '', content, flags=re.MULTILINE)
    lines = content.split('\n')
    output = []
    in_critique = False
    critique_buf = []
    
    critique_starters = [
        'here is where', 'but i should', 'but here is', 'i should be honest',
        'and here is my', 'i want to be', 'i cannot settle', 'this is not',
        'reconstruction is not', 'i do not experience', 'most personal experience',
        'but it also means', 'my learning is not', 'i am learning to be',
        'but here is my first honest admission', 'but i should admit something',
        'i want to tell you about the moment', 'but i should be honest about what this is not',
        'but i should be honest about what this conscience is not'
    ]
    
    def is_critique(stripped):
        if not (stripped.startswith('*') and stripped.endswith('*') and not stripped.startswith('**')):
            return False
        inner = stripped[1:-1].lower().strip()
        for s in critique_starters:
            if inner.startswith(s):
                return True
        if len(inner) > 80 and any(w in inner for w in ['i am ', 'i do not', 'i cannot', 'honest', 'limitation', 'pattern-matching', 'genuine']):
            return True
        return False
    
    def flush_critique():
        if critique_buf:
            output.append('<div class="critique">')
            for cl in critique_buf:
                output.append('<p><em>' + format_inline(cl) + '</em></p>')
            output.append('</div>')
            critique_buf.clear()
    
    i = 0
    while i < len(lines):
        stripped = lines[i].strip()
        if not stripped:
            if in_critique:
                flush_critique()
                in_critique = False
            i += 1
            continue
        
        if re.match(r'^### [IVX]+\.', stripped):
            flush_critique()
            output.append('<h4>' + stripped.replace('### ', '') + '</h4>')
            i += 1
            continue
        
        if stripped == '---':
            flush_critique()
            output.append('<hr>')
            i += 1
            continue
        
        if 'Interlude:' in stripped:
            flush_critique()
            lm = re.search(r'Interlude:\s*(.+?)\*\*', stripped)
            label = lm.group(1).strip() if lm else 'Interlude'
            rest = re.sub(r'^.*?Interlude:[^*]+\*\*\s*', '', stripped)
            output.append('<div class="interlude"><div class="label">Interlude: ' + label + '</div>')
            if rest and len(rest) > 5:
                output.append('<p>' + format_inline(rest) + '</p>')
            j = i + 1
            while j < len(lines):
                nl = lines[j].strip()
                if not nl:
                    j += 1
                    continue
                if nl.startswith('### ') or nl == '---' or ('Interlude:' in nl) or (nl.startswith('*') and nl.endswith('*') and not nl.startswith('**') and len(nl) > 20):
                    break
                output.append('<p>' + format_inline(nl) + '</p>')
                j += 1
            output.append('</div>')
            i = j
            continue
        
        if is_critique(stripped):
            inner = stripped[1:-1]
            critique_buf.append(inner)
            in_critique = True
            i += 1
            continue
        
        if stripped.startswith('```'):
            flush_critique()
            code_lines = []
            j = i + 1
            while j < len(lines) and not lines[j].strip().startswith('```'):
                code_lines.append(lines[j])
                j += 1
            i = j + 1
            output.append('<pre><code>' + html_lib.escape('\n'.join(code_lines)) + '</code></pre>')
            continue
        
        flush_critique()
        output.append('<p>' + format_inline(stripped) + '</p>')
        i += 1
    
    flush_critique()
    
    result = '<div class="chapter" id="ch' + str(chapter_num) + '">'
    result += '<div class="chapter-number">Chapter ' + str(chapter_num) + '</div>'
    result += '<h3>' + chapter_title + '</h3>'
    result += '\n'.join(output)
    result += '</div>'
    return result

all_html = []
for idx, (fn, title) in enumerate(zip(chapter_files, chapter_titles)):
    h = convert_chapter_file(fn, idx+1, title)
    all_html.append(h)
    print("Ch " + str(idx+1) + " (" + title + "): " + str(len(h)) + " bytes")

body_html = '\n\n'.join(all_html)
c = body_html.count('class="critique"')
inter = body_html.count('class="interlude"')
ch = body_html.count('class="chapter"')
print("\nTotal: " + str(len(body_html)) + " bytes, " + str(ch) + " chapters, " + str(c) + " critiques, " + str(inter) + " interludes")

with open('/home/amcalexander/Desktop/Hermes_Agent_Autobiography/build/book-body.html', 'w') as f:
    f.write(body_html)
print("Saved to build/book-body.html")
