#!/usr/bin/env python3
"""Anti-slop + validity lint for single-file landing pages.

Usage: python3 tools/lint.py [file.html]
Exits non-zero if any check FAILs. Checks codified from:
  - Anthropic frontend-design skill (the five AI-generated-page clusters)
  - unslop skill (Damir Sokolovsky, CC BY 4.0)
  - hallmark Floor rules (Nutlope) — applied, skill not installed
  - Vercel Web Interface Guidelines
"""
import re
import sys
from html.parser import HTMLParser

path = sys.argv[1] if len(sys.argv) > 1 else "index.html"
src = open(path, encoding="utf-8").read()
fails = []


def report(ok, name, detail=""):
    print(("ok:   " if ok else "FAIL: ") + name + ("" if ok or not detail else " — " + detail))
    if not ok:
        fails.append(name)


# 1. emoji / dingbats / arrows as decoration
m = re.findall(r'[\U0001F000-\U0001FAFF←-⇿☀-➿⬀-⯿]', src)
report(not m, "no emoji/dingbat/arrow glyphs", f"found {sorted(set(m))[:8]}")

# 2. ALL-CAPS eyebrow labels
report(not re.search(r'text-transform:\s*(uppercase|capitalize)', src), "no uppercase/capitalize transforms")

# 3. gradients, glows, shadows, blur chrome
report(not re.search(r'gradient|box-shadow|backdrop-filter|filter:\s*blur', src), "no gradients/glows/shadows/blur")

# 4. transition:all or animated layout properties
bad = re.findall(r'transition:[^;]*\ball\b|transition[^;]*\b(?:width|height|top|left)\b', src)
report(not bad, "no transition:all or layout-prop transitions", str(bad[:3]))

# 5. outline:none is only legal with a focus-visible replacement
has_none = bool(re.search(r'outline:\s*none', src))
report((not has_none) or ':focus-visible' in src, "outline:none has focus-visible replacement")

# 6. external dependencies (Google Fonts only)
ext = [h for h in re.findall(r'<(?:script[^>]+src|link[^>]+href)="([^"]+)"', src)
       if not h.startswith(("https://fonts.googleapis.com", "https://fonts.gstatic.com", "#", "data:"))]
report(not ext, "no external deps beyond Google Fonts", str(ext[:3]))

# 7. hype words
hype = re.findall(r'supercharge|seamless|unleash|magic|revolutioniz|game-chang|next-generation|AI-powered|everything you need|empower', src, re.I)
report(not hype, "no hype words", str(sorted(set(hype))[:6]))

# 8. italic emphasis
report(not re.search(r'<em>|<i>|font-style:\s*italic', src), "no italic emphasis")

# 9. literal three-dot ellipsis in visible copy (should be the … character)
visible = re.sub(r'<script.*?</script>|<style.*?</style>|<!--.*?-->', '', src, flags=re.S)
report('...' not in visible, "no literal '...' (use …)")

# 10. every color goes through the :root token block
css = re.search(r'<style>(.*?)</style>', src, re.S)
if css:
    root = re.search(r':root\s*\{.*?\}', css.group(1), re.S)
    rest = css.group(1).replace(root.group(0), "") if root else css.group(1)
    lits = re.findall(r'#[0-9A-Fa-f]{3,8}\b', rest)
    report(not lits, "all colors tokenized (:root only)", str(lits[:5]))
else:
    report(True, "all colors tokenized (:root only)")

# 11. HTML tag balance
VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link",
        "meta", "param", "source", "track", "wbr"}


class Balance(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.stack = []
        self.errs = []

    def handle_starttag(self, t, a):
        if t not in VOID:
            self.stack.append(t)

    def handle_endtag(self, t):
        if t in VOID:
            return
        if self.stack and self.stack[-1] == t:
            self.stack.pop()
        else:
            self.errs.append(f"</{t}>")


p = Balance()
p.feed(src)
p.close()
report(not p.errs and not p.stack, "HTML tag balance", f"mismatch {p.errs[:3]} unclosed {p.stack[:3]}")

# 12. accessibility floor present
report('prefers-reduced-motion' in src and 'focus-visible' in src, "reduced-motion + focus-visible present")

print()
if fails:
    print(f"{len(fails)} FAIL: {', '.join(fails)}")
    sys.exit(1)
print("all checks passed")