#!/usr/bin/env python3
"""피드 리메이크(remake.html)를 피드 메이커(index.html)에서 만들어 낸다.

remake.html 은 손으로 고치지 않는다. index.html 을 고친 뒤 이 스크립트를 다시 돌리면
같은 카드 규격(글자 위치·크기·로고·번호)이 그대로 따라온다.

    python3 feedmaker/build_remake.py
"""
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
SRC, OUT = HERE / "index.html", HERE / "remake.html"


def rep(s, old, new):
    if s.count(old) != 1:
        sys.exit(f"::error::index.html 에서 바꿀 곳을 못 찾았어요 ({s.count(old)}곳): {old[:60]!r}")
    return s.replace(old, new)


s = SRC.read_text(encoding="utf-8")

s = rep(s, "<title>멘티스 피드 메이커</title>", "<title>멘티스 피드 리메이크</title>")
s = rep(s, "<h1>멘티스 <span>피드 메이커</span></h1>", "<h1>멘티스 <span>피드 리메이크</span></h1>")
s = rep(s, "<p>기존 피드를 보여주면 디자인과 말투를 익히고, 글만 넣으면 같은 결의 카드 슬라이드와 캡션을 만들어요.</p>",
        "<p>다른 곳에서 만든 카드를 넣으면 글자를 읽어서 맨티스 규격 카드로 다시 짜요. 사진만 새로 넣으면 끝나요.</p>")

# 1단계: 기존 피드 불러오기 (레퍼런스 분석 자리는 숨기고 팀 기본 스타일을 그대로 쓴다)
s = rep(s, '  <!-- STAGE 1 -->\n  <section class="stage" aria-labelledby="h1s">', '''  <!-- REMAKE -->
  <section class="stage" aria-labelledby="h0s">
    <div class="stage-head"><div class="stage-num">1</div><div><h2 id="h0s">기존 피드 불러오기</h2><p>예전에 만든 카드 이미지를 한 게시물 단위로 넣으세요. 표지·번호·로고를 빼고 글자만 읽어서 맨티스 규격(팀 기본 스타일)으로 다시 만들어요.</p></div></div>
    <div class="grid2">
      <div class="col">
        <label class="drop" id="rmDrop" for="rmInput">
          <input type="file" id="rmInput" accept="image/*" multiple>
          <strong>카드 이미지 넣기</strong>
          <span>표지부터 마지막 장까지 한 번에 골라 주세요 · 파일 이름 순서대로 놓여요 · <span class="count" id="rmCount">0</span>장</span>
        </label>
        <div class="rmthumbs" id="rmThumbs"></div>
        <div class="row"><button class="btn primary" id="rmBtn" disabled>글자 읽어서 다시 만들기</button><button class="btn" id="rmClear">비우기</button></div>
        <div class="progress hidden" id="rmProg"><i></i></div>
        <div class="status" id="rmStatus"></div>
      </div>
      <div class="col">
        <p class="hint">이렇게 바뀌어요</p>
        <ul class="hint" style="margin:0;padding-left:18px;line-height:1.7">
          <li>글자는 한 글자도 바꾸지 않고 옮겨요. 폭 때문에 생긴 줄바꿈만 이어 붙여요.</li>
          <li>장 번호, Mentis 로고, 글자 위치·크기·색은 규격대로 새로 넣어요.</li>
          <li>사진은 비워 둬요. 아래 3단계에서 장마다 사진을 넣거나 끌어다 놓으세요.</li>
          <li>다 되면 3단계 아래 'ZIP으로 받기'로 받아 업로드 툴에 그대로 넣으면 돼요.</li>
        </ul>
        <p class="hint">읽은 글자가 틀렸으면 3단계에서 장을 눌러 바로 고칠 수 있어요.</p>
      </div>
    </div>
  </section>

  <!-- STAGE 1 -->
  <section class="stage" aria-labelledby="h1s" hidden>''')
s = rep(s, '<div class="stage-head"><div class="stage-num">2</div><div><h2 id="h2l">사진 라이브러리</h2>',
        '<div class="stage-head"><div class="stage-num">2</div><div><h2 id="h2l">사진 라이브러리</h2>')
s = rep(s, '<div class="stage-num">3</div><div><h2 id="h2s">새 피드 만들기</h2><p>내용을 글로만 적으면 분석한 스타일로 슬라이드와 캡션을 써요. 만든 뒤 장마다 세밀하게 고치고 사진을 넣을 수 있어요.</p>',
        '<div class="stage-num">3</div><div><h2 id="h2s">다듬고 사진 넣기</h2><p>다시 만든 카드가 여기 열려요. 장을 골라 사진을 넣고, 글자가 틀렸으면 고친 뒤 받으세요.</p>')

