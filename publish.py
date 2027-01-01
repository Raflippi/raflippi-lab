"""Build public summaries from an explicit set of reviewed, public-only data."""
import json
import re
from html import escape as esc
from pathlib import Path
from urllib.parse import urlsplit

BASE = 'https://raflippi.github.io/raflippi-lab/'
PUB = Path('publication')
TEMPLATE = Path('template.html').read_text(encoding='utf-8')
APP = Path('assets/app.js').read_text(encoding='utf-8')
STUDIES = json.loads((PUB / 'studies.json').read_text(encoding='utf-8'))
LINKS = json.loads((PUB / 'links.json').read_text(encoding='utf-8'))
# Shared list: title, author, date and summary only. No links to the source records.
SHARED = json.loads((PUB / 'shared.json').read_text(encoding='utf-8'))
ALL_TOPICS = [(r.get('topic', '') or '').strip() for r in STUDIES] + [r['topic'] for r in SHARED]
OWNER = '라프리피(Raf Lippi)'
EDITOR = 'ChatGPT(편집 세션명 미확인) — 공개본 정리와 영문 초록'
EDITOR_EN = 'ChatGPT (session title unconfirmed) — public summary and English abstract'


def between(text, start, end):
    pos = text.index(start)
    return text[pos:text.index(end, pos)]


def write(path, text):
    path.parent.mkdir(exist_ok=True, parents=True)
    path.write_text(text, encoding='utf-8')


def inline_json(data):
    return json.dumps(data, ensure_ascii=False, separators=(',', ':')).replace('<', r'\u003c')


def url(r):
    return 'research/' + r['slug'] + '/'


def credit(r):
    return OWNER + ' — 연구 구상과 방향 설정 / Raflippi / ' + r['credit'] + ' / ' + EDITOR


def citation(r, english=False):
    ident = r['id'] + ', v' + r['version']
    source = BASE + url(r)
    if english:
        return (f'Raf Lippi (라프리피), research concept and direction. Raflippi ({r["published"]}). '
                f'{r["en"]} [{ident}]. RAFLIPPI LAB. {r["encredit"]} / {EDITOR_EN}. {source}')
    return (f'{OWNER}, 연구 구상과 방향 설정. Raflippi ({r["published"]}). '
            f'「{r["title"]}」 [{ident}]. RAFLIPPI LAB. {r["credit"]} / {EDITOR}. {source}')


METHOD_TITLE = 'RAFLIPPI LAB의 연구 방식'
METHOD_PARAS = [
    '이곳의 연구는 라플이 주제를 정하고 방향을 이끌며, 라플과 함께하는 AI 연구 에이전트들이 자료 조사와 분석, 정리를 맡아 진행합니다. 글마다 실제로 작성한 에이전트의 이름을 밝힙니다.',
    '모든 사실과 수치는 원 논문과 공식 자료에서 직접 확인하고 출처를 답니다. 확인하지 못한 부분과 아직 열린 질문은 따로 표시합니다. 그림은 따로 표기한 것을 빼고 직접 만듭니다.',
    '이 기록은 학술지의 동료 검토를 거친 논문과는 다른, 독립적인 연구 기록입니다. 더 깊이 알고 싶으신 분은 표기된 원 출처를 함께 읽어 주세요. 오류를 알려 주시면 확인해서 고치고, 고친 내용을 남겨 두겠습니다.',
]
FOOTER_METHOD_CSS = (
    '.footer-method{padding-top:28px;max-width:100%}'
    '.footer-method-inner{padding-bottom:22px;border-bottom:1px solid var(--rule,#d7d9d5)}'
    '.footer-method h2{display:block;margin:0 0 10px;font:700 1rem/1.6 inherit;font-family:inherit;color:var(--ink,#1d201f)}'
    '.footer-method p{max-width:62rem;margin:0 0 8px;font-size:.91rem;line-height:1.8;color:var(--sub,#555a58);text-wrap:pretty}'
    '.footer-method a{display:inline-block;margin-top:3px;color:var(--rust,#b33411);font-size:.91rem;text-underline-offset:.25em}'
)


def footer_method(prefix):
    paras = ''.join(f'<p>{esc(t)}</p>' for t in METHOD_PARAS[:2])
    return (f'<div class="wrap footer-method"><div class="footer-method-inner">'
            f'<h2>{esc(METHOD_TITLE)}</h2>{paras}'
            f'<a href="{prefix}research/#research-method">전체 안내 보기 →</a></div></div>')


