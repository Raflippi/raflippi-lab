from pathlib import Path
import json,base64,subprocess,zipfile,os,sys
P=Path(__file__).resolve().parent
os.chdir(P)
out=P/'dist'
out.mkdir(exist_ok=True)
data=[]
catalog=json.loads(Path('catalog.json').read_text(encoding='utf8'))
appendix=Path('charter-note.md').read_text(encoding='utf8').strip()
for slug,rid,title,typ,status,desc,author,reviewer,nature,time,links,topic in json.loads(Path('records.json').read_text(encoding='utf8')):
    body=Path('records/'+slug+'.md').read_text(encoding='utf8')
    group='research' if slug in catalog else 'ethics' if slug in ['review','charter'] else 'log'
    extra=catalog.get(slug,{})
    if slug=='charter':
        extra=dict(appendix=dict(title='헌장에 덧붙이는 글',author='라플',date='2026.12.27',body=appendix))
    data.append(dict(slug=slug,id=rid,title=title,type=typ,group=group,topic=topic,status=status,desc=desc,author=author,reviewer=reviewer,nature=nature,time=time,links=links,date='2026-12-27',body=body,**extra))
# Only the included examples use DEMO- IDs. Keep the original rendering for real records.
demo = bool(data) and all(r['id'].startswith('DEMO-') for r in data)
if demo:
    for r in data:
        if 'appendix' in r:
            r['appendix']['author'] = '예시 편집자'
slugs={d['slug'] for d in data}
assert len(slugs)==len(data) and catalog.keys()<=slugs
assert all(set(d['links'])<=slugs for d in data)
aliases=set()
for row in data:
    for item in row.get('notes',[]):
        assert row['body'].count(item['after'])==1, (row['slug'], item['after'])
        for old in item['previous']:
            assert old not in aliases|slugs
            aliases.add(old)
        assert all(ref['url'].startswith('https://') for ref in item['refs'])
a=Path('assets')
src=Path('template.html').read_text(encoding='utf8').replace('/*STYLE*/',(a/'style.css').read_text(encoding='utf8')).replace('/*APP*/',(a/'app.js').read_text(encoding='utf8')).replace('__RECORDS__',json.dumps(data,ensure_ascii=False).replace('<',r'\u003c'))
letters=''.join(sorted(set(src+'韓國語綴実驗檢本檢討檔案記錄現關書庫確認驗書庫會未承認年月日時分秒個人口資料於試未確定·저장다운로드책갈피')|set(chr(i) for i in range(32,127))))
a.joinpath('chars.txt').write_text(letters,encoding='utf8')
base=Path('/usr/share/fonts/truetype/artifacts')
fonts=[]; lic=[]
if '--fonts' in sys.argv or not (a/'Serif400.woff').exists():
    for f,n,w in [('NotoSerifCJK-Regular','Serif',400),('NotoSansCJK-Regular','Sans',400),('NotoSansCJK-Bold','Sans',700),('space-grotesk/SpaceGrotesk_700Bold','Grotesk',700),('dm-mono/DMMono_400Regular','Mono',400)]:
        dest=a/(n+str(w)+'.woff')
        if f.startswith('Noto'):
            font=['/usr/share/fonts/opentype/noto/'+f+'.ttc','--font-number=1']
        else:
            font=[str(base/(f+'.ttf'))]
        lettersFile=['--text-file=assets/chars.txt'] if n in ('Sans','Serif') else ['--unicodes=U+0020-007E,U+00A0-00FF']
        if '--fonts' in sys.argv or not dest.exists():
            subprocess.run(['pyftsubset',*font,*lettersFile,'--flavor=woff','--layout-features=kern,liga,locl,ccmp','--output-file='+str(dest)],check=True)
    lines=Path('/usr/share/doc/fonts-noto-cjk/copyright').read_text().splitlines()
    lic=['Noto Sans CJK KR / Noto Serif CJK KR (subset)','Copyright 2010–2012 Google Corporation, © 2014–2021 Adobe. All rights reserved.','\n'.join(lines[222:313])]
    for d in ['space-grotesk','dm-mono']:
        lic.append((base/d/'OFL.txt').read_text())
    (a/'NOTICE.txt').write_text('\n\n'.join(lic),encoding='utf8')
for f in sorted(a.glob('*.woff')):
    n=f.stem[:-3];w=f.stem[-3:]
    fonts.append("@font-face{font-family:'Lab "+n+"';font-weight:"+w+";font-display:swap;src:url(data:font/woff;base64,"+base64.b64encode(f.read_bytes()).decode()+") format('woff')}")
src=src.replace('/*FONTS*/',''.join(fonts)).replace('__LICENSES__',(a/'NOTICE.txt').read_text(encoding='utf8').replace('</script','<\\/script'))
if demo:
    # Identify the example build in every view, keep bookmarks separate, and avoid false attributions.
    src=src.replace('>비공개</button>', '>예시판</button>')
    src=src.replace('rlab-v1-', 'rlab-haru-demo-v6-')
    src=src.replace('라플 · ChatGPT', '예시 대화').replace('라플 대화 기록', '예시 대화 기록')
    src=src.replace('헌장에 덧붙이는 글 · 라플', '헌장에 덧붙이는 글 · 예시 문서')
    src=src.replace('<main id="page"', '<p class="wrap" role="note" style="margin-block:1em;color:#913416">HARU 검토용 예시판 · 원고와 주석은 모두 예시입니다. 화면의 수치는 예시판에서 실행한 결과가 아닙니다.</p><main id="page"')
(out/'index.html').write_text(src,encoding='utf8')
with zipfile.ZipFile(out/'archive.zip','w',zipfile.ZIP_DEFLATED,compresslevel=8) as z:
    z.write(out/'index.html','RAFLIPPI-LAB-Private.html')
    z.writestr('index.json',json.dumps(data,ensure_ascii=False,indent=2))
    for p in [Path('README.md'),Path('build.py'),Path('template.html'),Path('records.json'),Path('catalog.json'),Path('charter-note.md'),*(Path('records')/(d['slug']+'.md') for d in data),*a.glob('*')]:
        if p.is_file():z.write(p)
print(len(data),'records', len(src.encode()),'bytes')
