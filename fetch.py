import json,subprocess,pathlib,time,concurrent.futures as cf
def fetch(t):
 rows=[]
 for offset in range(0,100000,100):
  url=f'https://indexer.poidh.xyz/api/v1/{t}?limit=100&offset={offset}'
  p=pathlib.Path(f'raw/{t}-{offset}')
  if not p.exists():
   b=subprocess.check_output(['curl','-fsSL','--max-time','35','--retry','5',url])
   assert isinstance(json.loads(b),list)
   p.write_bytes(b)
  a=json.loads(p.read_bytes())
  if not a: break
  rows.extend(a)
  if len(a)<100: break
  time.sleep(.08)
 keys=[(i['chainId'],i['tx'],i['index'],i['action'],i['claimId'],i['bountyId']) if t=='transactions' else (i['chainId'],i['id']) for i in rows]
 assert len(keys)==len(set(keys)),t
 print(t,len(rows),flush=True)
 pathlib.Path('raw/'+t+'.json').write_text(json.dumps(rows))
if __name__=='__main__':
 pathlib.Path('raw').mkdir(exist_ok=True)
 with cf.ThreadPoolExecutor(3) as pool:list(pool.map(fetch,['claims','transactions','bounties']))