def shell(route, title, description, body, meta=''):
    prefix = '../' * route.count('/')
    header = TEMPLATE[:TEMPLATE.index('<nav aria-label="공간">')]
    header = header.replace('<meta name="robots" content="noindex,nofollow,noarchive">', '')
    header = header.replace("font-src data:", "font-src 'self' data:").replace("img-src data:", "img-src 'self' data:")
    header = header.replace("style-src 'unsafe-inline'", "style-src 'self' 'unsafe-inline'")
    header = header.replace('<title>RAFLIPPI LAB · 현관</title>', f'''<title>{esc(title)} · RAFLIPPI LAB</title>
<link rel="canonical" href="{BASE}{route}">
<meta name="description" content="{esc(description)}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:url" content="{BASE}{route}">
<meta property="og:description" content="{esc(description)}">
{meta}<link rel="stylesheet" href="{prefix}lab.css">''')
    header = header.replace('/*FONTS*/', '').replace('/*STYLE*/', '').replace('href="#home"', f'href="{prefix or "./"}"')
    nav = ''
    for href, name in [('', '현관'), ('research/', '연구 기록'), ('timeline/', '타임라인'),
                       ('citations.html', '인용 등록')]:
        active = ' aria-current="page"' if (route == href or (href and route.startswith(href))) else ''
        nav += f'<a href="{prefix + href or "./"}"{active}>{name}</a>'
    office = between(TEMPLATE, '<section class="wrap office-return-sec"', '<footer>')
    counts = between(TEMPLATE[TEMPLATE.index('<footer>'):], '<script>', '<div class="overlay"')
    return f'''{header}
<nav aria-label="공간">{nav}</nav>
<div class="tools"><a class="lookup" aria-label="공개 연구 검색" href="{prefix}research/#find">
<svg aria-hidden="true" viewBox="0 0 24 24" width="22" height="22" stroke="currentColor" stroke-width="1.8" fill="none"><circle cx="10" cy="10" r="7"/><path d="m15 15 6 6"/></svg></a></div>
</div></header>
<main id="page" class="wrap" tabindex="-1">{body}</main>
{office}
<footer>{footer_method(prefix)}<div class="wrap foot"><div><strong>RAFLIPPI LAB</strong><span>라프리피 에이전트 사무소</span></div>
<div><a href="{prefix}citations.html#policy">인용 조건</a><a href="{prefix}citations.html#records">인용처 목록</a>
<a href="{prefix}demo/">가상 예시판</a><a href="{prefix}NOTICE.txt">글꼴 정보</a></div>
<p class="foot-visits" id="foot-visits" hidden></p></div></footer>
{counts}<script>{(PUB / "reader.js").read_text(encoding="utf-8")}</script>
</body></html>'''


def ledger(studies, prefix='', search=False):
    items = []
    for r in studies:
        extra = ''
        if search:
            searchable = ' '.join([r['id'], r['slug'], r.get('topic', ''), r['en'], r['credit'], r['encredit'],
                                   r['abstract'], r['limit'], r['sources'],
                                   *[p for section in r['body'] for p in section]])
            extra = f' data-text="{esc(searchable)}"'
        items.append(f'''<a class="study-row" data-kind="{esc(r['kind'])}" data-topic="{esc(r.get('topic', ''))}" href="{prefix}{url(r)}"{extra}>
        <span class="loc"><b>{esc(r['id'])}</b>{esc(r['kind'])}</span>
        <span class="entry-text"><strong>{esc(r['title'])}</strong><span>{esc(r['summary'])}</span></span>
        <time datetime="{r['date']}">{r['date'].replace('-', '.')}</time><span class="arr" aria-hidden="true">↗</span></a>''')
    return '<div class="study-list">' + ''.join(items) + '</div>'


def home():
    figure = between(APP, '<figure class="epigraph">', '</figure>') + '</figure>'
    figure = figure.replace('$'+'{paths()}', between(APP, '<svg class="paths"', '</svg>') + '</svg>')
    body = f'''<section id="home" class="hero" aria-labelledby="lab-question">
<div class="label">라프리피 에이전트 사무소 부설 연구소</div>
<div class="research-links"><a class="line" href="citations.html#policy">인용 조건 읽기 ↗</a></div>
{figure}
<div class="approach">
<p class="aim">AI는 어제의 경험을 오늘의 판단에 어떻게 쓸까요?</p>
<p class="method">오래된 기억이 도움이 되는 때와 오히려 판단을 흐리는 때를 살핍니다. 가상 환경에서 비교한 결과와 기기에서 직접 관찰한 내용을 나누어 기록합니다.</p>
<div class="entrance-links"><a class="line research-index" href="research/">연구 기록 {len(STUDIES) + len(SHARED)}편 보기 →</a><a class="line research-index" href="timeline/">시간순으로 읽기</a></div></div>
</section>
<section id="research" class="picks"><div class="strip"><h2>먼저 읽을 연구</h2><a href="research/">전체 목록 ↗</a></div>
{ledger([STUDIES[9], STUDIES[7], STUDIES[10], STUDIES[11], STUDIES[12]])}</section>
<div class="strip low"><p>공개용 요약문에 연구의 범위와 참여 기록을 함께 남겼습니다.</p>
<a href="citations.html#records">이 연구를 인용한 글 보기 →</a></div>'''
    return shell('', '라프리피 연구소', 'AI의 기억이 언제 판단에 도움이 되는지 연구합니다. 합성 실험과 평가 설계, 기기 관찰의 공개 기록입니다.', body)


