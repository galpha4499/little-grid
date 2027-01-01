# Drawn by layout.py with its own names in scope: the plain layout picture.
Q = .55; M = 330; PW, PH = int(W * Q), int(H * Q)          # picture units per map unit; key column at the right
INK = {'w': '#a9c3cf', 'v': '#4f8fb3', 'o': '#e8dcae', 'p': '#dcd6ae', 'r': '#c9d6a0', 't': '#ead9a6', 'h': '#d3c3a0', 'l': '#cdbd97', 'f': '#6f8f5e', 'g': '#b9c792', 'm': '#9a8a78', 'n': '#b9b1a6', 's': '#eef1f2', 'e': '#c9c4b8', 'k': '#a8c0a0'}
rgb = lambda h: tuple(int(h[i:i + 2], 16) for i in (1, 3, 5))
pal = np.zeros((GH, GW, 3), np.uint8)
for k_, v_ in INK.items(): pal[bio == k_] = rgb(v_)
pic = Image.new('RGB', (PW + M, PH), '#f5f1e6'); base = Image.fromarray(pal).resize((PW * 2, PH * 2), Image.NEAREST).filter(ImageFilter.GaussianBlur(5)).resize((PW, PH), Image.LANCZOS)
pic.paste(base, (0, 0)); d_ = ImageDraw.Draw(pic, 'RGBA')
FD = '/usr/share/fonts/truetype/'
def font(n, b=False, it=False):
    for f in ((['dejavu/DejaVuSans-Bold.ttf', 'liberation/LiberationSans-Bold.ttf'] if b else ['liberation/LiberationSans-Italic.ttf', 'dejavu/DejaVuSans-Oblique.ttf'] if it else []) + ['dejavu/DejaVuSans.ttf', 'liberation/LiberationSans-Regular.ttf']):
        if os.path.exists(FD + f): return ImageFont.truetype(FD + f, n)
    return ImageFont.load_default(n)
T = lambda x, y: (x * Q, y * Q)
# faint region lines
for r in range(TH):
    for c in range(TW):
        v = region[r, c]
        if v < 0: continue
        if c + 1 < TW and region[r, c + 1] not in (v, -1): d_.line([T((c + 1) * TC, r * TC), T((c + 1) * TC, (r + 1) * TC)], fill=(90, 50, 40, 105), width=1)
        if r + 1 < TH and region[r + 1, c] not in (v, -1): d_.line([T(c * TC, (r + 1) * TC), T((c + 1) * TC, (r + 1) * TC)], fill=(90, 50, 40, 105), width=1)
boxes = []
def put(txt, at, f, fill, halo='#f7f3e8', need=False, pad=1):
    """Writes a label at the first free place of those offered."""
    w = d_.textlength(txt, font=f); h = f.size
    for x, y in at:
        b = (x - pad, y - pad, x + w + pad, y + h * 1.15 + pad)
        if b[0] < 3 or b[1] < 3 or b[2] > PW - 3 or b[3] > PH - 3: continue
        if any(b[0] < q[2] and b[2] > q[0] and b[1] < q[3] and b[3] > q[1] for q in boxes): continue
        boxes.append(b); d_.text((x, y), txt, font=f, fill=fill, stroke_width=2, stroke_fill=halo); return True
    if need: print('  no room for the label', txt)
    return False
def round_(x, y, r, w, h): return [(x + r, y - h / 2), (x - r - w, y - h / 2), (x - w / 2, y + r), (x - w / 2, y - r - h), (x + r * .8, y + r * .6), (x - r - w, y + r * .6), (x + r * .8, y - h - r * .5), (x - r - w, y - h - r * .5)]
for x, y in OIL: a, b = T(x, y); d_.ellipse([a - 4, b - 4, a + 4, b + 4], fill='#2c2530', outline='#f7f3e8'); boxes.append((a - 5, b - 5, a + 5, b + 5))
for x, y in rigs: a, b = T(x, y); d_.polygon([(a, b - 6), (a + 6, b + 5), (a - 6, b + 5)], fill='#2c2530', outline='#f7f3e8'); boxes.append((a - 7, b - 7, a + 7, b + 7))
for q in sites: a, b = T(q['x'], q['y']); boxes.append((a - 7, b - 7, a + 7, b + 7))
f_c = font(13, True)
for q in sites:
    a, b = T(q['x'], q['y']); k_ = START.index(q['name']) if q['name'] in START else None
    if k_ is not None:
        col = '#1f6fc4' if k_ == 0 else '#c43a2a'; d_.ellipse([a - 12, b - 12, a + 12, b + 12], outline=col, width=3); boxes.append((a - 13, b - 13, a + 13, b + 13))
    d_.ellipse([a - 5, b - 5, a + 5, b + 5], fill='#fff', outline='#2a211c', width=2)
for n in PASS_AT:
    if n.endswith('road'): continue
    a, b = T(*px(*PASS_AT[n][::-1])); boxes.append((a - 7, b - 6, a + 7, b + 6))
for q in sites:
    a, b = T(q['x'], q['y']); w = d_.textlength(q['name'], font=f_c); put(q['name'], round_(a, b, 15 if q['name'] in START else 9, w, 15), f_c, '#2a211c', need=True)
f_r = font(15, True)
for R in regions:
    txt = R['name'].upper(); w = d_.textlength(txt, font=f_r); a, b = T(R['x'], R['y']); cand = []
    for dy in (24, -40, 40, -56, 56, 72, -72, 90, -90, 110):
        for dx in (0, -30, 30, -60, 60, 95, -95, 130, -130): cand.append((a - w / 2 + dx, b + dy))
    put(txt, cand, f_r, '#8a2f1f', need=True)
