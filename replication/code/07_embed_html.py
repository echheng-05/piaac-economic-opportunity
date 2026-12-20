from pathlib import Path
import re,json
P=Path(__file__).resolve().parents[1]
p=P.parent/'docs/index.html'
data=(P/'output/tables/page_data.json').read_text()
# HTML script type JSON has no executable content. Escape '<' to prevent a closing tag.
data=data.replace('<','\\u003c')
text=p.read_text()
assert text.count('/*DATA_START*/')>=1
text=re.sub(r'/\*DATA_START\*/.*?/\*DATA_END\*/',lambda m:'/*DATA_START*/'+data+'/*DATA_END*/',text,count=1,flags=re.S)
p.write_text(text)
print('Embedded aggregate data:',len(data),'bytes; one offline HTML file')
