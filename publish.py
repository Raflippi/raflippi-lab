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


def shell(route, title, description, body, meta=''):
    prefix = '../' * route.count('/')
    header = TEMPLATE[:TEMPLATE.index('<nav aria-label="공간">')]
    header = header.replace('<meta name="robots" content="noindex,nofollow,noarchive">', '')
    header = header.replace("font-src data:", "font-src 'self' data:")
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
<footer><div class="wrap foot"><div><strong>RAFLIPPI LAB</strong><span>라프리피 에이전트 사무소</span></div>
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
        rows.append(f'<div class="study-row shared-row" data-kind="연구 제안" data-topic="{esc(r["topic"])}" data-text="{esc(searchable)}">'
                    f'<span class="loc"><b>{esc(r["id"])}</b>연구 제안</span>'
                    f'<span class="entry-text"><strong>{esc(r["title"])}</strong><span class="shared-author">작성 {esc(r["author"])}</span>'
                    f'<span>{esc(r["summary"])}</span></span>'
                    f'<time datetime="{r["date"]}">{r["date"].replace("-", ".")}</time><span class="arr" aria-hidden="true"></span></div>')
    return ('<section class="shared-records" aria-labelledby="shared-title"><div class="strip shared-head">'
            f'<h2 id="shared-title">공유 연구 목록 <span class="topic-n">({len(SHARED)})</span></h2>'
            '<p>비공개 연구 허브에 보관된 연구입니다. 제목, 작성자, 날짜, 요약만 목록으로 공유하며, 모두 작성자의 연구 제안이고 승인된 정본이 아닙니다.</p></div>'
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
    return page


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
    write(demo/'index.html', sample)
    (demo/'archive.zip').write_bytes((out/'archive.zip').read_bytes())
    pages = {'': home(), 'research/': index(), 'timeline/': timeline()}
    pages.update({url(r): article(i,r) for i,r in enumerate(STUDIES)})
    for route, content in pages.items():
        write(out/route/'index.html',content)
    write(out/'citations.html',registry())
    write(out/'sitemap.xml','<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
          + ''.join(f'  <url><loc>{BASE}{route}</loc></url>\n' for route in pages) + '</urlset>\n')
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