# 3단계의 '글로 새 피드 쓰기' 칸은 숨긴다 (번역·보관함·내보내기는 그대로)
s = rep(s, '<label class="lbl" for="gTopic">주제</label>', '<label class="lbl" for="gTopic">주제 (받는 파일 이름)</label>')
s = rep(s, '<div class="field"><label class="lbl" for="gBody">', '<div class="field rm-hide"><label class="lbl" for="gBody">')
s = rep(s, '<div class="field"><label class="lbl" for="gCount">', '<div class="field rm-hide"><label class="lbl" for="gCount">')
s = rep(s, '<label class="row" style="font-size:13px;gap:6px"><input type="checkbox" id="gThink"', '<label class="row rm-hide" style="font-size:13px;gap:6px"><input type="checkbox" id="gThink"')
s = rep(s, '<label class="row" style="font-size:13px;gap:6px"><input type="checkbox" id="gAutoPhoto"', '<label class="row rm-hide" style="font-size:13px;gap:6px"><input type="checkbox" id="gAutoPhoto"')
s = rep(s, '<button class="btn primary" id="genBtn">피드 만들기</button>', '<button class="btn primary rm-hide" id="genBtn">피드 만들기</button>')
s = rep(s, '<p class="hint">내용에 없는 숫자는 지어내지 않도록 했어요.', '<p class="hint rm-hide">내용에 없는 숫자는 지어내지 않도록 했어요.')
s = rep(s, '<div class="lbl">기존 표지 불러오기</div>', '<div class="lbl rm-hide">기존 표지 불러오기</div>')
s = s.replace('</style>', '''.rm-hide,.sub:has(#impCover){display:none!important}
.rmthumbs{display:grid;grid-template-columns:repeat(auto-fill,minmax(64px,1fr));gap:6px}
.rmthumbs figure{margin:0;position:relative;aspect-ratio:4/5;overflow:hidden;border-radius:3px;background:#000}
.rmthumbs img{width:100%;height:100%;object-fit:cover;display:block}
.rmthumbs figcaption{position:absolute;left:3px;top:3px;font-size:10px;font-weight:700;background:rgba(0,0,0,.65);color:#fff;padding:1px 4px;border-radius:2px}
</style>''', 1)