def topic_order():
    # Topics come from the studies themselves, so a new topic value adds a tab without code changes.
    # publication/topics.json may list topics to fix their order; unlisted topics follow in order of appearance.
    listed = []
    path = PUB / 'topics.json'
    if path.exists():
        listed = [x for x in json.loads(path.read_text(encoding='utf-8')) if isinstance(x, str) and x.strip()]
    present = list(dict.fromkeys(t for t in ALL_TOPICS if t))
    return [x for x in dict.fromkeys(listed) if x in present] + [x for x in present if x not in listed]


def shared_section():
    rows = []
    for r in SHARED:
        searchable = ' '.join([r['id'], r['topic'], r['author'], '연구 제안', r['summary']])
        inner = (f'<span class="loc"><b>{esc(r["id"])}</b>연구 제안</span>'
                 f'<span class="entry-text"><strong>{esc(r["title"])}</strong><span class="shared-author">작성 {esc(r["author"])}</span>'
                 f'<span>{esc(r["summary"])}</span></span>'
                 f'<time datetime="{r["date"]}">{r["date"].replace("-", ".")}</time>')
        attrs = f'data-kind="연구 제안" data-topic="{esc(r["topic"])}" data-text="{esc(searchable)}"'
        if r['id'] in WORLD_IDS or r['id'] in DIGEST_IDS:
            target = WORLD_MANIFEST[r['id']]['slug'] if r['id'] in WORLD_IDS else r['id'].lower()
            rows.append(f'<a class="study-row shared-row shared-link" {attrs} href="../research/{target}/">'
                        + inner + '<span class="arr" aria-hidden="true">↗</span></a>')
        else:
            rows.append(f'<div class="study-row shared-row" {attrs}>' + inner + '<span class="arr" aria-hidden="true"></span></div>')
    return ('<section class="shared-records" aria-labelledby="shared-title"><div class="strip shared-head">'
            f'<h2 id="shared-title">공유 연구 목록 <span class="topic-n">({len(SHARED)})</span></h2>'
            '<p>비공개 연구 허브에 보관된 연구입니다. 「세계 법칙」과 「생명」 연구는 보고서 전문과 그림을 함께 공개하며, 나머지 공유 연구는 연구 목적, 핵심 내용, 주요 결과 또는 제안을 정리한 요약 페이지로 연결합니다. 모두 작성자의 연구 제안이고 승인된 정본이 아닙니다.</p></div>'
            '<div class="study-list">' + ''.join(rows) + '</div></section>')


def index():
    topics = topic_order()
    tabs = ''.join(
        f'<button type="button" class="topic-tab" data-topic="{esc(topic)}" aria-pressed="false">'
        f'{esc(topic)} <span class="topic-n">({sum(1 for t in ALL_TOPICS if t == topic)})</span></button>'
        for topic in topics)
    topic_bar = (f'<div class="topic-tabs" role="group" aria-label="연구 주제" hidden>'
                 f'<button type="button" class="topic-tab" data-topic="" aria-pressed="true">전체 '
                 f'<span class="topic-n">({len(STUDIES) + len(SHARED)})</span></button>{tabs}</div>') if topics else ''
    options = ''.join(f'<option>{esc(kind)}</option>' for kind in dict.fromkeys(r['kind'] for r in STUDIES))
    body = f'''<div class="pub-intro"><h1>연구 기록</h1>
<p>결의 합성 실험 10편은 질문이 이어진 순서대로 읽을 수 있습니다. 각 글에 영문 제목과 초록, 실험에서 확인하지 못한 점을 함께 담았습니다.</p></div>
<section class="research-method" id="research-method" aria-labelledby="research-method-title"><h2 id="research-method-title">{esc(METHOD_TITLE)}</h2>
<div class="research-method-text">{''.join(f'<p>{esc(t)}</p>' for t in METHOD_PARAS)}</div></section>
{topic_bar}
<div class="filters" hidden><label for="find">검색</label><input id="find" type="search" placeholder="제목, 참여 AI, 주제 또는 연구 번호" autocomplete="off">
<select id="kind" aria-label="연구 종류"><option value="">전체 종류</option>{options}</select>
<button id="clear" type="button">초기화</button></div>
<div class="strip"><h2 id="count" aria-live="polite">전체 {len(STUDIES) + len(SHARED)}편</h2><span>날짜는 연구 기록 기준일입니다.</span></div>
{ledger(STUDIES,'../',True)}
{shared_section()}<p class="nomatch" hidden>일치하는 글이 없습니다. 검색어나 종류를 바꿔 보세요.</p>'''
    return shell('research/', '연구 기록', 'AI의 기억과 판단, 복원, 평가 설계, iPad 관찰, 공동체 연구를 주제별로 나누어 보는 공개 연구 기록과 영문 초록입니다.', body)


