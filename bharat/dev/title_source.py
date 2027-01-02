"""Attribute the campaign themes on both fresh and returning title screens."""
OLD = '<p class=ver>Inspired by the Chachnama, a thirteenth-century telling of the fall of Sindh. Geography is compressed.</p>'
ANCHOR = '<h3>Your people</h3>'
NOTE = ('<p class=title-source style="margin:8px 0;color:#f4e9d6;font-size:14px;line-height:1.4">'
        'Our portrayal of plunder and captivity draws on the <i>Chachnama</i>, '
        'a thirteenth-century Persian account of the Umayyad conquest of Sindh. '
        'Our alternate history dramatises motives and dialogue. Geography is compressed.</p>')


def apply_title_source(html):
    if html.count(NOTE + ANCHOR) == 1 and OLD not in html:
        return html
    if html.count(OLD) != 1 or html.count(ANCHOR) != 1 or 'class=title-source' in html:
        raise ValueError('Unexpected title screen markup')
    return html.replace(OLD, '').replace(ANCHOR, NOTE + ANCHOR)
