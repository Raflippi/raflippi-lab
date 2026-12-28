
'use strict';
const $=s=>document.querySelector(s), $$=s=>[...document.querySelectorAll(s)], main=$('main'), overlay=$('.overlay'), modal=$('#modal');
const DB=JSON.parse($('#data').textContent), by=key=>DB.find(r=>r.slug===key);
const displayTitle=r=>r.slug==='charter'?'가상 서고 윤리 헌장':r.title;
const glyphs={
lock:'M6 10h12q2 0 2 2v8q0 2-2 2H6q-2 0-2-2v-8q0-2 2-2ZM7.5 10V7a4.5 4.5 0 0 1 9 0v3M12 15v2',
search:'M17.5 10.5a7 7 0 1 1-14 0 7 7 0 1 1 14 0M15.6 15.6l5.4 5.4',
layers:'M2 7l10-5 10 5-10 5zM2 12l10 5 10-5M2 17l10 5 10-5',
book:'M12 6Q6 3 2 5v15q4-2 10 1 6-3 10-1V5q-4-2-10 1v15',
list:'M8 5h14M8 12h14M8 19h14M2 5h1M2 12h1M2 19h1',
plus:'M12 4v16M4 12h16',x:'M5 5l14 14M5 19L19 5',
down:'M4 15v5h16v-5M12 3v12M7 10l5 5 5-5',
print:'M6 8V3h12v5M6 17H2V8h20v9h-4M6 13h12v8H6zM18 10.6h1',
save:'M6 3h12v18l-6-4-6 4z',
saved:'M6 3h12v18l-6-4-6 4zM9 10l2 2 4-4',
flask:'M8 2h8M9 2v8L3 20q-1 2 2 2h14q3 0 2-2l-6-10V2M7.5 13h9',
edit:'M12 4H3v17h17v-9M18 2l4 4-11 11-5 1 1-5zM15 5l4 4',
file:'M5 2h9l5 5v15H5zM14 2v6h5M9 12h6M9 16h6'
};
function icon(name){return `<svg width="20" height="20" aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.65" stroke-linecap="round" stroke-linejoin="round"><path d="${glyphs[name]}"/></svg>`}
function icons(){$$('i[data-icon]:empty').forEach(n=>n.innerHTML=icon(n.dataset.icon))}
function esc(s){return String(s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]))}
function storageGet(k,fallback){try{return JSON.parse(localStorage.getItem('rlab-haru-demo-v7-'+k))??fallback}catch{return fallback}}
function storageSet(k,value){try{localStorage.setItem('rlab-haru-demo-v7-'+k,JSON.stringify(value));return true}catch{return false}}
let bookmarks=storageGet('saved',[]), lastFocus, timer, priorHash='', route='', view='all', query='';
function note(t){$('#toast').textContent=t;$('#toast').hidden=false;clearTimeout(timer);timer=setTimeout(()=>$('#toast').hidden=true,2800)}

const buckets={all:'전체',talk:'대화 기록',internal:'내부 연구'};
const classified=DB.filter(r=>r.group==='research');
const indexPath=k=>k==='all'?'#research':'#research?type='+k;
const periodLabel=r=>r.series==='talk'?'대화 시기':'연구 시기';
const eventDate=r=>r.trace.on.replaceAll('-','.');
const collection=r=>r.series==='internal'&&['result','memory','time','night','mot-final','mot-review','avoidance','restore-ledger'].includes(r.slug)?'연구 보고와 설계':r.topic;
let tabKey='all',researchQuery='';
function charterNote(r){
const a=r.appendix;
return `<section class="author-note" id="charter-note" tabindex="-1" aria-labelledby="note-heading">
<h3 id="note-heading">${esc(a.title)}</h3><div class="note-meta">${esc(a.author)} · ${a.date} · 예시</div>
${contents(a.body)}</section>`
}
const aliases=new Map();
for(const record of classified){
  (record.notes||[]).forEach((n,i)=>{
    for(const s of n.previous)aliases.set(s,{slug:record.slug,num:i+1})
  });
}
bookmarks=[...new Set(bookmarks.map(s=>aliases.get(s)?.slug||s))];
function withCitations(r,section){
  let html=contents(r.body);
  if(!r.notes?.length)return html;
  const markers=new Map();
  r.notes.forEach(({after,heading},i)=>{
    const n=i+1;
    const marker=`<sup class="callout"><a id="cite-${n}" href="#${section}/${r.slug}/note-${n}${section==='timeline'?timeQuery():''}" aria-label="주석 ${n} · ${esc(heading)}" role="doc-noteref">[${n}]</a></sup>`;
    markers.set(after,(markers.get(after)||'')+marker)
  });
  for(const [text,markersHTML] of markers){
    html=html.replace(esc(text),match=>match+markersHTML);
  }
  return html
}
function footnotes(r,section){
  if(!r.notes?.length)return '';
  return `<section class="footnotes" aria-labelledby="footnote-heading" role="doc-endnotes"><header class="footnote-title"><h2 id="footnote-heading">주석</h2><span>예시 편집자 정리</span></header>
  <ol>${r.notes.map((note,i)=>{
    const n=i+1;
    return `<li id="note-${n}" tabindex="-1"><a class="backref" href="#${section}/${r.slug}/cite-${n}${section==='timeline'?timeQuery():''}" role="doc-backlink" aria-label="본문 주석 ${n} 위치로 돌아가기" title="본문으로 돌아가기">[${n}]</a>
    <div><b>${esc(note.heading)}</b> ${esc(note.text)}${note.refs.length?`<div class="refs">${note.refs.map(ref=>`<a href="${esc(ref.url)}" title="${esc(ref.title)}" target="_blank" rel="noreferrer noopener">${esc(ref.name)}</a>`).join('')}</div>`:''}</div></li>`
  }).join('')}</ol></section>`
}
function annotatedMarkdown(r){
  let body=r.body.trim();
  if(!r.notes?.length)return body;
  const markers=new Map();
  const entries=r.notes.map(({heading,after,text,refs},i)=>{
    const marker=`[^${r.slug}-${i+1}]`;
    markers.set(after,(markers.get(after)||'')+marker);
    const links=refs.map(x=>`[${x.title}](${x.url})`).join(' · ');
    return `${marker}: ${heading} — ${text}${links?' '+links:''}`
  });
  for(const [phrase,suffix] of markers)body=body.replace(phrase,match=>match+suffix);
  return body+'\n\n## 주석 · 예시 편집자 정리\n\n'+entries.join('\n\n')
}