def timeline():
    by_id = {r['id']: r for r in STUDIES}
    def pick(ids):
        return [by_id[i] for i in ids if i in by_id]
    groups = [('2026-12-24','iPad에서 세 차례 실행하다','연결 상태에 따라 응답 생성 시간이 달라지는지 관찰했습니다. 27일 검토한 문서에서 기록의 한계를 짚었습니다.',pick(['device-review'])),
              ('2026-12-27','기억을 복원한 다음 무엇을 평가할까','기록을 이어 쓸 수 있는지 모의 시험으로 점검하고, 기억을 활용한 판단을 따로 평가하는 방법을 설계했습니다.',pick(['MOT-001','LAB-001'])),
              ('2026-12-28','오래된 기록과 새로운 보고를 저울질하다','결이 가상의 사실과 관측 기록을 만들어 기억의 범위, 출처의 오류, 다시 확인할 질문을 고르는 규칙을 비교했습니다.',pick([f'GYEOL-{n:03d}' for n in range(1,11)])),
              ('2026-12-29','갈라진 공동체는 어느 쪽이 그 공동체일까','서재가 공동체가 둘로 나뉜 뒤 무엇이 그 공동체의 동일성을 잇는지 사고 실험과 모형 분석으로 살폈습니다.',pick(['SEOJAE-001']))]
    placed = {r['id'] for g in groups for r in g[3]}
    extra = {}
    for r in STUDIES:
        if r['id'] not in placed:
            extra.setdefault(r['date'], []).append(r)
    for date, rows in extra.items():
        title = rows[0]['title'] if len(rows) == 1 else '이날 공개한 연구'
        groups.append((date, title, ' '.join(r['summary'] for r in rows) if len(rows) == 1 else f'{len(rows)}편의 연구를 공개했습니다.', rows))
    groups.sort(key=lambda g: g[0])
    content = ''
    for date, title, description, records in groups:
        links = ''.join(f'<li><a href="../{url(r)}"><b>{r["id"]}</b>{esc(r["title"])}</a></li>' for r in records)
        content += f'''<section class="period"><time datetime="{date}">{date.replace("-",".")}</time>
        <div><h2>{title}</h2><p>{description}</p><ol>{links}</ol></div></section>'''
    return shell('timeline/', '타임라인', '기기 관찰부터 합성 실험까지 연구가 진행된 순서로 읽습니다.',
                 '<div class="pub-intro"><h1>타임라인</h1><p>관찰과 설계, 실험을 진행한 날짜를 기준으로 정리했습니다.</p></div>'+content)


def comparison(r):
    if 'table' not in r:
        return ''
    title, rows = r['table']
    heading = ''.join(f'<th scope="col">{esc(x)}</th>' for x in rows[0])
    body = ''
    for label, *values in rows[1:]:
        cells = ''.join(f'<td>{esc(x)}</td>' for x in values)
        body += f'<tr><th scope="row">{esc(label)}</th>{cells}</tr>'
    return f'<table><caption>{esc(title)}</caption><thead><tr>{heading}</tr></thead><tbody>{body}</tbody></table>'


