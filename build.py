from pathlib import Path
import re,json,html
source=Path('agentic_workflow_mapping_AP3_public.html').read_text()
def get(s,pattern):
    m=re.search(pattern,s,re.S)
    assert m,pattern
    return html.unescape(re.sub('<[^>]+>','',m[1])).strip()
data=[]
def add(app,title,desc,kind,parent=None):
    data.append(dict(app=app,title=title,desc=desc,kind=kind,parent=parent))
def agent(x,app,parent=None):
    name,desc=('agent-name','agent-desc') if parent is not None else ('o-agent-name','o-desc')
    add(app,get(x,name+'">(.*?)</span>'),get(x,desc+'">(.*?)</div>'),get(x,'class="at[^"]*">(.*?)</span>'),parent)
for section in source.split('<div class="app-section"')[1:]:
    app=get(section,r'class="app-hdr".*?<span>(.*?)</span>')
    for block in section.split('<div class="wf-block">')[1:]:
        parent=len(data)
        add(app,get(block,r'class="wf-hdr".*?<span[^>]*>(.*?)</span>'),get(block,r'class="wf-desc">(.*?)</div>'),'Workflow')
        for x in block.split('<div class="agent-card"')[1:]:
            agent(x,app,parent)
for section in source.split('<div class="o-app">')[1:]:
    app=get(section,r'class="o-app-hdr">(.*?) — \d+ agents?</div>')
    for x in section.split('<div class="o-agent"')[1:]:
        agent(x,app)
assert len(data)==316 and sum(x['parent'] is not None for x in data)==125
assert sum(x['kind']=='Workflow' for x in data)==67
assert all(x['title'] for x in data)
Path('index.html').write_text(Path('catalog.html.in').read_text().replace('DOC_DATA',json.dumps(json.loads(Path('references.json').read_text())).replace('<',r'<')).replace('CATALOG_DATA',json.dumps(data).replace('<',r'\u003c')))