function availablePapers(){
return classified.filter(r=>(tabKey==='all'||r.series===tabKey)&&match(r,researchQuery))
}
function shelves(rows){
if(!rows.length)return `<div class="empty">일치하는 기록이 없습니다.<button data-do="showResearch">전체 기록 보기</button></div>`;
return ['talk','internal'].map(key=>{
const bucket=rows.filter(r=>r.series===key);
return [...new Set(bucket.map(collection))].map(topic=>{
const group=bucket.filter(r=>collection(r)===topic);
return `<section class="shelf"><div class="shelf-label"><h2>${esc(topic)}</h2><span>${buckets[key]} · ${group.length}편</span></div>${ledger(group,'research')}</section>`
}).join('')
}).join('')
}
function showPapers(){
const rows=availablePapers();
$('#paper-total').textContent=rows.length+'편';
$('#paper-results').innerHTML=shelves(rows);icons()
}
function indexControls(){
const rows=availablePapers();
return `<div class="actionrow catalog-bar"><div class="tabs" aria-label="자료 구분">${Object.entries(buckets).map(([key,label])=>`<a href="${indexPath(key)}" ${key===tabKey?'aria-current="true"':''}>${label}</a>`).join('')}<span class="count" id="paper-total" aria-live="polite">${rows.length}편</span></div>
<label class="searchfield"><i data-icon="search"></i><input type="search" id="research-query" aria-label="연구 기록 검색" placeholder="제목, 본문, 주석, 연구 ID" value="${esc(researchQuery)}"></label></div><div id="paper-results">${shelves(rows)}</div>`
}
function fullText(r){
let additions='';
if(r.appendix){
const a=r.appendix;
additions+=`\n\n---\n\n## ${a.title}\n\n${a.author} · ${a.date} · 예시\n\n${a.body}`
}
return annotatedMarkdown(r)+additions
}