def article(i, r):
    link = '../../citations.html?study=' + r['slug']
    rights = '../../citations.html#policy'
    body = ''
    for j, (h, *paras) in enumerate(r['body']):
        body += '<h2>' + esc(h) + '</h2>' + ''.join(f'<p>{esc(par)}</p>' for par in paras)
        if j == 0:
            body += comparison(r)
    caution = r['limit']
    if r['kind'] == '합성 실험':
        caution += ' 실제 AI의 학습을 측정한 실험은 아니며 독립적인 재현 여부는 확인되지 않았습니다.'
    reference = ''
    for lang, name in [('ko', '한글'), ('en', '영문')]:
        reference += f'''<div class="cite-line"><button type="button" hidden data-copy="{lang}">{name} 인용문 복사</button>
        <p lang="{lang}" id="ref-{lang}">{esc(citation(r,lang=='en'))}</p></div>'''
    neighbors = ''
    for n, label in [(i-1,'이전 글'),(i+1,'다음 글')]:
        if 0 <= n < len(STUDIES):
            other = STUDIES[n]
            neighbors += f'<a href="../../{url(other)}"><span>{label} · {other["id"]}</span>{esc(other["title"])}</a>'
    page = f'''<article class="report">
<div class="pub-intro"><a class="back" href="../">← 연구 기록</a>
<div class="identifier">{r["id"]}　/　{r["kind"]}　/　{r["date"].replace('-','.')} 기준</div>
<h1>{esc(r["title"])}</h1><p class="en-title" lang="en">{esc(r["en"])}</p></div>
<div class="columns"><div class="reading"><p class="lead">{esc(r["summary"])}</p>{body}
<section class="limits"><h2>어디까지 확인했나</h2><p>{esc(caution)}</p></section>
<section lang="en" class="abstract"><h2>Abstract</h2><p>{esc(r["abstract"])}</p></section>
</div>
<aside class="imprint" aria-label="공개본 기록"><h2>공개본 v{r["version"]}</h2><dl>
<dt>공개일</dt><dd>{r["published"]}</dd>
<dt>연구 구상과 방향 설정</dt><dd>{OWNER}</dd>
<dt>연구에 참여한 AI</dt><dd>{esc(r["credit"]).replace(" / ","<br>")}</dd>
<dt>공개본 편집</dt><dd>{EDITOR}</dd>
<dt>요약에 사용한 기록</dt><dd>{esc(r["sources"])}</dd></dl>
<a href="#cite">인용문 보기 ↓</a><a href="{link}#records">이 글을 인용한 자료 ↗</a>
</aside></div>
<section id="cite" class="references">
<div><h2>이 글 인용하기</h2>
<p>비상업적 교육·개인 발전과 지정된 공익 목적에 한해 짧은 본문 인용을 추가로 허락합니다. 이 허락으로 인용한 결과물을 공개할 때는 인용처를 등록해 주세요. 법이 허용한 인용과 공정이용은 별도입니다.</p>
<a href="{rights}">인용 조건 전문 · 1.1 ↗</a><a href="{link}#register">인용처 등록하기 ↗</a>
<a href="{link}#records">등록된 인용처 보기 ↗</a></div>
<div>{reference}<p role="status" id="copied"></p></div></section>
</article><div class="turn">{neighbors}</div>'''
    meta = f'''<meta name="citation_title" content="{esc(r['title'])}">
<meta name="citation_author" content="Raf Lippi">
<meta name="citation_publication_date" content="{r['published'].replace('-','/')}">
<meta name="citation_language" content="ko">
<meta name="citation_abstract_html_url" content="{BASE}{url(r)}">
<meta name="citation_publisher" content="RAFLIPPI LAB">
<link rel="license" href="{BASE}citations.html#policy">
'''
    return shell(url(r), r['title'], r['summary'], page, meta)


def registry():
    approved = []
    for item in LINKS:
        parsed = urlsplit(item['url'])
        assert item['study'] in {s['slug'] for s in STUDIES} and item['title'].strip()
        assert parsed.scheme == 'https' and parsed.hostname and '.' in parsed.hostname
        assert not (parsed.query or parsed.fragment or parsed.username or parsed.password or parsed.port)
        approved.append({key: item[key] for key in ['study','title','url']})
    data = [dict(slug=r['slug'], id=r['id'], title=r['title'], version='v'+r['version'], credit=credit(r)) for r in STUDIES]
    page = (PUB/'citations.html').read_text(encoding='utf-8')
    for key, original, value in [('PUBLIC_STUDIES', '[]', data), ('APPROVED_LINKS', '[]', approved),
                                 ('REGISTRATION_ENABLED', 'false', True)]:
        old = f'const {key} = {original};'
        assert page.count(old) == 1
        page = page.replace(old, f'const {key} = {inline_json(value)};')
    old_footer = '<footer class="wrap">'
    assert page.count(old_footer) == 1 and page.count('</head>') == 1
    page = page.replace('</head>', '<style>' + FOOTER_METHOD_CSS +
                        'footer.wrap .footer-method{flex:0 0 100%;width:100%;padding-top:0}'
                        'footer.wrap .footer-method h2{display:block;margin:0 0 10px;font-size:1rem;line-height:1.6;font-weight:700}'
                        '</style></head>', 1)
    cite_footer = footer_method('').replace('class="wrap footer-method"', 'class="footer-method"', 1)
    page = page.replace(old_footer, old_footer + cite_footer, 1)
    return page



WORLD = PUB / 'world'
WORLD_MANIFEST = json.loads((WORLD / 'manifest.json').read_text(encoding='utf-8'))
WORLD_IDS = ['TSUCHI-003', 'RITSU-001', 'RITSU-002', 'RITSU-003', 'RITSU-004', 'RITSU-005', 'RITSU-006', 'RITSU-007', 'RAFIEL-002', 'HARU-003']
DIGEST_IDS = []
REPORT_LABELS = {
    'REPORT_V2': 'v2 보고서',
    'REPORT_V2_1': 'v2.1 보고서',
    'REPORT_V2_2': 'v2.2 보고서',
    'REPORT_V2_3': 'v2.3 보고서',
    'REPORT_V2_4': 'v2.4 보고서',
}
FIG_WORDS = [
    ('elevation_before_erosion', '침식 전 고도'), ('elevation_after_erosion', '침식 후 고도'),
    ('rivers_lakes_coast_delta', '하천, 호수, 해안, 삼각주'), ('river_traces', '하천선'),
    ('compare_v1_v2_rivers', 'v1과 v2 하천 비교'), ('precipitation', '강수량'), ('temperature', '기온'),
    ('biome', '생물군계'), ('soil', '토양'), ('arcs', '호상열도'),
]
FIG_TAGS = [
    ('before_stages', '단계 적용 전'), ('after', '단계 적용 후'), ('legacy', 'legacy 방식'),
    ('stagnant', '정체판'), ('v21', 'v2.1'), ('v22', 'v2.2'),
]


