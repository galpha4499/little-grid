"""Show campaign-specific worker names in the expedition research queue."""
from pathlib import Path

def apply_research_worker_label(s):
    old = "function libraryPage(){"
    marker = "// BHARAT_RESEARCH_WORKER_LABEL_V1 — match the producing building's worker label.\n"
    if marker in s:
        return s
    a = "q.ty==='u'?U[q.k][0]:q.ty==='sch'?'Research engineer':q.ty==='t'?campaignActive()"
    b = "q.ty==='u'?(campaignActive()&&q.k==='citizen'?campaignQueueName(l,q):U[q.k][0]):q.ty==='sch'?'Research engineer':q.ty==='t'?campaignActive()"
    assert s.count(a) == 1, (a, s.count(a))
    assert s.count(old) == 1
    return s.replace(a, b, 1).replace(old, marker + old, 1)

if __name__ == '__main__':
    p = Path('bharat/index.html')
    p.write_text(apply_research_worker_label(p.read_text()))
