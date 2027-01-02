"""Campaign-only prices for expedition units and cheaper locally recruited foot warriors.
Legacy U table and paid queue receipts are deliberately unchanged."""
def apply_campaign_unit_economy(s):
    a="  base=campaignActive()&&s===0&&k==='scout'?{metal:30,oil:20}:U[k][2];let c=cls(k)"
    b="""  const campaignPrice=campaignActive()&&s===0?({
   para:{food:70,metal:30,oil:4},scout:{food:4,metal:30,oil:20},
   atgm:{food:35,metal:30,oil:4},heli:{food:4,metal:60,oil:55},
   truck:{food:20,metal:20,oil:10},
   sspear:{food:26,timber:4},sbow:{food:23,timber:10}
  })[k]:null;
  base=campaignPrice||U[k][2];let c=cls(k)"""
    assert s.count(a)==1, "campaign unit price anchor"
    s=s.replace(a,b,1)
    a="Keep the oil flowing; vehicles slow when fuel runs out."
    b=a+" Modern military units and supply trucks need food, metal and oil; allied foot warriors use cheaper local food and timber."
    assert s.count(a)==1, "campaign help price anchor"
    return s.replace(a,b,1)