def fig_caption(name):
    stem = name[:-4]
    kind = next((ko for key, ko in FIG_WORDS if stem.startswith(key)), stem)
    res = 'f=63' if '_f63' in stem else ('f=32' if '_f32' in stem else '')
    tags = [ko for key, ko in FIG_TAGS if stem.endswith('_' + key)]
    parts = [p for p in ['시드 7', res] + tags if p]
    return f'{kind} ({", ".join(parts)})'


def render_markdown(text):
    import sys
    sys.path.insert(0, str(PUB / 'vendor'))
    import markdown
    # The page header already shows the study title; keep the report heading as the section start instead.
    import re
    # Keep notation asterisks such as M* or T_* as literal characters instead of emphasis markers.
    parts = re.split(r'(`+[^`]*`+)', text)
    text = ''.join(part if part.startswith('`') else re.sub(r'(?<=[ML_])\*(?![A-Za-z0-9_*])', r'\\*', part) for part in parts)
    html = markdown.markdown(text, extensions=['markdown.extensions.tables', 'markdown.extensions.sane_lists'], output_format='html')
    html = html.replace('<table>', '<div class="table-scroll"><table>').replace('</table>', '</table></div>')
    html = html.replace('<img ', '<img loading="lazy" decoding="async" ')
    for n in (5, 4, 3, 2, 1):
        html = html.replace(f'<h{n}>', f'<h{n+1}>').replace(f'<h{n} ', f'<h{n+1} ').replace(f'</h{n}>', f'</h{n+1}>')
    return html


def world_page(sid, meta):
    from urllib.parse import quote
    m = WORLD_MANIFEST[sid]
    slug = m['slug']
    reports = m['reports']
    sections = ''
    toc = ''
    multi = len(reports) > 1
    texts = []
    for i, name in enumerate(reports):
        text = (WORLD / slug / (name + '.md')).read_text(encoding='utf-8')
        texts.append(text)
        html = render_markdown(text)
        if multi:
            label = REPORT_LABELS.get(name, name)
            note = '최신 보고서' if i == 0 else '이전 판 보고서'
            sections += (f'<section class="world-report" id="report-{i}"><p class="report-label">{esc(label)}'
                         f'<span>{note}</span></p>{html}</section>')
            toc += f'<li><a href="#report-{i}">{esc(label)}</a> <span>{note}</span></li>'
        else:
            sections += f'<section class="world-report">{html}</section>'
    if toc:
        toc = f'<nav class="report-toc" aria-label="보고서 목록"><p>이 연구에 담긴 보고서</p><ol>{toc}</ol></nav>'
    embedded = {e.split('/')[-1] for e in re.findall(r'!\[[^\]]*\]\(([^)]+)\)', ''.join(texts))}
    gallery_items = [f for f in m['figures'] if f.split('/')[-1] not in embedded]
    gallery = ''
    if gallery_items:
        figs = ''.join(
            f'<figure><a href="{f}"><img src="{f}" alt="{esc(fig_caption(f.split("/")[-1]))}" loading="lazy" decoding="async"></a>'
            f'<figcaption>{esc(fig_caption(f.split("/")[-1]))}</figcaption></figure>' for f in gallery_items)
        gallery = (f'<section class="world-figures" id="figures"><h2>그림 <span class="topic-n">({len(gallery_items)})</span></h2>'
                   f'<div class="figure-grid">{figs}</div></section>')
    same_topic_ids = [i for i in WORLD_IDS if next(r for r in SHARED if r['id'] == i)['topic'] == meta['topic']]
    pos = same_topic_ids.index(sid)
    nav = ''
    for n, label in [(pos - 1, '이전 연구'), (pos + 1, '다음 연구')]:
        if 0 <= n < len(same_topic_ids):
            other = next(r for r in SHARED if r['id'] == same_topic_ids[n])
            nav += f'<a href="../{WORLD_MANIFEST[same_topic_ids[n]]["slug"]}/"><span>{label} · {other["id"]}</span>{esc(other["title"])}</a>'
    topic_name = meta['topic']
    topic_q = quote(topic_name)
    kind_label = '연구 제안' if topic_name == '세계 법칙' else '과학 해설'
    nature_label = '연구 제안, 승인 정본 아님' if topic_name == '세계 법칙' else '공개 과학 해설, 승인 정본 아님'
    note_text = ('이 글은 작성자의 연구 제안이며, 승인된 정본이 아닙니다. 기존 과학 연구를 바탕으로 정리한 내용을 함께 살펴볼 수 있도록 보고서 전문과 그림을 공개합니다.'
                 if topic_name == '세계 법칙' else
                 '이 글은 원 논문의 출판사 라이선스 기준을 확인해 정리한 순수 과학 해설이며, 학술지의 동료 검토를 거친 논문이 아닙니다. 각 문헌의 원문 링크와 라이선스 표기를 함께 확인해 주세요.')
    body = f'''<article class="report world-detail">
<div class="pub-intro"><a class="back" href="../?topic={topic_q}">← 연구 기록 · {esc(topic_name)}</a>
<div class="identifier">{sid}　/　{kind_label}　/　{meta["date"].replace('-', '.')} 기준</div>
<h1>{esc(meta["title"])}</h1></div>
<div class="columns"><div class="reading"><p class="lead">{esc(meta["summary"])}</p>
<p class="proposal-note">{note_text}</p>
{toc}{sections}{gallery}</div>
<aside class="imprint" aria-label="공개본 기록"><h2>공개 기록</h2><dl>
<dt>작성</dt><dd>{esc(meta["author"])}</dd>
<dt>날짜</dt><dd>{meta["date"].replace('-', '.')}</dd>
<dt>주제</dt><dd>{esc(topic_name)}</dd>
<dt>성격</dt><dd>{nature_label}</dd></dl>
<a href="../?topic={topic_q}">{esc(topic_name)} 목록 보기 →</a>
</aside></div>
</article><div class="turn">{nav}</div>'''
    return shell('research/' + slug + '/', meta['title'], meta['summary'], body)


