import csv,json,collections as co
rows=list(csv.DictReader(open('docs/ledger.csv')))
first={};seen=set()
for r in rows:
 for k in 'keyword brief disclosure tool accepted github'.split():r[k]=int(r[k])
 w=r['wallet']
 if r['disclosure']:first.setdefault(w,r['utc'])
 r['known']=int(w in first and first[w]<r['utc'])
 r['new']=int((w,r['creator']) not in seen);seen.add((w,r['creator']))
 r['key']=r['chain'],r['bounty']
def calc(a):
 b=[r for r in a if r['known']]
 count=lambda seq,col:len(set(r[col] for r in seq))
 total=lambda seq,col:sum(r[col] for r in seq)
 return dict(n=len(a),wallets=count(a,'wallet'),briefs=count(a,'key'),hosts=count(a,'creator'),**{k:total(a,k) for k in 'keyword disclosure tool accepted github'.split()},prior=len(b),people=count(b,'wallet'),reach=count(b,'key'),creators=count(b,'creator'),wins=total(b,'accepted'),new=total(b,'new'),quiet=sum(not r['keyword'] for r in b),top=max(co.Counter(r['wallet'] for r in b).values(),default=0))
def month(i):return [r for r in rows if int(r['utc'][5:7])==i]
M=[calc(month(i)) for i in range(1,13)]
def matched(i):return [r for r in month(i) if int(r['utc'][8:10])<=18]
pairs=[calc(matched(i)) for i in [11,12]]
net={c:calc([r for r in rows if r['chain']==c]) for c in sorted(set(r['chain'] for r in rows))}
data=dict(months=M,matched=pairs,all=calc(rows),net=net,last=rows[-1]['utc'],declared=len(first))
print(data['all'],pairs,net.keys(),data['last'],len(first))
print([(m['n'],m['keyword'],m['disclosure'],m['prior']) for m in M])
json.dump(data,open('docs/stats.json','w'),indent=2)
top=co.Counter(r['wallet'] for r in matched(12) if r['known']).most_common(1)[0][0]
data['without']=[calc([r for r in matched(i) if r['wallet']!=top]) for i in [11,12]]
data['overlap']=len(set(r['wallet'] for r in matched(11) if r['known'])&set(r['wallet'] for r in matched(12) if r['known']))
print(data['without'],data['overlap'])
json.dump(data,open('docs/stats.json','w'),indent=2)
