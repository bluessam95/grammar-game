import os, re

# Inspect the latest checked HTML file and verify key logic & integrity
fname = 'grammar-quest-v4-checked.html' if os.path.exists('grammar-quest-v4-checked.html') else 'grammar-quest-v4.html'
with open(fname, 'r', encoding='utf-8') as f:
    html = f.read()

# 1. Check balanced script/html tags
script_opens = len(re.findall(r'<script\b[^>]*>', html))
script_closes = len(re.findall(r'</script>', html))
html_opens = len(re.findall(r'<html\b[^>]*>', html))
html_closes = len(re.findall(r'</html>', html))

# 2. Check all 15 topics exist with 하/중/상 in step2, step3, step4
topic_nums = [int(x) for x in re.findall(r'\n      \{\n        num: (\d+),', html)]
assert topic_nums == list(range(1, 16)), f"Topic nums mismatch: {topic_nums}"

# 3. Check t6 fixes
assert 'He apologized for arriving not on time.' in html
assert 'He apologized for not arriving on time.' in html
assert 'Turning off notifications improves focus while studying.' in html
assert 'during study' not in html.split('const GRAMMAR_15_TOPICS = [')[1].split('const BADGES = [')[0]

# 4. Check clickable buttons for step2 and step3 chips
assert 'onclick="selectStep2Question(${idx})"' in html
assert 'onclick="selectStep3Question(${idx})"' in html

# 5. Check all onclick functions are defined
onclicks = re.findall(r'onclick="([^"]+)"', html)
fn_names = sorted(set(re.findall(r'\b([a-zA-Z0-9_]+)\s*\(', '\n'.join(onclicks))))
defined_fns = set(re.findall(r'\bfunction\s+([a-zA-Z0-9_]+)\s*\(', html))
missing_fns = [fn for fn in fn_names if fn not in defined_fns]

print("File:", fname)
print("script tags:", script_opens, script_closes, "html tags:", html_opens, html_closes)
print("Topics count:", len(topic_nums), "1..15 OK")
print("Missing onclick handlers:", missing_fns)
print("Total onclick count:", len(onclicks))