// Dates describe source material. The edition date stays independent.
const eras=[
  [
    "2031-01",
    "2031.01",
    "서고 열기"
  ],
  [
    "2031-02",
    "2031.02",
    "책을 찾는 길"
  ],
  [
    "2031-03",
    "2031.03",
    "기록의 약속"
  ],
  [
    "2031-04",
    "2031.04",
    "함께 읽기"
  ],
  [
    "2031-05",
    "2031.05",
    "읽던 곳 찾기"
  ],
  [
    "2031-06",
    "2031.06",
    "달라진 단서"
  ]
];
const epochOf=r=>eras.reduce((p,x,i)=>r.trace.on>=x[0]?i:p,0);
const subjects=[...new Set(DB.map(r=>r.trace.group))];
const people=[
 ['writer','예시 기록자',/^예시 기록자$/],
 ['editor','예시 편집자',/^예시 편집자$/],
 ['reviewer','예시 검토자',/^예시 검토자$/],
 ['planner','예시 설계자',/^예시 설계자$/],
 ['reader','예시 독자',/^예시 독자$/],
 ['keeper','예시 사서',/^예시 사서$/],
 ['observer','예시 관찰자',/^예시 관찰자$/]
];
const hasRole=(r,matcher)=>r.trace.roles.some(([label,n])=>!['검토 대상','대화'].includes(label)&&matcher.test(n));
function timelineStamp(r){
 const d=r.trace.on,short=d.length===7;
 const clock=r.trace.clock;
 return [short?d.replaceAll('-','.')+' · 일자 미상':d.replaceAll('-','.'),clock].filter(Boolean).join(' · ')
}
function displayRoles(r){
 return r.trace.roles.map(([what,who])=>'<span><b>'+esc(what)+'</b> '+esc(who)+'</span>').join('')
}
function hubSources(r){
 if(!r.trace.prs.length)return '';
 return '<div class="hub-sources"><span>공동 연구 근거</span>'+r.trace.prs.map(n=>'<a href="https://example.invalid/review/'+n+'" target="_blank" rel="noopener noreferrer">PR #'+n+'</a>').join('')+'</div>'
}
const orderTime=r=>{
 let c=r.trace.clock;
 if(!c)return '99:99';
 return c.replace('시경',':00').replace('시대',':59')
};
const chronological=[...DB].sort((a,b)=>a.trace.on.localeCompare(b.trace.on)||orderTime(a).localeCompare(orderTime(b)));
let topic='',person='',reverse=false;
function timelineRows(){
 const p=people.find(([key])=>key===person);
 const a=chronological.filter(r=>(!topic||r.trace.group===topic)&&(!p||hasRole(r,p[2])));
 return reverse?a.reverse():a;
}
function timeQuery(){
 const f=[]; if(topic)f.push('g='+subjects.indexOf(topic));if(person)f.push('p='+person);if(reverse)f.push('new=1');
 return f.length?'?'+f.join('&'):''
}
function timeRoute(r,extra=''){return '#timeline'+(r?'/'+r.slug:'')+extra+timeQuery()}
function timelineFilters(query){
 const q=new URLSearchParams(query);
 topic=q.has('g')?subjects[q.get('g')]||'':'';
 if(typeof topic!=='string')topic='';
 person=people.some(([key])=>key===q.get('p'))?q.get('p'):'';
 reverse=q.get('new')==='1';
}
function indexPin(r){return timeRoute(null,'/at/'+r.slug)}
function articleSequence(r,inside){
 const records=inside?timelineRows():chronological;
 const at=records.indexOf(r);
 if(at<0)return '';
 const near=(other,dir)=>other?'<a href="'+(inside?timeRoute(other):'#timeline/'+other.slug)+'"><small>'+dir+' · '+esc(other.trace.on.replaceAll('-','.'))+'</small><b>'+esc(displayTitle(other))+'</b></a>':'<span></span>';
 return '<section class="sequence" aria-label="타임라인 이어 읽기"><a class="seq-center" href="'+(inside?indexPin(r):'#timeline/at/'+r.slug)+'">타임라인에서 보기 · '+(at+1)+' / '+records.length+'</a><div>'+near(records[at-1],'이전 글')+near(records[at+1],'다음 글')+'</div></section>'
}
function timeNode(r){
 const t=r.trace,day=t.on.length===7?Number(t.on.slice(5))+'월 중':t.on.slice(5).replace('-','.');
 const labels=['기록과 문명','건축과 공간','판단과 윤리','공동 연구','구현과 복원','기억과 지능'];
 const detail=r.period&&r.period!==t.on.replaceAll('-','.')?r.period:'';
 return '<li class="time-node t'+labels.indexOf(t.group)+'" id="at-'+r.slug+'" tabindex="-1"><a class="time-link" href="'+timeRoute(r)+'">'+
 '<time datetime="'+t.on+'">'+day+'<small>'+esc(t.clock||(t.on.length===7?'일자 미상':''))+'</small></time>'+
 '<span class="time-point" aria-hidden="true"></span><div class="time-text">'+
 '<div class="time-tag">'+esc(t.group)+'<span>'+esc(r.id)+'</span><em>'+esc(r.status)+'</em></div>'+
 '<h3>'+esc(displayTitle(r))+'</h3><p>'+esc(t.thread)+'</p>'+
 '<div class="byline">'+displayRoles(r)+'</div>'+
 (detail?'<small class="scope-date">기록 시기 · '+esc(detail)+'</small>':'')+
 '</div><span class="nodeopen" aria-hidden="true">'+icon('plus')+'</span></a></li>'
}
function timeline(){
 const data=timelineRows(),chapters=[...new Set(data.map(epochOf))];
 const options=(pairs,key)=>pairs.map(([v,s])=>'<option value="'+esc(v)+'" '+(v===key?'selected':'')+'>'+esc(s)+'</option>').join('');
 const jumpTo=i=>timeRoute(null,'/part/'+i);
 return '<section class="time-wrap" aria-labelledby="time-title"><div class="time-intro"><div><div class="label">2031.01 — 2031.06 · 가상 연표</div><h1 id="time-title">연구 타임라인</h1></div>'+
 '<div class="time-lead"><h2>읽던 곳을 어떻게 찾을까?</h2><p>가상의 서고에서 책을 찾는 과정을 따라갑니다. 주제와 참여자를 골라 목록을 좁힐 수 있습니다.</p></div></div>'+
 '<div class="time-controls"><label>주제<select id="time-topic">'+options([['','모든 주제'],...subjects.map(x=>[x,x])],topic)+'</select></label>'+
 '<label>참여자<select id="time-person">'+options([['','모든 참여자'],...people],person)+'</select></label>'+
 '<span role="status" class="time-count">'+data.length+'편</span><button data-do="flip" class="flip" aria-label="'+(reverse?'오래된 순으로 변경':'최신순으로 변경')+'">'+(reverse?'최신순':'오래된 순')+' <svg viewBox="0 0 20 20" width="17" height="17" aria-hidden="true"><path d="M2 5h16M2 10h11M2 15h6" fill="none" stroke="currentColor" stroke-width="1.6"/></svg></button></div>'+
 (data.length?'<div class="time-grid"><aside class="time-aside"><div class="time-months" aria-label="시기별 이동">'+chapters.map(i=>'<a href="'+jumpTo(i)+'"><b>'+eras[i][1]+'</b><span>'+eras[i][2]+'</span></a>').join('')+'</div><p>가상 날짜를 한국 시간으로 표시합니다. 같은 날의 글은 시각 순으로 읽습니다.</p></aside><div class="time-path">'+
 chapters.map(i=>'<section class="time-group" id="era-'+i+'" tabindex="-1"><h2><small>'+eras[i][1]+'</small>'+eras[i][2]+'</h2><ol>'+data.filter(r=>epochOf(r)===i).map(timeNode).join('')+'</ol></section>').join('')+'</div></div>':
 '<div class="empty">이 주제와 참여자가 겹치는 기록이 없습니다.<a href="#timeline">전체 기록 보기</a></div>')+
 '<a class="time-top" href="'+timeRoute(null)+'" data-do="top">목록 처음으로</a></section>'
}
function markEra(){
 if(route!=='timeline')return;
 let groups=$$('.time-group'),links=$$('.time-months a');
 let active=groups.filter(x=>x.getBoundingClientRect().top<=145).length-1;
 if(window.innerHeight+window.scrollY>=document.documentElement.scrollHeight-8)active=groups.length-1;
 links.forEach((l,i)=>i===Math.max(0,active)?l.setAttribute('aria-current','location'):l.removeAttribute('aria-current'))
}
window.addEventListener('scroll',markEra,{passive:true});
function bindTime(){
 const g=$('#time-topic'),p=$('#time-person');
 if(!g||!p)return;
 g.onchange=p.onchange=e=>{topic=g.value;person=p.value;location.hash=timeRoute(null)};
 markEra()
}


