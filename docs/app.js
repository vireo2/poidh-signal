const el=id=>document.getElementById(id)
const months='Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec'.split(' ')
const pct=(x,y)=>(100*x/y).toFixed(1)+'%'
function table(id,head,rows){
 el(id).innerHTML='<table><thead><tr>'+head.map(s=>'<th>'+s+'</th>').join('')+'</tr></thead><tbody>'+rows.map(r=>'<tr>'+r.map(s=>'<td>'+s+'</td>').join('')+'</tr>').join('')+'</tbody></table>'
}
function tabs(id,labels,render){
 const controls=el(id)
 controls.replaceChildren(...labels.map((label,i)=>{
 let b=document.createElement('button');b.textContent=label
 b.onclick=()=>{for(const t of controls.children)t.setAttribute('aria-pressed',String(t===b));render(i)}
 return b
 }))
 controls.firstChild.click()
}
fetch('stats.json').then(r=>r.json()).then(d=>{
 el('tiles').innerHTML=d.matched.map((m,i)=>'<div><small>'+months[10+i]+' 2026</small><strong>'+m.reach+' / '+m.briefs+'</strong><div class="tiles" aria-hidden="true">'+Array.from({length:m.briefs},(_,j)=>'<i class="'+(j<m.reach?'on':'')+'"></i>').join('')+'</div><b>'+pct(m.reach,m.briefs)+'</b></div>').join('')
 tabs('switch',['All wallets','Exclude December leader'],i=>table('compare',['Days 1–18','Wallets','Claims','Creators','Reach','Share'],(i?d.without:d.matched).map((m,j)=>[months[10+j],m.people,m.prior,m.creators,m.reach+' / '+d.matched[j].briefs,pct(m.reach,d.matched[j].briefs)])))
 const metrics=['keyword','disclosure','prior','tool','github']
 tabs('metrics',['Keywords','Disclosures','Follow-ups','Tool language','GitHub links'],i=>{
 const k=metrics[i],max=Math.max(...d.months.map(m=>m[k]/m.n))
 el('chart').innerHTML=d.months.map((m,j)=>'<div title="'+m[k]+' of '+m.n+'"><div class="bar"><b>'+pct(m[k],m.n).slice(0,-1)+'</b><i style="height:'+150*m[k]/m.n/max+'px"></i></div><span>'+months[j]+'</span></div>').join('')
 el('legend').textContent=['Agent vocabulary can come from the prompt itself.','Explicit attribution in the current claim.','Same wallet, strictly after disclosure.','Language consistent with using AI tools.','github.com in text or media URL. A code signal only.'][i]+' Percent of claims. Scale resets per signal. Orange shows partial December.'
 })
 table('monthly',['Month','Claims','Words','Declared','Later','Tools','GitHub'],d.months.map((m,i)=>[months[i],m.n,...metrics.map(k=>m[k])]))
 table('net',['Chain','Claims','Disclosures','Later','Accepted later'],Object.entries(d.net).map(([k,m])=>[{'1':'Ethereum','8453':'Base','42161':'Arbitrum'}[k],m.n,m.disclosure,m.prior,m.wins]))
})
