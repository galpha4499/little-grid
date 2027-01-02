"""Name the campaign's automatic worker assignment setting consistently."""
from pathlib import Path

def apply_campaign_idle_workers_label(s):
    marker = "// BHARAT_CAMPAIGN_IDLE_WORKERS_LABEL_V1 — engineers and Sindhi villagers both find work.\n"
    if marker in s:
        return s
    old = "row('autoset','Idle citizens find work',"
    new = "row('autoset',campaignActive()?'Idle villagers and engineers find work':'Idle citizens find work',"
    anchor = "function menu(){"
    assert s.count(old) == 1, (old, s.count(old))
    assert s.count(anchor) == 1
    return s.replace(old, new, 1).replace(anchor, marker + anchor, 1)

if __name__ == '__main__':
    p = Path('bharat/index.html')
    p.write_text(apply_campaign_idle_workers_label(p.read_text()))
