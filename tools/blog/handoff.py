"""네이버 블로그 게시 인계 자료를 handoff/blog/ 에 만든다(ASIDE가 읽는 자료).
사용: python3 tools/blog/handoff.py <게시용.html> <card.png> <thumbnail.png> <YYYY-MM-DD> [출력폴더=handoff/blog]
만드는 것: post.html, parts.html, thumbnail_blog.png(가로 530), card_blog.png(가로 520), blog.txt
"""
import re, sys, os, shutil, subprocess, datetime
from PIL import Image
post, card, thumb, day = sys.argv[1:5]
out = sys.argv[5] if len(sys.argv) > 5 else "handoff/blog"
os.makedirs(out, exist_ok=True)
d = datetime.date.fromisoformat(day)
base = "https://sagoclaim-tech.github.io/labor-briefing/" + out.strip("/") + "/"
s = open(post, encoding="utf-8").read()
title = re.search(r"<title>(.*?)</title>", s, re.S).group(1).strip()
tags = re.search(r'var TAGS\s*=\s*"([^"]+)"', s).group(1).strip()
assert len(tags.split()) == 15, "태그가 15개가 아님"
assert "%d년 %d월 %d일" % (d.year, d.month, d.day) in title, "제목 날짜가 발행일과 다름"
shutil.copyfile(post, os.path.join(out, "post.html"))
here = os.path.dirname(os.path.abspath(__file__))
subprocess.run([sys.executable, os.path.join(here, "split.py"), post, os.path.join(out, "parts.html")], check=True)
for src, name, w in ((thumb, "thumbnail_blog.png", 530), (card, "card_blog.png", 520)):
    im = Image.open(src).convert("RGB")
    im.resize((w, round(im.height * w / im.width)), Image.LANCZOS).save(os.path.join(out, name), optimize=True)
v = d.strftime("%Y%m%d")
yoil = "월화수목금토일"[d.weekday()]
open(os.path.join(out, "blog.txt"), "w", encoding="utf-8").write(
    "date: %s\ntitle: %s\ncategory: 매일 노동뉴스 요약\nparts_url: %sparts.html?v=%s\n"
    "kakao_post_date: %s(%s)\nthumbnail_url: %sthumbnail_blog.png?v=%s\ncard_url: %scard_blog.png?v=%s\ntags: %s\n"
    % (day, title, base, v, d.strftime("%Y.%m.%d"), yoil, base, v, base, v, tags))
print(open(os.path.join(out, "blog.txt"), encoding="utf-8").read())
