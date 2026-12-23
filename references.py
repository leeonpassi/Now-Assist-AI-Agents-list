"""Run with the two release checkouts' markdown/intelligent-experiences directories."""
from pathlib import Path
import sys,re,json,html
def clean(s):
    return html.unescape(re.sub(r'<[^>]+>',' ',s).replace(chr(92),'').replace('**','').strip(' "')).strip()
def extract(folder,release):
    rows=[]
    for file in sorted(Path(folder).glob('*.md')):
        text=file.read_text()
        if '\nAllowed user roles' not in text: continue
        fields=dict(re.findall(r'^([a-z_]+): (.+)$',text.split('---')[1],re.M))
        assert fields['release']==release
        def cell(label):
            m=re.search(r'^'+label+r'[^\n]*\s*</td><td>(.*?)</td>',text,re.M|re.S)
            return m[1].strip() if m else ''
        def role(label):
            s=re.sub(r'[0-9a-fA-F]{32}', 'See source for role ID', clean(cell(label)))
            return ' '.join(s.split()) if len(s)<220 and 'http' not in s else ''
        tools=cell('Tools')
        kinds=[clean(k) for k in re.findall(r'^- +\*\*([^*]+)\*\*',tools,re.M) if len(k)<45]
        title=clean(fields['title'])
        area=clean((fields['breadcrumb'].split(' AI agents,')[0] if ' AI agents,' in fields['breadcrumb'] else fields['breadcrumb'].split(',')[0]).strip('[')).removesuffix(' AI agents')
        rows.append(dict(id=file.stem,title=title,app=area,kind='Voice' if 'voice-agent' in file.name else 'Standard',
            roles=role('Allowed user roles'),access=role('Data access roles'),tools=list(dict.fromkeys(kinds)),
            date=clean(fields['last_updated'])))
    return rows
if __name__=='__main__':
    refs={r:extract(p,r) for r,p in zip(['australia','brazil'],sys.argv[1:])}
    assert len(refs)==2 and all(len(v)>500 for v in refs.values())
    Path('references.json').write_text(json.dumps(refs,ensure_ascii=False,indent=2)+'\n')
