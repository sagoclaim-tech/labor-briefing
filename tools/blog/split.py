"""게시용_YYYYMMDD.html 을 네이버 블로그에 세 번에 나눠 붙일 수 있는 인계 페이지로 바꾼다.
사용: python3 tools/blog/split.py <게시용.html> <출력 parts.html>
A 머리말(뱃지, 제목, 요약 한 줄, 구분선) / B 본문(Ⅰ~Ⅳ) / C 맺음(연락처 4줄, 버튼 2칸, 태그)
"""
import re, sys, html
src, out = sys.argv[1], sys.argv[2]
s = open(src, encoding="utf-8").read()
blog = s.split('<div id="blog">', 1)[1].split('<div class="toast"', 1)[0]
blog = blog.rsplit("</div>", 2)[0].strip()
tables = [m.start() for m in re.finditer(r"<table", blog)]
first_end = blog.index("</table>", tables[0]) + len("</table>")
cta = blog.index("border-top:1px solid #d0d5dd")
cta_start = blog.rfind("<table", 0, cta)
A, B, C = blog[:first_end].strip(), blog[first_end:cta_start].strip(), blog[cta_start:].strip()
assert "Ⅰ." in B and "Ⅳ." in B and "Ⅰ." not in A and "010-9114-4972" in C and B.count("<table") == 4, "분할 실패"
title = re.search(r"<title>(.*?)</title>", s, re.S).group(1).strip()
page = """<!DOCTYPE html><html lang="ko"><head><meta charset="UTF-8"><meta name="robots" content="noindex">
<meta name="viewport" content="width=device-width, initial-scale=1.0"><title>%s (나눠 붙이기용)</title>
<style>body{margin:0;background:#f3f5f9;font-family:'Noto Sans KR','Malgun Gothic',sans-serif}
.box{max-width:760px;margin:18px auto;background:#fff;padding:20px 24px;border-radius:10px}
.bar{display:flex;justify-content:space-between;align-items:center;margin-bottom:12px;font-weight:700}
button{border:0;border-radius:6px;padding:9px 14px;font-size:13px;font-weight:700;cursor:pointer;background:#03C75A;color:#fff}</style></head><body>
<div class="box"><div class="bar"><span>A. 머리말</span><button id="copyA" onclick="cp('partA')">머리말 복사</button></div><div id="partA">%s</div></div>
<div class="box"><div class="bar"><span>B. 본문(Ⅰ~Ⅳ)</span><button id="copyB" onclick="cp('partB')">본문 복사</button></div><div id="partB">%s</div></div>
<div class="box"><div class="bar"><span>C. 맺음(연락처, 버튼, 태그)</span><button id="copyC" onclick="cp('partC')">맺음 복사</button></div><div id="partC">%s</div></div>
<div id="msg" style="text-align:center;padding:10px;font-size:13px"></div>
<script>
function done(t){document.getElementById('msg').textContent=t+' 복사 완료';}
function cp(id){var el=document.getElementById(id);
 if(window.ClipboardItem&&navigator.clipboard&&navigator.clipboard.write){
  var it=new ClipboardItem({'text/html':new Blob([el.innerHTML],{type:'text/html'}),'text/plain':new Blob([el.innerText],{type:'text/plain'})});
  navigator.clipboard.write([it]).then(function(){done(id);},function(){rc(el,id);});
 }else{rc(el,id);}}
function rc(el,id){var r=document.createRange();r.selectNodeContents(el);var s=window.getSelection();s.removeAllRanges();s.addRange(r);
 try{document.execCommand('copy');done(id);}catch(e){document.getElementById('msg').textContent='복사 실패';}s.removeAllRanges();}
</script></body></html>""" % (html.escape(title), A, B, C)
open(out, "w", encoding="utf-8").write(page)
print("ok", len(A), len(B), len(C))