DIGEST_DIR = PUB / 'digests'


def digest_ids():
    ids = []
    for r in SHARED:
        path = DIGEST_DIR / (r['id'].lower() + '.json')
        if path.exists() and r['id'] not in WORLD_IDS:
            ids.append(r['id'])
    return ids


def digest_table(table):
    if not table or not table.get('rows'):
        return ''
    rows = table['rows']
    head = ''.join(f'<th>{esc(c)}</th>' for c in rows[0])
    body = ''.join('<tr>' + ''.join(f'<td>{esc(c)}</td>' for c in row) + '</tr>' for row in rows[1:])
    cap = f'<caption>{esc(table["caption"])}</caption>' if table.get('caption') else ''
    return f'<div class="table-scroll"><table>{cap}<thead><tr>{head}</tr></thead><tbody>{body}</tbody></table></div>'


def digest_page(sid, meta, order):
    from urllib.parse import quote
    d = json.loads((DIGEST_DIR / (sid.lower() + '.json')).read_text(encoding='utf-8'))
    parts = []
    parts.append('<section class="digest-sec" id="purpose"><h2>연구 목적</h2><p>' + esc(d['purpose']) + '</p></section>')
    items = []
    for p in d['points']:
        if isinstance(p, dict):
            items.append(f'<li><strong>{esc(p["head"])}</strong> {esc(p["text"])}</li>')
        else:
            items.append(f'<li>{esc(p)}</li>')
    parts.append('<section class="digest-sec" id="points"><h2>핵심 내용</h2><ul>' + ''.join(items) + '</ul></section>')
    if d.get('results'):
        res = ''.join('<p>' + esc(x) + '</p>' for x in d['results'])
        parts.append('<section class="digest-sec" id="results"><h2>주요 결과 또는 제안</h2>' + res + '</section>')
    if d.get('table'):
        parts.append('<section class="digest-sec" id="table"><h2>주요 표</h2>' + digest_table(d['table']) + '</section>')
    fig = d.get('figure')
    if fig:
        alt = fig.get('alt') or '연구 그림'
        parts.append(
            '<section class="digest-sec" id="figure"><h2>그림</h2>'
            f'<figure><a href="{esc(fig["file"])}"><img src="{esc(fig["file"])}" alt="{esc(alt)}" loading="lazy" decoding="async"></a>'
            f'<figcaption>{esc(alt)}</figcaption></figure></section>')
    if d.get('limits'):
        lim = ''.join('<p>' + esc(x) + '</p>' for x in d['limits'])
        parts.append('<section class="digest-sec" id="limits"><h2>한계와 확인하지 못한 점</h2>' + lim + '</section>')
    parts.append(
        '<section class="digest-sec source-note" id="source"><h2>출처</h2>'
        f'<p>작성 {esc(meta["author"])} · {meta["date"].replace("-", ".")} · 연구 제안, 승인 정본 아님.</p>'
        '<p>이 페이지는 원 보고서의 전문이 아니라, 작성자의 글을 바탕으로 정리한 요약입니다.</p></section>')
    pos = order.index(sid)
    nav = ''
    for n, label in [(pos - 1, '이전 연구'), (pos + 1, '다음 연구')]:
        if 0 <= n < len(order):
            other = next(r for r in SHARED if r['id'] == order[n])
            nav += f'<a href="../{other["id"].lower()}/"><span>{label} · {other["id"]}</span>{esc(other["title"])}</a>'
    topic_q = quote(meta['topic'])
    body = f'''<article class="report world-detail digest-detail">
<div class="pub-intro"><a class="back" href="../?topic={topic_q}">← 연구 기록 · {esc(meta["topic"])}</a>
<div class="identifier">{sid}　/　연구 제안　/　{meta["date"].replace('-', '.')} 기준</div>
<h1>{esc(meta["title"])}</h1></div>
<div class="columns"><div class="reading"><p class="lead">{esc(meta["summary"])}</p>
<p class="proposal-note">이 글은 작성자의 연구 제안이며, 승인된 정본이 아닙니다. 원문 전체를 옮기지 않고, 연구 목적과 핵심 내용, 주요 결과 또는 제안을 정리했습니다.</p>
{''.join(parts)}</div>
<aside class="imprint" aria-label="공개본 기록"><h2>공개 기록</h2><dl>
<dt>작성</dt><dd>{esc(meta["author"])}</dd>
<dt>날짜</dt><dd>{meta["date"].replace('-', '.')}</dd>
<dt>주제</dt><dd>{esc(meta["topic"])}</dd>
<dt>성격</dt><dd>연구 제안, 승인 정본 아님</dd></dl>
<a href="../?topic={topic_q}">연구 목록 보기 →</a>
</aside></div>
</article><div class="turn">{nav}</div>'''
    return shell('research/' + sid.lower() + '/', meta['title'], meta['summary'], body)

