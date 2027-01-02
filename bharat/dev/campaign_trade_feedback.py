"""Truthful existing storehouse trade affordances and transaction feedback; no pricing changes."""
def apply_campaign_trade_feedback(s):
    a="function campaignQueueStatus(b){"
    b="""// BHARAT_CAMPAIGN_TRADE_FEEDBACK_V1 — mirror trade() availability and exact rounded quote.
function campaignTradeReason(r,buy){
 const n=N(0);
 if(!['food','timber','metal','oil'].includes(r))return 'Choose goods at a storehouse';
 if(n.embargo>0)return 'Trade embargo for '+Math.ceil(n.embargo)+'s';
 if(!has(0,'store'))return 'No completed storehouse is available';
 if(buy&&n.res.wealth<Math.round(n.price[r]))return 'Need '+Math.round(n.price[r])+' wealth';
 if(!buy&&n.res[r]<100)return 'Need 100 '+RNAME[r].toLowerCase()+' to sell';
 return ''
}
function campaignTradeCard(r,buy){
 const n=N(0),reason=campaignTradeReason(r,buy),v=buy?'Buy':'Sell',quote=Math.round(n.price[r]*(buy?1:.55));
 return '<button class="act'+(reason?' off':'')+'" data-a="'+v.toLowerCase()+':'+r+'" aria-label="'+v+' 100 '+RNAME[r]+(reason?' · '+reason:'')+'">'+svg(RI[r],'style="width:26px;height:26px"')+v+' 100<br>'+RNAME[r]+'<span class=c><i>'+svg(RI.wealth)+(buy?'':'+')+quote+'</i></span></button>'
}
function campaignQueueStatus(b){"""
    assert s.count(a)==1
    s=s.replace(a,b)
    a="""if(b.k==='store'&&menuPage==='trade'){a='';for(let r of ['food','timber','metal','oil'])a+="""
    b="""if(b.k==='store'&&menuPage==='trade'){a='';if(campaignActive()){for(const r of ['food','timber','metal','oil'])a+=campaignTradeCard(r,true)+campaignTradeCard(r,false)}else for(let r of ['food','timber','metal','oil'])a+="""
    assert s.count(a)==1
    s=s.replace(a,b)
    a="""else if(v==='buy'||v==='sell'){if(!trade(0,k,v==='buy'))toast(n.embargo>0?'Trade embargo for '+Math.ceil(n.embargo)+'s':v==='buy'?'Not enough wealth':'You need 100 to sell');ui()}"""
    b="""else if(v==='buy'||v==='sell'){if(campaignActive()){const buy=v==='buy',reason=campaignTradeReason(k,buy);if(reason)toast(reason);else{const quote=Math.round(n.price[k]*(buy?1:.55));if(trade(0,k,buy))toast((buy?'Bought':'Sold')+' 100 '+RNAME[k].toLowerCase()+' · '+quote+' wealth '+(buy?'paid':'received'));else toast('Trade unavailable')}}else if(!trade(0,k,v==='buy'))toast(n.embargo>0?'Trade embargo for '+Math.ceil(n.embargo)+'s':v==='buy'?'Not enough wealth':'You need 100 to sell');ui()}"""
    assert s.count(a)==1
    return s.replace(a,b)
if __name__=='__main__':
    from pathlib import Path
    p=Path('bharat/index.html')
    p.write_text(apply_campaign_trade_feedback(p.read_text()))