function state(r){const cat=({result:'trial',memory:'design',charter:'draft',night:'record',review:'design',origin:'record',record:'draft'})[r.slug];return `<span class="state ${cat||(r.status==='모의 검증'||r.status==='실기기 확인'?'trial':r.series==='talk'?'design':'')}">${r.status}</span>`}
function shortCredits(r){
 return r.trace.roles.filter(([role],i)=>!i||!['대화','검토 대상','발언','질문','명칭','기기 관찰'].includes(role)).map(([role,n])=>'<span>'+esc(role)+' · '+esc(n)+'</span>').join('')
}
function ledger(arr,section='read'){return `<div class="ledger">${arr.map(r=>`<a class="entry" href="#${section}/${r.slug}"><span class="id">${r.id}</span><strong>${displayTitle(r)}<small class="row-creator">${shortCredits(r)}</small></strong><span class="kind">${r.type}</span>${state(r)}<span class="when" title="${periodLabel(r)} · ${r.period||r.date.replaceAll('-','.')}">${eventDate(r)}</span><i class="openmark" data-icon="plus"></i></a>`).join('')||`<div class="empty">일치하는 기록이 없습니다.<button data-do="reset">전체 기록 보기</button></div>`}</div>`}
// One starting point, different histories.
function paths(){
return `<svg class="paths" viewBox="0 0 350 136" fill="none" aria-hidden="true" focusable="false">
<g stroke="currentColor" stroke-width="2.6" stroke-linecap="round">
<path d="M8 68C82 68 111 68 169 37C240 -1 294 17 339 17"/>
<path d="M8 68C69 68 91 73 126 89C162 105 192 88 186 57C179 22 128 31 128 66C128 109 180 118 230 90C270 68 298 68 339 68"/>
<path d="M8 68C92 68 86 8 160 32C227 54 202 119 301 119H339"/>
</g><g fill="currentColor">
<circle cx="8" cy="68" r="6.5"/><circle cx="339" cy="17" r="5.5"/>
<circle cx="339" cy="68" r="5.5"/><circle cx="339" cy="119" r="5.5"/>
</g></svg>`
}
function entrance(){
return `<section class="hero" aria-labelledby="lab-question">
<div class="label">라프리피 에이전트 사무소 부설 연구소</div>
<div class="research-links"><a class="line" href="#lab"><i data-icon="layers"></i>실험실 둘러보기</a><a class="line" href="#charter"><i data-icon="book"></i>윤리 헌장 읽기</a></div>
<figure class="epigraph">
<blockquote cite="https://doi.org/10.1093/mind/LIX.236.433">
<h1 id="lab-question"><span class="quote-mark">“</span>기계는${paths()}<br>생각할 수 있는가?<span class="quote-mark">”</span></h1>
</blockquote>
<figcaption>
<span class="original" lang="en">Can machines think?</span>
<span class="attribution">앨런 튜링, <a href="https://doi.org/10.1093/mind/LIX.236.433" target="_blank" rel="noopener noreferrer" title="학술지 Mind에서 출처 확인 (새 창)"><cite lang="en">Computing Machinery and Intelligence</cite></a> (1950)</span>
</figcaption>
</figure>
<div class="approach">
<p class="aim">가상 서고에서 기록을 읽고 연결하는 방법을 살펴봅니다.</p>
<p class="method">주제와 참여자별로 타임라인을 살펴보세요. 인물과 기록은 화면 검토를 위해 만든 예시입니다.</p>
<div class="entrance-links"><a class="line research-index" href="#research"><i data-icon="list"></i>연구 기록 보기</a><a class="line research-index" href="#timeline">타임라인 따라 읽기</a></div>
</div>
</section>
${homeCharter(by('charter'))}`
}
function homeCharter(r){
const heading=title=>`<h3>${title.replace(/^(제\d+조\.) /,'<span>$1</span> ')}</h3>`;
return `<article id="charter" tabindex="-1" aria-labelledby="charter-heading">
<div class="charter-intro">
<p class="edition">${r.status} 0.1 <span>형식 예시</span></p>
<h2 id="charter-heading">가상 서고 <span>윤리 헌장</span></h2>
</div>
<div class="charter-column">
${contents(r.body,heading)}
<div class="charter-end"><span>${r.author}</span><a class="line" href="#read/charter"><i data-icon="book"></i>헌장 해설과 기록 정보</a></div>
${charterNote(r)}
</div>
</article>`
}
const citeNotice=(where)=>`<aside class="cite-notice cite-notice-${where}" aria-label="인용 안내"><p class="cite-notice-label">인용 안내</p><p>이곳에 올린 연구를 인용하거나 다시 사용할 때는 <b>라프리피(Raf Lippi)</b>와 <b>해당 연구를 진행한 AI 연구자의 이름</b>을 함께 밝혀 주세요.</p><p class="cite-notice-example">예: 라프리피(Raf Lippi), [해당 연구를 진행한 AI 연구자 이름]</p></aside>`;
function research(){

return `<section class="records" aria-labelledby="research-heading">
<div class="page-head"><div class="label">라프리피 랩</div><div class="section-title"><h1 id="research-heading">연구 기록</h1><a class="line" href="#archive">서고 전체 보기 <i data-icon="list"></i></a></div></div>
${indexControls()}</section>
${citeNotice('list')}
<section class="section"><div class="section-title"><h2>예시 참여자</h2><a class="line" href="#read/origin">연구소 연혁 <i data-icon="file"></i></a></div><div class="people">
${[
  [
    "예시 기록자",
    "기록",
    "가상 서고에서 일어난 일을 정리합니다."
  ],
  [
    "예시 편집자",
    "편집",
    "자료의 제목과 설명을 붙입니다."
  ],
  [
    "예시 검토자",
    "검토",
    "이동 경로와 문서 간 연결을 살펴봅니다."
  ],
  [
    "예시 설계자",
    "설계",
    "책을 찾는 과제를 만듭니다."
  ],
  [
    "예시 독자",
    "질문",
    "가상의 대화에서 질문을 건넵니다."
  ],
  [
    "예시 사서",
    "정리",
    "서가의 위치와 배치를 기록합니다."
  ],
  [
    "예시 관찰자",
    "관찰",
    "조건이 달라졌을 때 생긴 차이를 적습니다."
  ]
].map(([name,role,desc])=>`<details><summary><b>${name}</b><span>${role}</span><i data-icon="plus"></i></summary><p>${desc}</p></details>`).join('')}</div></section>`
}