JS = r'''
/* ---------- remake: read finished cards back into editable slides ---------- */
let rmFiles = [];
function rmRender(){
  $("rmCount").textContent = rmFiles.length;
  const box = $("rmThumbs"); box.innerHTML = "";
  rmFiles.forEach((f,i)=>{ const fg = document.createElement("figure"); const im = document.createElement("img"); im.src = f.url; im.alt = `${i+1}번 카드`; const c = document.createElement("figcaption"); c.textContent = i ? String(i+1) : "표지"; fg.append(im,c); box.appendChild(fg); });
  $("rmBtn").disabled = !rmFiles.length || !sample || !imgLimits;
  if (rmFiles.length && (!sample || !imgLimits)) setStatus($("rmStatus"),"글자 읽기는 claude.ai에서 이 페이지를 열었을 때 쓸 수 있어요.","err");
}
function rmAdd(list){
  const fs = [...list].filter(f=>f.type.startsWith("image/")).sort(natural);
  if (!fs.length) return;
  rmFiles.forEach(f=>URL.revokeObjectURL(f.url));
  rmFiles = fs.slice(0,20).map(f=>({file:f, name:f.name, url:URL.createObjectURL(f)}));
  if (fs.length > 20) setStatus($("rmStatus"),"20장까지만 넣었어요.","err"); else setStatus($("rmStatus"),"");
  rmRender();
}
$("rmInput").onchange = e=>{ rmAdd(e.target.files); e.target.value = ""; };
dropTarget($("rmDrop"), ()=>{});
$("rmDrop").addEventListener("drop", e=>{ const fs = e.dataTransfer?.files; if (fs?.length){ e.preventDefault(); e.stopPropagation(); rmAdd(fs); } }, true);
$("rmClear").onclick = ()=>{ rmFiles.forEach(f=>URL.revokeObjectURL(f.url)); rmFiles = []; setStatus($("rmStatus"),""); rmRender(); };
const RM_PROMPT = (n, start)=>`첨부한 이미지 ${n}장은 한 한국어 인스타그램 카드뉴스 게시물의 ${start+1}번째부터 ${start+n}번째 장이다(순서대로). 사진 위에 얹힌 글자를 읽어서, 같은 글을 새 카드 틀에 그대로 다시 넣으려 한다.
장마다 아래를 정리하라.
- type: 게시물의 첫 장이고 큰 제목만 있으면 "cover", 그 밖에는 "body".
- title: 그 장에서 가장 큰 제목 글자. 한 글자도 바꾸지 않는다(띄어쓰기·영어·문장부호 그대로). 제목이 여러 줄이면 줄바꿈 위치를 \\n 으로 살린다. 제목 안에 다른 색으로 강조된 낱말이 있으면 그 부분만 **로 감싼다.
- body: 제목 아래의 작은 글자 전부. 한 글자도 바꾸지 않는다. 글자 폭이 모자라서 생긴 줄바꿈(단어나 문장 중간에서 끊긴 것)은 이어 붙이고, 일부러 줄을 바꾼 곳은 \\n, 빈 줄은 \\n\\n 으로 둔다. "•", "-", "·" 같은 글머리표로 시작하는 줄은 "- "로 시작하게 바꾸고, 그 항목의 두 번째 줄(들여쓴 설명 줄)은 글머리표 없이 바로 다음 줄에 둔다. 글머리표 항목 사이에 빈 줄이 있어도 항목끼리는 \\n 한 번으로 붙인다.
- 장 번호(1, 2, 3 같은 큰 숫자), 'Mentis' 같은 로고, 사진 속 상품 라벨·간판 글자, 화면 캡처의 아이콘 글자는 넣지 않는다.
- 읽기 어려운 글자가 있으면 가장 그럴듯하게 읽고 그 장의 unsure 에 true.
JSON 하나만 답하라: {"cards":[{"type":"cover","title":"","body":"","unsure":false}]} (cards 는 정확히 ${n}개, 장 순서대로)`;
$("rmBtn").onclick = async ()=>{
  if (!rmFiles.length || !sample || !imgLimits) return;
  const st = $("rmStatus"), prog = $("rmProg"), btn = $("rmBtn");
  btn.disabled = true; prog.classList.remove("hidden"); prog.firstElementChild.style.width = "0%";
  const per = Math.max(1, Math.min(imgLimits.maxCount||5, 6));
  const out = [];
  try {
    for (let i = 0; i < rmFiles.length; i += per){
      const chunk = rmFiles.slice(i, i+per);
      setStatus(st, `글자 읽는 중… ${i+1}~${i+chunk.length} / ${rmFiles.length}장`, "", true);
      const blobs = await Promise.all(chunk.map(f=>toBlob(f.file, 1350, 0.9)));
      const r = await sample.json(RM_PROMPT(chunk.length, i), {images: blobs});
      const cards = Array.isArray(r?.cards) ? r.cards : [];
      chunk.forEach((f,k)=>{ const c = cards[k] || {}; out.push({type: (i+k===0 && c.type!=="body") || c.type==="cover" ? "cover" : "body", title: String(c.title||"").trim(), body: String(c.body||"").trim(), unsure: !!c.unsure}); });
      prog.firstElementChild.style.width = Math.round(100*out.length/rmFiles.length)+"%";
    }
    if (!out.some(c=>c.title || c.body)) throw {code:"invalid_json"};
    if (!deck.isExample) await saveFeed(false);
    clearTimeout(feedSaveTimer); hist = []; fut = []; updUndo();
    const slides = out.map((c,k)=>({id:uid(), type: k===0 ? "cover" : (c.type==="cover" ? "body" : c.type), kicker:"", title:c.title, body: k===0 ? "" : c.body, o:{}}));
    deck = {slides, tr:{}, caption:"", hashtags:[], issue: profile.cover.nextIssue};
    viewLang = "ko"; sel = 0;
    $("gTopic").value = (out[0].title||"").replace(/\*\*/g,"").replace(/\n/g," ").slice(0,40); $("gBody").value = "";
    await ensureFonts(); touchDeck(); renderDeck(); saveFeed(false);
    const unsure = out.map((c,k)=>c.unsure ? (k ? k+1 : "표지") : null).filter(Boolean);
    setStatus(st, `${slides.length}장 다시 만들었어요. 3단계에서 장마다 사진을 넣어 주세요.${unsure.length ? ` 글자를 확신하지 못한 장: ${unsure.join(", ")} — 한 번 확인해 주세요.` : ""}`, unsure.length ? "" : "ok");
    $("strip").scrollIntoView({block:"start", behavior:"smooth"});
  } catch(e){
    setStatus(st, e?.code==="cancelled" ? "" : (ERR[e?.code] || "글자를 읽지 못했어요. 다시 눌러 주세요."), "err");
  } finally { prog.classList.add("hidden"); btn.disabled = !rmFiles.length || !sample || !imgLimits; }
};
'''
s = rep(s, "/* ---------- export ---------- */", JS + "\n/* ---------- export ---------- */")
# 보이는 기능이 준비되면(샘플·이미지 한도 확인 뒤) 버튼 상태를 다시 계산
s = rep(s, "  if (sample){ try { const lim = await sample.limits(); imgLimits = lim?.images || null; } catch { imgLimits = null; } }",
        "  if (sample){ try { const lim = await sample.limits(); imgLimits = lim?.images || null; } catch { imgLimits = null; } }\n  rmRender();")

OUT.write_text(s, encoding="utf-8")
print(f"{OUT.name} 를 새로 만들었어요.")
