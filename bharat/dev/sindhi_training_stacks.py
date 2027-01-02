"""Optional allied foot-unit batch cards, ordinary single cards and paid FIFO retained."""
MARK='// BHARAT_SINDHI_TRAINING_STACKS_V1'
def apply_sindhi_training_stacks(s):
    if MARK in s:return s
    def rep(a,b):
        nonlocal s
        assert s.count(a)==1,(a,s.count(a))
        s=s.replace(a,b)
    rep("const order_=(ty,k,b,label,pic)=>cut(ty,k)?'':btn('q:'+ty+':'+k,label,pic,{c:cost(0,ty,k),off:b.q.length>=6||!!why(0,ty,k,b)})",r'''// BHARAT_SINDHI_TRAINING_STACKS_V1
const sindhiStackUnit=k=>k==='sspear'||k==='sbow';
const sindhiStackSite=b=>campaignActive()&&S.sc.map!==1&&S.sc.safe&&b?.k==='barracks'&&b.s===0&&b.hp>0&&b.done>=1&&!b.as;
const sindhiSpokenCost=c=>Object.entries(c).map(([r,v])=>v+' '+RNAME[r].toLowerCase()).join(', ');
function sindhiBatchPreview(b,k,maxCount=3){
 const c=cost(0,'u',k),n=N(0);
 if(!sindhiStackSite(b)||!sindhiStackUnit(k)||why(0,'u',k,b))return {count:0,total:{}};
 let room=Math.min(maxCount,6-b.q.length,popCap(n)-popOf(0)-queued(0));
 for(const [r,v] of Object.entries(c))if(v>0)room=Math.min(room,Math.floor(n.res[r]/v));
 const count=Math.max(0,Math.floor(room));
 return {count,total:Object.fromEntries(Object.entries(c).map(([r,v])=>[r,v*count]))};
}
function sindhiTrainStack(b,k,action){
 const [,,,raw]=action.split(':'),limit=Number(raw);
 if(!sindhiStackSite(b)||!sindhiStackUnit(k)||!b.q||String(b.i)!==action.split(':')[2]||![2,3].includes(limit))return;
 const {count}=sindhiBatchPreview(b,k,limit);
 if(count<2)return toast('Batch unavailable · use the single training card');
 let made=0;
 while(made<count&&order(b,'u',k))made++;
 if(made){toast('Queued '+made+' '+campaignUnitLabel(k));ui(true)}
}
function sindhiLabelledCard(html,label){
 const safe=productionHtmlSafe(label);
 return html.replace('<button ','<button aria-label="'+safe+'" title="'+safe+'" ');
}
function sindhiBatchCard(b,k,pic){
 if(!sindhiStackSite(b)||!sindhiStackUnit(k))return '';
 const {count,total}=sindhiBatchPreview(b,k);
 if(count<2)return '';
 return sindhiLabelledCard(btn('train-stack:'+k+':'+b.i+':'+count,k==='sspear'?'Batch spearmen':'Batch archers',pic,{c:total,n:'×'+count}),'Train '+count+' '+campaignUnitLabel(k)+' · total cost: '+sindhiSpokenCost(total));
}
const order_=(ty,k,b,label,pic)=>{
 if(cut(ty,k))return '';
 const c=cost(0,ty,k),html=btn('q:'+ty+':'+k,label,pic,{c,off:b.q.length>=6||!!why(0,ty,k,b)});
 return ty==='u'&&sindhiStackSite(b)&&sindhiStackUnit(k)?sindhiLabelledCard(html,'Train 1 '+campaignUnitLabel(k)+' · cost: '+sindhiSpokenCost(c))+sindhiBatchCard(b,k,pic):html;
}''')
    rep("function queueHtml(b){\n if(campaignActive()&&b.q.length)return b.q.map((q,i)=>{",r'''function sindhiQueueStacks(b){
 const groups=[];
 b.q.forEach((q,i)=>{
  const prev=groups.at(-1);
  if(sindhiStackSite(b)&&q.ty==='u'&&sindhiStackUnit(q.k)&&prev?.q.ty==='u'&&prev.q.k===q.k&&prev.count<3){prev.count++;prev.tail=i}
  else groups.push({q,i,tail:i,count:1});
 });
 return groups;
}
function queueHtml(b){
 if(campaignActive()&&b.q.length)return sindhiQueueStacks(b).map(({q,i,tail,count})=>{''')
    rep("""  return '<button class="act q q-label" data-a="cancel:'+i+':'+queueActionId(q)+'" aria-label="Cancel '+name+'" title="Cancel '+name+'">'+
   '<canvas width=72 height=72 data-p="'+pic+'"></canvas><span class="queue-name">'+name+'</span><small class="queue-status">'+
   (i?'Queued':queuePercent(q)+'%')+' · Cancel</small><u><i style="width:'+(i?0:queuePercent(q))+'%"></i></u></button>'""",r'''  const label=count>1?'Cancel one '+name+' · '+count+' in stack':'Cancel '+name;
  return '<button class="act q q-label" data-a="cancel:'+tail+':'+queueActionId(b.q[tail])+'" aria-label="'+label+'" title="'+label+'">'+
   '<canvas width=72 height=72 data-p="'+pic+'"></canvas>'+ (count>1?'<em>×'+count+'</em>':'') +'<span class="queue-name">'+name+'</span><small class="queue-status">'+
   (i?'Queued':queuePercent(q)+'%')+(count>1?' · Cancel 1':' · Cancel')+'</small><u><i style="width:'+(i?0:queuePercent(q))+'%"></i></u></button>' ''')
    rep(" else if(v==='q'){if(!b?.q)", " else if(v==='train-stack'){sindhiTrainStack(b,k,s)}\n else if(v==='q'){if(!b?.q)")
    rep(" ['Take the strongholds',", " ['Allied training','After the royal rescue, train single Sindhi spearmen or archers at the barracks, or use their optional batch card for up to three paid orders. Stacks train in sequence; cancel returns one order at a time.'],\n ['Take the strongholds',")
    return s
if __name__=='__main__':
    from pathlib import Path
    p=Path('bharat/index.html');p.write_text(apply_sindhi_training_stacks(p.read_text()))