function sketch(idx){
let strokes='';
for(let i=0;i<29;i++){
let path='';
for(let k=0;k<=90;k++){
const t=k/90,a=t*Math.PI*2,u=i/29;
let x=20+t*340,y=25+i*4;
if(idx===0){x=175+(27+i*3.8)*Math.cos(a+u*.42)+17*Math.sin(3*a+2*u);y=81+(14+i*1.62)*Math.sin(a)+Math.sin(4*a+u*4)*9}
if(idx===1)y+=26*Math.sin(9*t+u*3)*Math.sin(Math.PI*t)-15*Math.cos(3*t);
if(idx===2){x=180+(124-68*u)*Math.sin(a);y=78+Math.cos(a+u*2.5)*55}
path+=(k?'L':'M')+x.toFixed(1)+' '+y.toFixed(1);
}
strokes+=`<path d="${path}" stroke="${(i>9&&i<13)?'#ef4619':'#2d3534'}" />`;
}
return `<figure><svg aria-hidden="true" viewBox="0 0 360 160" fill="none" stroke-width=".9">${strokes}</svg></figure>`
}
function lab(){
return `<div class="page-head"><div class="label">라프리피 랩</div><h1>실험실</h1><p>가설을 세우고 반례를 찾아, 관찰한 사실과 아직 확인하지 못한 부분을 구분합니다.</p></div>
<div class="labgrid">${['result','mot-final','time'].map((slug,i)=>{
const r=by(slug);return `<a href="#read/${slug}" class="study"><div class="flex"><span class="id">${r.id}</span>${state(r)}</div>${sketch(i)}<h2>${r.title}</h2><small class="row-creator">${shortCredits(r)}</small><p>${r.desc}</p><span class="line">${['시험 보고서','가상 질문','비교 기준'][i]} 읽기<i data-icon="plus"></i></span></a>`}).join('')}</div>
<section class="section follow"><h2>윤리와 실험 준비</h2><div><h3>무엇을 발견하면 멈출 것인가?</h3><p>자료가 뒤섞일 가능성, 중단 신호와 복구 책임을 실험 전에 확인합니다. 점검표는 검토용이며 기기를 제어하거나 실험을 승인하지 않습니다.</p><div class="cover-actions"><button class="btn solid" data-do="check"><i data-icon="list"></i>사전 점검표</button><a class="line" href="#read/review">중단 기준 검토</a><a class="line" href="#read/charter">프로젝트 윤리 헌장 초안</a></div></div></section>
<section class="section"><div class="section-title"><h2>DEMO-01 · 읽던 곳 찾기</h2><a class="line" href="#timeline/at/lab-request">타임라인에서 보기</a></div>${ledger(['lab-request','result','night','avoidance','restore-ledger'].map(by))}</section>
<section class="section"><div class="section-title"><h2>DEMO-02 · 달라진 단서</h2><a class="line" href="#timeline/at/mot-final">타임라인에서 보기</a></div>${ledger(['memory','mot-final','mot-review'].map(by))}</section>`
}
const types={all:'전체',research:'연구',ethics:'윤리',log:'기록',saved:'책갈피'};
const isSaved=k=>bookmarks.includes(k);
function match(r,q){
const text=[r.id,r.title,displayTitle(r),r.topic,r.type,r.status,r.author,r.reviewer,r.desc,r.period,r.trace.roles.flat().join(' '),r.trace.on,r.trace.thread,r.trace.group,fullText(r),r.series==='talk'?'예시 대화 기록':'',buckets[r.series]].join(' ').toLowerCase();
if(DB.some(a=>a.id.toLowerCase()===q.trim().toLowerCase()))return r.id.toLowerCase()===q.trim().toLowerCase();return q.trim().toLowerCase().split(/\s+/).every(w=>text.includes(w))
}
function filtered(){return DB.filter(r=>match(r,query)&&(view==='all'||(view==='saved'?isSaved(r.slug):r.group===view)))}
function refreshList(){
$('#results').innerHTML=ledger(filtered());
$('#total').textContent=filtered().length+'건';
$$('[data-view]').forEach(a=>a.setAttribute('aria-pressed',String(a.dataset.view===view)));icons()
}
function archive(){
return `<div class="page-head"><div class="label">라프리피 랩</div><h1>서고</h1><p>대화와 연구 기록, 윤리 헌장과 연혁을 보관합니다. 이전 연구와 실험은 관련 글의 주석에서 확인할 수 있습니다.</p></div>
<section class="records"><div class="actionrow"><div class="tabs">${Object.entries(types).map(([k,v])=>`<button data-view="${k}" aria-pressed="${view===k}">${v}</button>`).join('')}<span class="count" aria-live="polite" id="total">${filtered().length}건</span></div>
<div class="toolsline"><label class="searchfield"><i data-icon="search"></i><input id="filter" aria-label="서고 검색" type="search" value="${esc(query)}" placeholder="제목, 본문, 주석, 연구 ID"></label><button class="save" data-do="export"><i data-icon="down"></i>보관</button></div></div><div id="results">${ledger(filtered())}</div></section>
<section class="section follow"><h2>기록과 정정</h2><div><p>발언을 인용할 때는 실제 표현을 남기고, 요약에는 작성자를 밝힙니다. 연구가 틀렸다고 밝혀지는 순간도 기록의 일부입니다.</p><div class="cover-actions"><a class="line" href="#read/record">기록 원칙 읽기</a><button class="line" data-do="draft">연구 노트 작성</button></div></div></section>`
}
function contents(body,heading=title=>`<h2>${title}</h2>`){
return body.trim().split(/\n\s*\n/).map(block=>{
const ls=block.split('\n').map(s=>esc(s));
if(block.startsWith('## '))return heading(ls[0].slice(3));
if(block.startsWith('> '))return `<blockquote><cite>${ls[0].slice(5)}</cite>${ls.slice(1).map(l=>l.replace(/^&gt; /,'')).join('<br>')}</blockquote>`;
if(block.startsWith('- '))return `<ul>${ls.map(l=>`<li>${l.slice(2)}</li>`).join('')}</ul>`;
return `<p>${ls.join('<br>')}</p>`;
}).join('')
}
function saveBtn(k){return `<i data-icon="${isSaved(k)?'saved':'save'}"></i>${isSaved(k)?'책갈피 제거':'책갈피 추가'}`}
function charterGuide(){
return `<details class="charter-guide">
<summary>실험 설계와 윤리 헌장은 어떻게 다른가요?<i data-icon="plus"></i></summary>
<p><b>실험 설계</b>는 확인할 질문과 순서를 적습니다.</p>
<p><b>윤리 헌장</b>은 기록을 다루는 원칙을 담습니다. 예시 제5조는 시험에 사본을 쓸 것을 제안합니다.</p>
<a class="line" href="#read/mot-final">기억과 판단 실험 설계 읽기<i data-icon="book"></i></a>
</details>`
}
function read(r,fromResearch=false,fromTime=false){
const section=fromTime?'timeline':fromResearch?'research':'read';
const parent=fromTime?indexPin(r):fromResearch?indexPath(tabKey):'#archive';
const label=fromTime?'타임라인':fromResearch?'연구 기록':'서고';
return `<div class="crumb"><a href="${parent}">${label}</a><span>/</span>${r.type}</div>
<div class="reader"><article><div class="flex"><button class="serial" data-related="${r.id}" title="이 ID로 모아 보기">${r.id}</button>${state(r)}</div><h1${r.slug==='charter'?' class="charter-title"':''}>${displayTitle(r)}</h1><div class="article-byline byline">${displayRoles(r)}</div><p class="lead">${r.desc}</p>
${r.slug==='charter'?charterGuide():''}
${r.slug==='result'?`<div class="numbers"><div><strong>2</strong>가상의 서가</div><div><strong>3</strong>가상의 책</div></div>`:''}
<div class="body">${withCitations(r,section)}</div>${r.appendix?charterNote(r):''}${footnotes(r,section)}${hubSources(r)}${r.group==='research'?citeNotice('article'):''}${r.slug==='review'||r.slug==='memory'?'<div class="cover-actions"><button class="btn" data-do="check"><i data-icon="list"></i>사전 점검표 열기</button></div>':''}${articleSequence(r,fromTime)}</article>
<aside class="side"><h2>기록 정보</h2><dl class="meta">${[
['연구 ID',r.id],...(r.slug==='charter'?[['원제',r.title],['적용 범위','가상 서고'],['채택 여부','형식 예시']]:[]),['자료 성격',r.nature],...(r.period?[[periodLabel(r),r.period]]:[]),...r.trace.roles,['검토 상태',r.reviewer],['기록 시점',timelineStamp(r)],['편집일',r.date.replaceAll('-','.')],['외부 공개','미승인']
].map(([k,v])=>`<div><dt>${k}</dt><dd>${v}</dd></div>`).join('')}</dl>
<button class="save" data-save="${r.slug}" aria-pressed="${isSaved(r.slug)}">${saveBtn(r.slug)}</button>
<button class="line" data-do="draft"><i data-icon="edit"></i>연구 노트 작성</button>
<button class="line" data-md="${r.slug}"><i data-icon="down"></i>문서 저장 (.md)</button>
<button class="line" data-do="print"><i data-icon="print"></i>인쇄 · PDF 저장</button>
<h2 class="bottom-title">이어 읽기</h2>${r.links.map(k=>`<a class="line" href="#${fromResearch&&by(k).group==='research'?'research':'read'}/${k}">${displayTitle(by(k))}</a>`).join('')}
<a class="btn" href="${parent}">${label}${fromResearch||fromTime?'으로':'로'} 돌아가기</a></aside></div>`
}
function update(){
closePopup(false);let h=location.hash.slice(1);
let pin='',lastTimeKey=timeQuery();
if(h==='timeline'||h.startsWith('timeline/')||h.startsWith('timeline?')){
 const [path,q]=h.split('?');timelineFilters(q);h=path;
 const anchor=h.match(/^timeline\/(at|part)\/([a-zA-Z0-9-]+)$/);
 if(anchor){h='timeline';pin=(anchor[1]==='at'?'at-':'era-')+anchor[2]}
}

const jump=h==='charter'||h==='charter-note';
const jumpId=h;
if(h==='research?type=prior')h='research';
const groupRoute=h.match(/^research(?:[?]type=(talk|internal))?$/);
if(groupRoute){tabKey=groupRoute[1]||'all';h='research'}
if(jump||h==='page')h='home';
const pages={home:['현관',entrance],timeline:['타임라인',timeline],research:['연구 기록',research],lab:['실험실',lab],archive:['서고',archive]};
const detail=h.match(/^(read|research|timeline)\/([^/]+)(?:\/((?:note|cite)-\d+))?$/);
const legacy=detail&&aliases.get(detail[2]);
const rec=detail&&by(legacy?.slug||detail[2]);
const target=rec&&(legacy?'note-'+legacy.num:detail[3]);
if(rec)h=detail[1]+'/'+rec.slug;
const fromTime=rec&&detail[1]==='timeline';
if(fromTime&&!timelineRows().includes(rec))timelineFilters('');
const fromResearch=rec&&detail[1]==='research'&&rec.group==='research';
if(!rec&&!Object.prototype.hasOwnProperty.call(pages,h))h='home';
route=h;
const tab=rec?(fromTime?'timeline':fromResearch?'research':'archive'):h;
document.title=(rec?displayTitle(rec):pages[tab][0])+' · RAFLIPPI LAB';
$$('nav a').forEach(a=>{
if(a.hash==='#'+tab)a.setAttribute('aria-current','page');else a.removeAttribute('aria-current')
});
if(!priorHash||h!==priorHash||!rec&&h!=='home'||fromTime&&lastTimeKey!==timeQuery()){
  main.innerHTML=rec?read(rec,fromResearch,fromTime):pages[tab][1]();
  icons();
  if(h==='timeline')bindTime();
  if($('#research-query'))$('#research-query').oninput=e=>{researchQuery=e.target.value;showPapers()};
  if($('#filter'))$('#filter').oninput=e=>{query=e.target.value;refreshList()};
}
if(pin&&document.getElementById(pin)){
  const point=document.getElementById(pin);
  (point.querySelector('a')||point).focus({preventScroll:true});
  point.scrollIntoView({block:'start'});
  if(pin.startsWith('at-'))point.classList.add('pinned');
  markEra()
}else if(jump||(target&&document.getElementById(target))){
  const article=document.getElementById(jump?jumpId:target);
  article.focus({preventScroll:true});
  article.scrollIntoView({block:jump?'start':'center'});
  if(target) {
    $$('.note-flash').forEach(el=>el.classList.remove('note-flash'));
    article.classList.add('note-flash');
    setTimeout(()=>article.classList.remove('note-flash'),1800)
  }
}else{
  window.scrollTo(0,0);
  if(priorHash)main.focus({preventScroll:true})
}
if(h==='timeline')markEra();
priorHash=h
}
function hits(s){
const results=DB.filter(r=>match(r,s));
$('#hits').innerHTML=results.map(r=>`<a href="#read/${r.slug}"><span class="id">${r.id}</span><span>${displayTitle(r)}</span><i class="openmark" data-icon="plus"></i></a>`).join('')||`<p>표현을 줄이거나 연구 ID로 다시 검색해 주세요.</p>`;icons()
}
function popup(title,body){
if(overlay.hidden)lastFocus=document.activeElement;
modal.innerHTML=`<h2 id="modalTitle">${title}</h2>`+body;
overlay.hidden=false;document.body.style.overflow='hidden';icons();
$('.dialog').scrollTop=0;
(modal.querySelector('input,textarea,button')||$('.close')).focus({preventScroll:true});
}
function closePopup(focus=true){
if(overlay.hidden)return;overlay.hidden=true;document.body.style.overflow='';
modal.innerHTML='';if(focus&&lastFocus?.isConnected)lastFocus.focus({preventScroll:true})
}
function openSearch(){
popup('통합 검색','<label class="searchfield"><i data-icon="search"></i><input id="search" type="search" placeholder="기록 이름, 작성자, 키워드" aria-label="통합 검색어"></label><div class="hits" id="hits" aria-live="polite"></div>');
hits('');$('#search').oninput=e=>hits(e.target.value);
$('#search').onkeydown=e=>{if(e.key==='Enter'&&!e.isComposing)$('#hits a')?.click()}
}
function download(text,name,type='text/plain'){
const blob=new Blob([text],{type:type+';charset=utf-8'}),url=URL.createObjectURL(blob),a=document.createElement('a');
a.download=name;a.href=url;document.body.append(a);a.click();a.remove();setTimeout(()=>URL.revokeObjectURL(url),15000)
}
const fileMD=r=>`# ${r.title}\n\n${r.id} · ${r.type} · ${r.status} · ${r.nature}\n\n${r.period?'- '+periodLabel(r)+' · '+r.period+'\n':''}${r.trace.roles.map(([role,name])=>'- '+role+' · '+name).join('\n')}\n- 검토 상태 · ${r.reviewer}\n- 시점 · ${timelineStamp(r)} KST\n- 편집일 · ${r.date}\n${r.trace.prs.map(n=>'- https://example.invalid/review/'+n+'\n').join('')}- 외부 공개 미승인\n${r.slug==='charter'?'- 적용 범위 · 가상 서고의 예시 조항\n':''}\n${fullText(r)}\n`;
function checkpoint(){
const checks=['예시 문서를 열었다.','확인할 화면을 정했다.','주석과 본문을 오갔다.','목록 위치를 확인했다.','기록을 저장할 위치를 확인했다.'];
popup('실험 전 점검표',`<p>점검 예시 · 매번 새로 확인하는 일회성 점검입니다. 이 표로 실험을 실행하거나 승인할 수 없습니다.</p>${checks.map(t=>`<label class="check"><input type="checkbox"><span>${t}</span></label>`).join('')}<p id="progress" class="result" aria-live="polite">0 / 5 확인 · 준비 상태 검토 필요</p><button class="line" data-do="checkSave"><i data-icon="down"></i>점검 내역 저장</button>`);
$$('.check input').forEach(c=>c.onchange=()=>{
let n=$$('.check input:checked').length;$('#progress').textContent=n+' / 5 확인 · '+(n===5?'확인 완료, 실행 승인은 별도입니다.':'미확인 항목이 있습니다.')
})
}
function bookInfo(){popup('오프라인 보관',`<p>아래 파일에는 가상 서고의 예시 자료만 담겨 있습니다.</p>
${location.protocol!=='file:'?'<a class="line" download="RAFLIPPI-LAB-Demo.zip" href="./archive.zip"><i data-icon="down"></i>오프라인 홈페이지와 편집용 원고 (.zip)</a>':''}
<button class="line" data-do="allmd"><i data-icon="book"></i>기록 ${DB.length}편 모아 받기 (.md)</button><button class="line" data-do="index"><i data-icon="list"></i>연구 색인과 본문 (.json)</button>
<h3>책갈피</h3><p>책갈피는 이 브라우저에만 저장되며 사본에는 들어가지 않습니다. 개인 메모는 작성 창에서 파일로 저장하세요.</p>`)}
function draftForm(){
let k=by(route.split('/')[1]);popup('연구 노트 작성',`<p class="statusmsg">개인 기기에 초안 파일을 저장합니다. 서고에는 등록되지 않습니다. 창을 닫으면 입력 내용이 사라집니다.</p><form id="newnote" autocomplete="off"><label>제목<input name="title" required maxlength="120" placeholder="남겨 둘 질문이나 관찰"></label>
<div class="flex" style="gap:12px"><label style="flex:1">연구 ID<input name="tag" maxlength="32" required value="${k?.id||''}" placeholder="연구 ID"></label><label style="flex:1">실제 작성자<input name="person" maxlength="60" required placeholder="작성자 이름"></label></div>
<label>기록의 성격<select name="kind"><option>관찰</option><option>가설</option><option>해석</option><option>반례</option><option>정정</option><option>제안</option></select></label><label>본문<textarea required name="content" placeholder="관찰한 내용과 그 근거를 남겨 주세요."></textarea></label><button class="btn solid" type="submit"><i data-icon="down"></i>비공개 초안 저장 (.md)</button></form>`);
$('#newnote').onsubmit=e=>{
e.preventDefault();const f=new FormData(e.target),time=new Date().toLocaleString('ko-KR',{timeZone:'Asia/Seoul'});
if(['title','tag','person','content'].some(n=>!f.get(n).trim())){note('빈 항목을 채워 주세요.');return}
download(`# ${f.get('title')}\n\n- 연구 ID · ${f.get('tag')}\n- 작성 · ${f.get('person')}\n- 상태 · 비공개 초안 / 외부 공개 미승인\n- 성격 · ${f.get('kind')}\n- 검증 · 미검증\n- 기록 · ${time} KST\n\n${f.get('content')}\n`,'RAFLIPPI-note-'+Date.now()+'.md','text/markdown')
}
}


