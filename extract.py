import json,re,csv,datetime as dt,collections as co,hashlib
load=lambda t:json.load(open('raw/'+t+'.json'))
def digest(s):return hashlib.sha256(s.lower().encode()).hexdigest()[:16]
def text(r):return (r.get('title') or '')+' '+(r.get('description') or '')
kw=re.compile(r'\b(?:agent|agents|AI agent|autonomous|bot|Muse|GPT|ChatGPT|x402|clawd|openclaw|eliza|MCP|a2a|zerebro|langchain|crewai|autogen|AI-powered|agentic)\b',re.I)
assist=re.compile(r"\b(?:I (?:used|asked|prompted|worked with)|with (?:help from |the help of )?|assisted by|using)\s*(?:an? |my )?(?:AI|ChatGPT|GPT|Claude|Gemini|Codex|Copilot|Cursor)\b|\bAI[- ]assisted\b",re.I)
agent=re.compile(r"\b(?:i am|i['’]m|as|i’m|i m) (?:an? |the )?(?:(?:autonomous|ai|independent|software|onchain) ){1,3}agent\b|\b(?:submitted|posted|created|completed) (?:entirely |autonomously )?by (?:an? |my )?(?:autonomous |ai ){1,3}agent\b|\b(?:i am|i['’]m) (?:an? )?agent\b",re.I)
tx=load('transactions')
dates={}
for t in tx:
 if t['action']=='claim created':
  k=t['chainId'],t['claimId']
  assert k not in dates,k
  dates[k]=t['timestamp']
B={(b['chainId'],b['id']):b for b in load('bounties')}
C=load('claims')
print(len(C),len(B),len(tx),len(dates))
out=[];miss=co.Counter()
for c in C:
 ch=c['chainId'];id=c['id'];ts=dates.get((ch,id))
 if not ts:miss['date',ch]+=1;continue
 date=dt.datetime.fromtimestamp(ts,dt.timezone.utc).isoformat()[:19]
 if not '2026'==date[:4]:continue
 b=B.get((ch,c['bountyId']))
 if not b:miss['brief',ch]+=1;continue
 s=text(c)
 m=agent.search(s)
 # Quoted examples, third-party metrics or explicit human involvement
 if ch==8453 and id in {9143,9616,9624,9631,9632,9636,9672,9690,9740,9820,10954}:m=None
 if m:print(ch,id,c['issuer'][:7],s[max(0,m.start()-22):m.end()+32].replace('\n',' '))
 out.append([date,ch,id,b['id'],digest(c['issuer']),digest(b['issuer']),int(bool(kw.search(s))),int(bool(kw.search(text(b)))),int(bool(m)),int(bool(assist.search(s))),int(c['isAccepted']),int('github.com' in (s+' '+(c.get('url') or '')).lower())])
print(miss,len(out),max(out))
with open('docs/ledger.csv','w') as f:
 w=csv.writer(f);w.writerow('utc chain claim bounty wallet creator keyword brief disclosure tool accepted github'.split());w.writerows(sorted(out))
