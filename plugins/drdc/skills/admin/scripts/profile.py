"""Pick exact profiles or a short shortlist without reading the whole catalogue in chat."""
import argparse
import json
import re
from pathlib import Path

def select(text, rows):
    q=text.strip().lower()
    if q.isdigit():
        return [x for x in rows if x["id"]==q.zfill(3)]
    if q in ("", "default", "defaults"):
        return rows[:10]
    if q=="all":
        return rows
    aliases={'multivendor':'multi vendor','ventor':'vendor','properties':'property','jameen':'plots','zameen':'plots','dukan':'store','schooling':'school','sport':'sports','wordpress':'publishing','cms':'publishing'}
    tokens=[aliases.get(w,w) for w in re.findall(r'[a-z0-9]+',q) if w not in {'an','for','admin','panel','project','website','the','a'}]
    def rank(x):
        name=x['name'].casefold().replace('-',' ')
        rest=' '.join([x['group'],x['records'],x['role'],*x['modules']]).casefold()
        return sum(5*(t in name)+2*(t in rest) for t in tokens)
    return [v for v in sorted(rows,key=rank,reverse=True) if rank(v)][:3]

if __name__=='__main__':
    a=argparse.ArgumentParser(description=__doc__)
    a.add_argument('query',nargs='*')
    args=a.parse_args()
    rows=json.loads((Path(__file__).resolve().parents[1]/'assets/profiles.json').read_text(encoding='utf-8'))
    q=' '.join(args.query)
    found=select(q,rows)
    if len(found)>3:
        for item in found:
            print(item['id'],item['name'],'|',item['group'])
    elif found:print(json.dumps(found,ensure_ascii=False,indent=2))
    else:print('No direct match. Use the closest default and ask about the workflow.')

