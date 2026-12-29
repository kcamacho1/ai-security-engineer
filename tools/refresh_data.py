from pathlib import Path
import re,json
root=Path(__file__).resolve().parents[1]
data=json.dumps(json.loads((root/'curriculum.json').read_text()),ensure_ascii=False).replace('</','<\\/')
p=root/'index.html'
s=p.read_text()
s,n=re.subn(r'(<script id="curriculum-data" type="application/json">).*?(</script>)',lambda m:m[1]+data+m[2],s,flags=re.S)
assert n==1
p.write_text(s)
