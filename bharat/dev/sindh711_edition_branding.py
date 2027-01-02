"""Owner-edition branding. Keep series identity, story, storage and PWA identity."""
OLD='Akhand Bharat: The Last Expedition'
TITLE='Akhand Bharat: Sindh 711 Edition'
SUB_OLD='<span class=film-subtitle>The Last Expedition</span>'
SUB_NEW='<span class=film-subtitle>Sindh 711 Edition</span>'

def apply_sindh711_edition_branding(s):
    if '<title>'+TITLE+'</title>' in s and SUB_NEW in s:return s
    def rep(a,b):
        nonlocal s
        assert s.count(a)==1,(a,s.count(a))
        s=s.replace(a,b,1)
    rep('<title>'+OLD+'</title>','<title>'+TITLE+'</title>')
    # Edition now carries place/date; keep a small context eyebrow rather
    # than repeating Sindh 711 in two adjacent labels.
    rep('<span class=film-eyebrow>Sindh · 711 CE</span> <span class=film-title>Akhand Bharat</span> '+SUB_OLD,
        '<span class=film-eyebrow>Alternate history campaign</span> <span class=film-title>Akhand Bharat</span> '+SUB_NEW)
    return s

def apply_sindh711_edition_manifest(s):
    a='"name":"'+OLD+'"';b='"name":"'+TITLE+'"'
    if b in s:return s
    assert s.count(a)==1,(a,s.count(a))
    return s.replace(a,b,1)