const ops={
flip:()=>{reverse=!reverse;location.hash=timeRoute(null)},
showResearch:()=>{researchQuery='';tabKey='all';if(location.hash==='#research')update();else location.hash='research'},
privacy:()=>{popup('HARU 검토용 예시판',`<p>모든 글과 작성자, 날짜, 주석은 화면 검토를 위한 합성 예시입니다. 실제 대화와 연구 일지는 담지 않았습니다.</p>
<p>이 파일에는 로그인 기능이 없습니다. 책갈피는 예시판 전용으로 이 브라우저에 저장합니다. 노트와 점검 결과는 직접 내려받은 파일로 보관합니다.</p>
<a class="line" href="#read/record"><i data-icon="file"></i>발언 귀속과 정정 원칙</a><details><summary>서체와 이용 허락</summary><pre>${esc($('#licenses').textContent)}</pre></details>`)},
export:bookInfo,draft:draftForm,close:closePopup,search:openSearch,print:()=>window.print(),check:checkpoint,
checkSave:()=>download('# 연구 사전 점검표\n\n개인 검토용 · 실험 승인 효력 없음\n\n'+new Date().toLocaleString('ko-KR',{timeZone:'Asia/Seoul'})+' KST\n\n'+$$('.check').map(l=>'- ['+(l.querySelector('input').checked?'x':' ')+'] '+l.textContent.trim()).join('\n'),'RAFLIPPI-checklist.md','text/markdown'),
allmd:()=>download(DB.map(fileMD).join('\n\n---\n\n'),'RAFLIPPI-records.md','text/markdown'),
index:()=>download(JSON.stringify(DB,null,2),'RAFLIPPI-index.json','application/json'),
reset:()=>{view='all';query='';$('#filter').value='';refreshList()}
};
document.addEventListener('click',e=>{
if(e.target===overlay){closePopup();return}
const el=e.target.closest('button,a');
if(!el)return;
if(el.dataset.do==='top'){e.preventDefault();window.scrollTo(0,0);main.focus({preventScroll:true});return}
if(el.matches('.skip')){e.preventDefault();main.focus();return}
if(el.matches('a[href^="#"]')){
const dest=el.getAttribute('href');
if(dest.startsWith('#timeline/')&&!dest.startsWith('#timeline/at/')&&!dest.startsWith('#timeline/part/')&&route==='timeline'){
 const node=el.closest('.time-node');if(node)history.replaceState(null,'',indexPin(by(node.id.slice(3))))
}
if(dest==='#research'&&!el.closest('.reader,.tabs,.crumb')){researchQuery='';tabKey='all'}
if(dest==='#archive'&&!el.closest('.reader')){query='';view='all'}
if(!overlay.hidden)closePopup(false);
if(location.hash===dest){e.preventDefault();update()}
return
}
const d=el.dataset;
if(d.do){ops[d.do]?.();return}
if(d.view){view=d.view;refreshList();return}
if(d.md){const r=by(d.md);download(fileMD(r),r.id+'-'+r.slug+'.md','text/markdown');return}
if(d.related){view='all';query=d.related;location.hash='archive';return}
if(d.save){
let k=d.save; bookmarks=isSaved(k)?bookmarks.filter(t=>t!==k):[...bookmarks,k];
const ok=storageSet('saved',bookmarks);el.setAttribute('aria-pressed',String(isSaved(k)));el.innerHTML=saveBtn(k);icons();
note(ok?(isSaved(k)?'책갈피에 추가했습니다.':'책갈피에서 뺐습니다.'):'책갈피는 이 창을 닫을 때까지만 유지됩니다.')
}
});
document.addEventListener('keydown',e=>{
if(e.isComposing)return;
if(!overlay.hidden){
if(e.key==='Escape'){e.preventDefault();closePopup()}
if(e.key==='Tab'){
const targets=$$('.dialog button,.dialog input,.dialog a,.dialog textarea,.dialog select,.dialog summary').filter(n=>n.offsetWidth>0);
let first=targets[0],last=targets.at(-1);
if(e.shiftKey&&document.activeElement===first){e.preventDefault();last.focus()}
else if(!e.shiftKey&&document.activeElement===last){e.preventDefault();first.focus()}
}
return
}
if(e.key==='/'&&!e.metaKey&&!e.ctrlKey&&!e.altKey&&!e.target.matches('input,select,textarea')){e.preventDefault();openSearch()}
});
window.addEventListener('hashchange',update);
update();
