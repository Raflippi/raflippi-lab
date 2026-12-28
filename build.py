from pathlib import Path
import json,base64,subprocess,zipfile,os,sys
P=Path(__file__).resolve().parent
os.chdir(P)
out=P/'dist'
out.mkdir(exist_ok=True)
data=[]
chronology=json.loads(Path('chronology.json').read_text(encoding='utf8'))
catalog=json.loads(Path('catalog.json').read_text(encoding='utf8'))
appendix=Path('charter-note.md').read_text(encoding='utf8').strip()
for slug,rid,title,typ,status,desc,author,reviewer,nature,time,links,topic in json.loads(Path('records.json').read_text(encoding='utf8')):
    body=Path('records/'+slug+'.md').read_text(encoding='utf8')
    group='research' if slug in catalog else 'ethics' if slug in ['review','charter'] else 'log'
    extra=catalog.get(slug,{})
    if slug=='charter':
        extra=dict(appendix=dict(title='헌장에 덧붙이는 글',author='예시 기록자',date='2031.03.03',body=appendix))
    data.append(dict(slug=slug,id=rid,title=title,type=typ,group=group,topic=topic,status=status,desc=desc,author=author,reviewer=reviewer,nature=nature,time=time,links=links,date='2031-06-10',trace=chronology[slug],body=body,**extra))
slugs={d['slug'] for d in data}
assert len(slugs)==len(data) and catalog.keys()<=slugs and slugs==chronology.keys()
assert all(row['trace']['roles'][0][1]==row['author'] for row in data)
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
(out/'index.html').write_text(src,encoding='utf8')
with zipfile.ZipFile(out/'archive.zip','w',zipfile.ZIP_DEFLATED,compresslevel=8) as z:
    z.write(out/'index.html','RAFLIPPI-LAB-Demo.html')
    z.writestr('index.json',json.dumps(data,ensure_ascii=False,indent=2))
    for p in [Path('README.md'),Path('build.py'),Path('template.html'),Path('records.json'),Path('chronology.json'),Path('catalog.json'),Path('charter-note.md'),*(Path('records')/(d['slug']+'.md') for d in data),*(a/f for f in ['style.css', 'NOTICE.txt', 'Grotesk700.woff', 'Mono400.woff', 'Sans400.woff', 'Sans700.woff', 'Serif400.woff', 'app.js'])]:
        if p.is_file():z.write(p)
print(len(data),'records', len(src.encode()),'bytes')

# The standalone demo archive can be rebuilt without the publication directory.
if Path('publication').is_dir():
    from publish import publish
    publish(out)
