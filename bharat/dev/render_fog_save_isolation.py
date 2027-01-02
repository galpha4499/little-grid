"""Campaign building discovery belongs to fog update, never frame rendering."""
from pathlib import Path

def apply_render_fog_save_isolation(s):
    if 'BHARAT_RENDER_FOG_SAVE_ISOLATION_V1' in s:
        return s
    old="function fog(){\n vis.fill(0);if(S.reveal||has(0,'space')||watch(0)){vis.fill(1);seen.fill(1);return}"
    new="""// BHARAT_RENDER_FOG_SAVE_ISOLATION_V1 — persist the exact existing discovery condition with visibility, independent of drawing.
function rememberCampaignSpotted(){if(campaignActive())for(const b of S.b)if(b.s&&vis[tcell(b.x,b.y)])b.sn=1}
function fog(){
 vis.fill(0);if(S.reveal||has(0,'space')||watch(0)){vis.fill(1);seen.fill(1);rememberCampaignSpotted();return}"""
    assert s.count(old)==1
    s=s.replace(old,new)
    old=" if(working(0,'dish'))seen.fill(1);else for(let i=0;i<vis.length;i++)if(vis[i])seen[i]=1\n}"
    new=" if(working(0,'dish'))seen.fill(1);else for(let i=0;i<vis.length;i++)if(vis[i])seen[i]=1\n rememberCampaignSpotted();\n}"
    assert s.count(old)==1
    s=s.replace(old,new)
    old="if(v&&b.s)b.sn=1;if(!v&&!b.sn)continue"
    new="if(v&&b.s&&!campaignActive())b.sn=1;if(!v&&!b.sn)continue"
    assert s.count(old)==1
    return s.replace(old,new)

if __name__=='__main__':
    p=Path('bharat/index.html')
    p.write_text(apply_render_fog_save_isolation(p.read_text()))
