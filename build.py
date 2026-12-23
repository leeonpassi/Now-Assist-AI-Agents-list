from pathlib import Path
import re,json,html
source=Path('agentic_workflow_mapping_AP3_public.html').read_text()
def get(s,pattern):
 m=re.search(pattern,s)
 return html.unescape(re.sub('<[^>]+>','',m[1])).strip() if m else ''
data=[]
for section in source.split('<div class="app-section"')[1:]:
 app=get(section,r'class="app-hdr".*?<span>(.*?)</span>')
 for block in section.split('<div class="wf-block">')[1:]:
  title=get(block,r'class="wf-hdr".*?<span[^>]*>(.*?)</span>')
  agents=[[get(x,r'class="agent-name">(.*?)</span>'),get(x,r'class="agent-desc">(.*?)</div>')] for x in block.split('<div class="agent-card"')[1:]]
  data.append([app,title,get(block,r'class="wf-desc">(.*?)</div>'),agents])
for x in source.split('<div class="o-agent"')[1:]:
 data.append(['Unmapped agents',get(x,r'class="o-agent-name">(.*?)</span>'),get(x,r'class="o-desc">(.*?)</div>'),[]])
assert len(data)==191 and all(r[0] and r[1] for r in data)
assert sum(len(r[3]) for r in data)==125
Path('index.html').write_text(Path('partner.html.in').read_text().replace('CATALOG_DATA',json.dumps(data).replace('<',r'\u003c')))