f_p = font(12, True); f_m = font(12)
for n, la, lo in MARKS: a, b = T(*px(lo, la)); d_.rectangle([a - 3, b - 3, a + 3, b + 3], fill='#2a211c'); boxes.append((a - 4, b - 4, a + 4, b + 4)); put(n, round_(a, b, 7, d_.textlength(n, font=f_m), 14), f_m, '#2a211c', need=True)
for n, hw, p in ROUTES:
    if not n or n.endswith('road'): continue
    a, b = T(*px(*PASS_AT[n][::-1]))
    d_.line([(a - 6, b - 4), (a, b + 4), (a + 6, b - 4)], fill='#4b2d86', width=3); put(n, round_(a, b, 9, d_.textlength(n, font=f_p), 14), f_p, '#4b2d86', need=True)
f_v = font(13, it=True)
for R in rivers:
    L = walk(R['pts'], 20); n = len(L); cand = []
    for k_ in sorted(range(n), key=lambda k_: abs(k_ / n - .55)):
        a, b = T(L[k_][0], L[k_][1]); cand += [(a + 8, b - 6), (a - 8 - d_.textlength(R['name'], font=f_v), b - 6), (a - 20, b + 8), (a - 20, b - 22)]
    put(R['name'], cand, f_v, '#1d5c86', need=True)
f_g = font(14, it=True)
for n, la, lo in [('Himalaya', 30.9, 79.6), ('Hindu Kush', 35.9, 69.6), ('Karakoram', 35.9, 76.3), ('Sulaiman', 30.6, 69.6), ('Kirthar', 26.9, 66.9), ('Western Ghats', 14.2, 72.6), ('Vindhya', 23.9, 78.6), ('Aravalli', 25.9, 74.6), ('Thar', 27.2, 71.6), ('Arakan Yoma', 19.4, 93.2), ('Eastern Ghats', 17.9, 82.4), ('Registan', 30.3, 64.2)]:
    w = d_.textlength(n, font=f_g); a, b = T(*px(lo, la)); put(n, [(a - w / 2 + u, b + v) for v in (0, 16, -16, 32, -32, 48, -48) for u in (0, -30, 30, -60, 60)], f_g, '#5b4a3a', need=True)
put('Arabian Sea', [T(*px(66.5, 17.5))], font(20, it=True), '#4d7488', halo='#a9c3cf'); put('Bay of Bengal', [T(*px(87.0, 14.5))], font(20, it=True), '#4d7488', halo='#a9c3cf')
# the key
kx, ky = PW + 22, 22; f_t = font(18, True); f_k = font(14); f_s = font(12)
d_.rectangle([PW, 0, PW + M, PH], fill='#f5f1e6'); d_.line([(PW, 0), (PW, PH)], fill='#8d7f6a', width=2)
d_.text((kx, ky), 'Akhand Bharat, about 711', font=f_t, fill='#2a211c'); ky += 30; d_.text((kx, ky), 'Plain layout for the large map', font=f_k, fill='#5b4a3a'); ky += 34
def row(draw, txt):
    global ky
    draw(kx + 12, ky + 9); d_.text((kx + 36, ky), txt, font=f_k, fill='#2a211c'); ky += 25
row(lambda a, b: d_.ellipse([a - 5, b - 5, a + 5, b + 5], fill='#fff', outline='#2a211c', width=2), 'Room for a city')
row(lambda a, b: d_.ellipse([a - 10, b - 10, a + 10, b + 10], outline='#1f6fc4', width=3), 'Start of the expedition')
row(lambda a, b: d_.ellipse([a - 10, b - 10, a + 10, b + 10], outline='#c43a2a', width=3), 'Start of the invaders')
row(lambda a, b: d_.rectangle([a - 3, b - 3, a + 3, b + 3], fill='#2a211c'), 'Place in the 711 campaign')
row(lambda a, b: d_.line([(a - 6, b - 4), (a, b + 4), (a + 6, b - 4)], fill='#4b2d86', width=3), 'Mountain pass')
row(lambda a, b: d_.ellipse([a - 4, b - 4, a + 4, b + 4], fill='#2c2530'), 'Oil on land')
row(lambda a, b: d_.polygon([(a, b - 6), (a + 6, b + 5), (a - 6, b + 5)], fill='#2c2530'), 'Oil at sea')
row(lambda a, b: d_.line([(a - 12, b), (a + 12, b)], fill=(90, 50, 40, 140), width=1), 'Edge of a region'); ky += 8
for k_ in 'vorgfphltkmnse':
    def sw(a, b): d_.rectangle([a - 11, b - 8, a + 11, b + 8], fill=INK[k_], outline='#8d7f6a')
    row(sw, {'o': 'river crossing'}.get(k_, BIOMES[k_]).capitalize())
ky += 12; d_.text((kx, ky), "Today's map, same scale", font=f_k, fill='#2a211c'); ky += 24
k2 = .18; d_.rectangle([kx, ky, kx + W * k2 * .5, ky + H * k2 * .5], outline='#8d7f6a', width=2); d_.rectangle([kx, ky, kx + 1400 * k2 * .5, ky + 1600 * k2 * .5], fill='#c43a2a33', outline='#c43a2a', width=2)
d_.text((kx + 8, ky + 60), "today's", font=f_s, fill='#8a2f1f'); d_.text((kx + 8, ky + 74), 'map', font=f_s, fill='#8a2f1f'); d_.text((kx + 1400 * .09 + 10, ky + 8), 'this map', font=f_s, fill='#5b4a3a')
pic.save(OUT + '/akhand-layout.png', optimize=True); print('picture', pic.size)