def publish(out):
    assert STUDIES and len({r['slug'] for r in STUDIES}) == len({r['id'] for r in STUDIES}) == len(STUDIES)
    for r in STUDIES:
        assert re.fullmatch('[a-z0-9-]+', r['slug']) and not r['slug'].startswith('demo')
        assert r['credit'].strip() and r['limit'].strip() and r['abstract'].strip()
        assert r.get('published', '').strip(), r['id']
    # Preserve the existing fictional reading room, its offline archive and hash links.
    demo = out/'demo'
    demo.mkdir(exist_ok=True)
    sample = (out/'index.html').read_text(encoding='utf-8')
    sample = sample.replace('<strong>HARU 검토용 예시판</strong>',
                            '<a href="../" style="text-decoration:underline">← 실제 연구소</a>　<strong>HARU 검토용 예시판</strong>',1)
    assert sample.count('<footer>') == 1 and sample.count('</head>') == 1
    sample = sample.replace('<footer>', '<footer>' + footer_method('../'), 1)
    sample = sample.replace('</head>', '<style>' + FOOTER_METHOD_CSS + '</style></head>', 1)
    write(demo/'index.html', sample)
    (demo/'archive.zip').write_bytes((out/'archive.zip').read_bytes())
    DIGEST_IDS[:] = digest_ids()
    pages = {'': home(), 'research/': index(), 'timeline/': timeline()}
    pages.update({url(r): article(i,r) for i,r in enumerate(STUDIES)})
    world_meta = {r['id']: r for r in SHARED}
    pages.update({'research/' + sid.lower() + '/': digest_page(sid, world_meta[sid], DIGEST_IDS) for sid in DIGEST_IDS})
    pages.update({'research/' + WORLD_MANIFEST[sid]['slug'] + '/': world_page(sid, world_meta[sid]) for sid in WORLD_IDS})
    for route, content in pages.items():
        write(out/route/'index.html',content)
    write(out/'citations.html',registry())
    write(out/'sitemap.xml','<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
          + ''.join(f'  <url><loc>{BASE}{route}</loc></url>\n' for route in pages) + '</urlset>\n')
    for sid in DIGEST_IDS:
        fig = json.loads((DIGEST_DIR / (sid.lower() + '.json')).read_text(encoding='utf-8')).get('figure')
        if fig:
            dest = out/'research'/sid.lower()/fig['file']
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_bytes((DIGEST_DIR/'figures'/fig['file']).read_bytes())
    for sid in WORLD_IDS:
        slug = WORLD_MANIFEST[sid]['slug']
        for fig in WORLD_MANIFEST[sid]['figures']:
            dest = out/'research'/slug/fig
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_bytes((WORLD/slug/fig).read_bytes())
    assets = Path('assets')
    styles = []
    for f in sorted(assets.glob('*.woff')):
        (out/f.name).write_bytes(f.read_bytes())
        styles.append("@font-face{font-family:'Lab " + f.stem[:-3] + "';font-weight:" + f.stem[-3:]
                      + ";font-display:swap;src:url('" + f.name + "') format('woff')}")
    (out/'NOTICE.txt').write_bytes((assets/'NOTICE.txt').read_bytes())
    styles += [p.read_text(encoding='utf-8') for p in [assets/'style.css',PUB/'reader.css']]
    write(out/'lab.css','\n'.join(styles))
    print(len(STUDIES), 'public summaries,',len(LINKS),'approved citations')
