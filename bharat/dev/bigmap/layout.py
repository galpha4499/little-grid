"""Lay out the large Akhand Bharat map as plain data, plus a plain picture of it.

  python3 bharat/dev/bigmap/layout.py <folder with the source data>

Writes akhand.json and akhand-layout.png beside this file. Needs numpy and Pillow. The folder must hold
  Natural Earth 1:10m (public domain), from github.com/nvkelso/natural-earth-vector/geojson:
    ne_10m_land.geojson  ne_10m_rivers_lake_centerlines.geojson  ne_10m_geography_regions_polys.geojson
  dem/<x>_<y>.png : terrarium height tiles, zoom 6, x 42-49, y 24-31, from the AWS Open Data set
    "Terrain Tiles" (s3.amazonaws.com/elevation-tiles-prod/terrarium/6/x/y.png)
Everything drawn from a random number uses one fixed seed, so the same input gives the same map.
"""
import json, math, os, random, re, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

SRC = sys.argv[1]
OUT = os.path.dirname(os.path.abspath(__file__))
W, H, C, YK = 3200, 2800, 10, 1.3
GW, GH = W // C, H // C
LON0, LAT0, KX = 59.5, 37.5, math.cos(math.radians(22))
S = W / (39.5 * KX)                      # units per degree of latitude
px = lambda lon, lat: ((lon - LON0) * KX * S, (LAT0 - lat) * S)
lonlat = lambda x, y: (x / KX / S + LON0, LAT0 - y / S)
dist = lambda a, b, c, d: math.hypot(a - c, (b - d) * YK)
rnd = random.Random(711)
LAND, SEA, WOOD, ROCK = 0, 1, 2, 3
liberties = []

# ------------------------------------------------------------------ names
# id, name, who held it about 711, note on how sure that is
REGIONS = [
 ('sindh', 'Sindh', 'Raja Dahir, Brahmin dynasty of Aror', ''),
 ('makran', 'Makran', 'Held by the Umayyad governor; the 711 army marched through it', ''),
 ('sijistan', 'Sijistan', 'Umayyad frontier garrison at Zaranj, often at war with the Zunbils', 'not checked in a source for 711 itself'),
 ('khurasan', 'Khurasan', 'Umayyad province; Herat its near town', 'not checked in a source for 711 itself'),
 ('zabul', 'Zabulistan', 'The Zunbils, kin and by about 710 vassals of the Turk Shahis', ''),
 ('kabul', 'Kabulistan', 'Turk Shahi king Tegin Shah; Kabul his summer capital', ''),
 ('gandhara', 'Gandhara', 'Turk Shahis; Udabhandapura their winter capital', ''),
 ('kashmir', 'Kashmir', 'Karkota kings: Durlabhaka to about 712, then Chandrapida', ''),
 ('takka', 'Takka', 'Kingdom of Takka between the Indus and the Beas; capital Sakala', 'details mostly from Xuanzang, about 640'),
 ('multan', 'Multan', 'Ruled from Aror in 711; earlier a vassal of Takka', ''),
 ('gurjara', 'Gurjaradesha', 'A Gurjara king at Bhinmal', 'ruler in 711 not known'),
 ('kannauj', 'Kannauj', 'Old seat of Harsha; Yashovarman is usually dated from about 725', 'ruler in 711 not known'),
 ('saurashtra', 'Saurashtra', 'Maitrakas of Valabhi', ''),
 ('malwa', 'Avanti (Malwa)', 'Ujjayini', 'ruler in 711 not known'),
 ('dahala', 'Dahala', 'Kalachuris of Tripuri', 'early dates uncertain'),
 ('vidarbha', 'Vidarbha', 'Under the Chalukyas of Vatapi', 'local rulers uncertain'),
 ('chalukya', 'Karnata (Chalukya)', 'Vijayaditya of Vatapi, 696 to 733', ''),
 ('ganga', 'Gangavadi', 'Western Gangas; capital Talakad', ''),
 ('chera', 'Kerala (Chera)', 'Chera chiefs', 'little is known for 711'),
 ('pandya', 'Pandya', 'Kochadaiyan Ranadhiran of Madurai, about 710 to 735', ''),
 ('pallava', 'Pallava (Tondai)', 'Narasimhavarman II of Kanchi', 'reign about 700 to 728, dates vary'),
 ('vengi', 'Vengi', 'Eastern Chalukyas; Jayasimha II, 706 to 718', ''),
 ('kalinga', 'Kalinga', 'Eastern Gangas of Kalinganagara', 'ruler in 711 not checked'),
 ('odra', 'Odra', 'Shailodbhavas near Kongoda; Toshali the old seat', 'not checked in a source'),
 ('kosala', 'Dakshina Kosala', 'Panduvamshis of Shripura', 'last known king is 7th century'),
 ('magadha', 'Magadha', 'Later Guptas', 'ruler in 711 uncertain'),
 ('gauda', 'Gauda', 'No settled king between Shashanka and the Palas (about 750)', ''),
 ('samatata', 'Samatata (Vanga)', 'Khadgas; capital Karmanta', 'exact ruler in 711 uncertain'),
 ('kamarupa', 'Kamarupa', 'Kings of Pragjyotisha', 'ruler in 711 uncertain'),
 ('nepal', 'Nepal', 'Licchavis; Jayadeva II from 713, Shivadeva II before him', ''),
 ('bod', 'Bod (Tibet)', 'Tibetan empire; seat at Rasa', ''),
 ('lanka', 'Lanka', 'Manavanna of Anuradhapura, 684 to 718', ''),
 ('arakan', 'Arakan', 'Kings of Vesali', 'not checked in a source'),
 ('pyu', 'Pyu', 'Pyu city states; Sri Ksetra and Halin', ''),
 ('mon', 'Ramanna (Mon)', 'Thaton', 'its early date is disputed'),
]
# name, region, real lat, real lon, then where the map puts it when towns stand too close for the game
SITES = [
 ('Nerun', 'sindh', 25.38, 68.35), ('Aror', 'sindh', 27.65, 68.95),
 ('Tiz', 'makran', 25.35, 60.6, 25.95, 61.55), ('Armabil', 'makran', 26.2, 66.3, 26.35, 65.35),
 ('Zaranj', 'sijistan', 30.96, 61.86), ('Herat', 'khurasan', 34.35, 62.2), ('Tiginabad', 'zabul', 31.6, 65.7),
 ('Kabul', 'kabul', 34.53, 69.17, 34.5, 69.0), ('Udabhandapura', 'gandhara', 34.0, 72.43, 33.85, 71.95),
 ('Srinagara', 'kashmir', 34.09, 74.8, 34.15, 74.95), ('Sakala', 'takka', 32.5, 74.53, 32.05, 74.35), ('Multan', 'multan', 30.2, 71.47),
 ('Sthanvishvara', 'kannauj', 29.97, 76.83), ('Kannauj', 'kannauj', 27.05, 79.92), ('Prayaga', 'kannauj', 25.43, 81.88),
 ('Bhinmal', 'gurjara', 25.0, 72.25), ('Viratanagara', 'gurjara', 27.45, 76.18), ('Valabhi', 'saurashtra', 21.89, 71.87, 22.0, 71.5),
 ('Ujjayini', 'malwa', 23.18, 75.77), ('Tripuri', 'dahala', 23.15, 79.8), ('Achalapura', 'vidarbha', 21.26, 77.5),
 ('Nasika', 'chalukya', 20.0, 73.79, 19.95, 74.15), ('Tagara', 'chalukya', 18.32, 76.14), ('Vatapi', 'chalukya', 15.92, 75.68),
 ('Talakad', 'ganga', 12.18, 77.03, 12.75, 76.95), ('Mahodayapura', 'chera', 10.22, 76.2, 10.45, 76.3),
 ('Madurai', 'pandya', 9.92, 78.12, 9.75, 78.65), ('Kanchi', 'pallava', 12.84, 79.7, 12.9, 79.75),
 ('Vengi', 'vengi', 16.77, 81.1, 16.85, 80.95), ('Kalinganagara', 'kalinga', 18.6, 83.96, 18.6, 83.75), ('Toshali', 'odra', 20.2, 85.85, 20.4, 85.6),
 ('Shripura', 'kosala', 21.34, 82.18), ('Pataliputra', 'magadha', 25.6, 85.13, 25.3, 85.2), ('Karnasuvarna', 'gauda', 24.03, 88.2, 24.1, 87.9),
 ('Karmanta', 'samatata', 23.53, 91.0, 23.6, 91.35), ('Pragjyotishapura', 'kamarupa', 26.18, 91.75, 26.3, 92.1),
 ('Kailasakuta', 'nepal', 27.7, 85.32, 27.75, 85.3), ('Rasa', 'bod', 29.65, 91.1, 29.75, 91.1),
 ('Anuradhapura', 'lanka', 8.35, 80.4, 7.75, 80.75), ('Vesali', 'arakan', 20.87, 93.05, 20.9, 93.35),
 ('Halin', 'pyu', 22.47, 95.8), ('Sri Ksetra', 'pyu', 18.8, 95.28), ('Thaton', 'mon', 16.92, 97.37, 17.75, 96.75)]
# Places of the 711 campaign that stand too near a city spot to be one. Marks for the story, nothing in the engine reads them.
MARKS = [('Debal', 24.75, 67.52), ('Sehwan', 26.42, 67.86), ('Brahmanabad', 25.88, 68.78), ('Fannazbur', 26.97, 64.1)]
# The start of each side: 0 the expedition, 1 the invaders.
START = ['Nerun', 'Tiz']
# Main routes and passes kept open: name ('' = plain road), half width in cells, points lat lon
PASSES = [
 ('Khyber', 2, [(34.5, 69.0), (34.4, 70.2), (34.1, 71.1), (33.85, 71.95)]), ('Gomal', 2, [(31.6, 65.7), (32.2, 67.6), (32.1, 69.3), (31.8, 70.6), (30.2, 71.47)]),
 ('Bolan', 2, [(31.6, 65.7), (30.7, 66.6), (29.9, 67.1), (29.4, 67.8), (28.3, 68.3), (27.65, 68.95)]), ('Ghazni road', 2, [(31.6, 65.7), (32.6, 67.4), (33.6, 68.4), (34.5, 69.0)]),
 ('Baramulla', 2, [(34.15, 74.95), (34.2, 74.1), (34.0, 73.2), (33.85, 71.95)]), ('Pir Panjal', 2, [(34.15, 74.95), (33.5, 74.7), (33.0, 74.3), (32.05, 74.35)]),
 ('Zoji La', 1, [(34.15, 74.95), (34.28, 75.5), (34.5, 76.2), (34.15, 77.5)]),
 ('', 2, [(25.95, 61.55), (25.9, 63.0), (26.0, 64.3), (26.35, 65.35), (26.0, 66.8), (25.38, 68.35)]), ('Mula', 2, [(26.35, 65.35), (27.3, 66.4), (28.0, 67.4), (27.65, 68.95)]),
 ('', 2, [(25.95, 61.55), (27.5, 62.0), (29.3, 61.8), (30.96, 61.86)]), ('', 2, [(30.96, 61.86), (31.4, 64.0), (31.6, 65.7)]),
 ('', 2, [(30.96, 61.86), (32.6, 62.1), (34.35, 62.2)]), ('', 2, [(34.35, 62.2), (33.0, 63.2), (32.2, 64.6), (31.6, 65.7)]),
 ('Bhimphedi', 2, [(27.75, 85.3), (27.2, 85.1), (26.3, 85.1), (25.3, 85.2)]), ('Chumbi', 2, [(29.75, 91.1), (28.9, 89.9), (27.9, 89.1), (27.0, 88.9), (25.6, 88.6), (24.1, 87.9)]),
 ('Patkai', 2, [(26.3, 92.1), (26.9, 94.2), (27.2, 95.6), (26.4, 96.3), (24.6, 96.2), (22.47, 95.8)]), ('An', 2, [(20.9, 93.35), (19.9, 94.1), (19.4, 94.9), (18.8, 95.28)]),
 ('', 2, [(23.6, 91.35), (22.5, 91.9), (21.6, 92.4), (20.9, 93.35)]), ('', 2, [(23.6, 91.35), (24.7, 91.6), (25.15, 90.2), (25.9, 90.2), (26.3, 92.1)]),
 ('', 2, [(18.8, 95.28), (17.9, 96.3), (17.75, 96.75)]), ('', 2, [(22.47, 95.8), (20.8, 95.7), (18.8, 95.28)]),
 ('Thal Ghat', 2, [(19.95, 74.15), (19.65, 73.4), (19.5, 72.95)]), ('Kumbharli', 2, [(18.32, 76.14), (17.4, 74.2), (17.35, 73.4)]), ('Palghat', 2, [(10.45, 76.3), (10.75, 76.9), (10.9, 77.7), (9.75, 78.65)]),
 ('', 2, [(12.75, 76.95), (12.95, 75.9), (12.9, 75.0)]), ('', 2, [(22.0, 71.5), (22.6, 72.6), (23.18, 75.77)]), ('Burhanpur', 2, [(23.18, 75.77), (22.2, 76.2), (21.3, 76.3), (21.26, 77.5)]), ('', 2, [(21.3, 76.3), (20.6, 75.0), (19.95, 74.15)]),
 ('', 2, [(21.26, 77.5), (20.9, 79.5), (21.34, 82.18), (20.4, 85.6)]), ('', 2, [(20.4, 85.6), (19.5, 84.8), (18.6, 83.75), (16.85, 80.95)]), ('', 2, [(24.1, 87.9), (22.2, 87.0), (20.4, 85.6)]),
 ('', 2, [(23.18, 75.77), (24.8, 77.3), (27.05, 79.92)]), ('', 2, [(23.15, 79.8), (24.4, 80.9), (25.43, 81.88)]), ('', 2, [(25.0, 72.25), (25.1, 74.6), (23.18, 75.77)]), ('', 2, [(25.0, 72.25), (26.3, 74.6), (27.45, 76.18)]),
]
# Rivers: shown name, Natural Earth name, height (m) above which the upper course is left out, extra points at the mouth, named crossings
RIVERS = [
 ('Indus', 'Indus', 700, [], [(25.38, 68.35), (27.7, 68.87), (33.9, 72.2)]), ('Jhelum', 'Jhelum', 600, [], []), ('Chenab', 'Chenab', 200, [], []), ('Ravi', 'Ravi', 190, [], []),
 ('Beas', 'Beas', 260, [], []), ('Sutlej', 'Sutlej', 500, [], []), ('Ganga', 'Ganges', 400, [(90.3, 23.5)], [(27.05, 79.92), (25.6, 85.1)]), ('Hooghly', None, 9999, [], []),
 ('Yamuna', 'Yamuna', 400, [], [(28.6, 77.25)]), ('Ghaghara', 'Ghäghara', 300, [], []), ('Brahmaputra', 'Brahmaputra', 400, [(90.65, 22.9), (90.75, 22.3)], [(26.2, 91.7)]), ('Narmada', 'Narmada', 600, [(72.6, 21.65)], [(23.15, 79.8)]),
 ('Tapi', 'Tapi', 600, [], [(21.3, 76.2)]), ('Mahanadi', 'Mahäna Nadï', 500, [(86.75, 20.15)], []), ('Godavari', 'Godävari', 560, [(81.9, 16.1)], [(19.5, 75.4)]), ('Krishna', 'Krishna', 560, [(81.05, 15.75)], []),
 ('Kaveri', 'Cauvery', 800, [(80.1, 11.0)], [(12.2, 77.0)]), ('Irrawaddy', 'Ayeyarwady', 400, [(95.15, 15.8)], [(18.8, 95.25)]), ('Salween', 'Salween', 400, [(97.5, 16.3)], []), ('Helmand', 'Helmand', 2100, [], [(31.5, 64.35)]),
]
HOOGHLY = [(88.15, 24.45), (88.35, 23.6), (88.4, 22.9), (88.15, 22.2), (88.05, 21.5)]
# Lower ranges drawn by hand along their real crests: half width, half height, lat lon
RANGES = [
 (26, 22, [(20.6, 73.75), (19.2, 73.65), (17.6, 73.85), (16.0, 74.1), (14.6, 74.75), (13.2, 75.25), (12.2, 75.65), (11.3, 76.35)]), (34, 26, [(10.3, 77.0), (9.5, 77.25), (8.7, 77.35)]),      # Sahyadri
 (30, 22, [(33.3, 69.9), (32.2, 69.7), (31.0, 69.9), (30.1, 70.1), (29.4, 69.6), (29.2, 68.6)]), (24, 24, [(28.6, 66.9), (27.4, 67.2), (26.4, 67.15), (25.5, 67.05)]),                      # Sulaiman, Kirthar
 (30, 18, [(33.95, 69.9), (34.0, 70.7)]), (30, 22, [(35.0, 70.2), (34.65, 71.1), (34.75, 71.9)]),                                                                                       # both sides of the Khyber road
 (26, 24, [(23.0, 93.1), (21.9, 93.9), (20.6, 94.05), (19.3, 94.35), (18.2, 94.65)]),                                                                                                 # Arakan
 (30, 18, [(22.35, 75.0), (22.6, 76.8), (22.95, 78.3)]), (28, 16, [(21.6, 75.6), (21.85, 77.0), (22.1, 78.6)]), (24, 18, [(24.6, 73.3), (25.6, 73.8), (26.4, 74.5)]),                    # Vindhya, Satpura, Aravalli
 (30, 22, [(18.75, 97.5), (19.1, 97.6)]), (28, 20, [(18.3, 82.6), (19.0, 83.3)]), (26, 18, [(14.0, 79.0), (15.2, 78.9)]),                                                                                                     # Eastern Ghats
]
# Where each named pass is marked
PASS_AT = {'Khyber': (34.15, 70.95), 'Gomal': (32.1, 69.5), 'Bolan': (29.65, 67.45), 'Ghazni road': (33.0, 67.8), 'Baramulla': (34.15, 73.9), 'Pir Panjal': (33.5, 74.7), 'Zoji La': (34.28, 75.6), 'Mula': (27.9, 67.25), 'Bhimphedi': (27.1, 85.1), 'Chumbi': (27.9, 89.1), 'Patkai': (27.1, 95.7), 'An': (19.95, 94.05), 'Thal Ghat': (19.6, 73.45), 'Kumbharli': (17.4, 73.85), 'Palghat': (10.75, 76.85), 'Burhanpur': (21.4, 76.3)}
# Forest country: lat lon polygons and how thick the woods stand (least distance between two woods, units)
FORESTS = [
 (150, [(24.3, 78.5), (24.2, 84.5), (22.5, 86.5), (20.5, 84.8), (18.2, 82.8), (17.6, 80.5), (19.5, 78.8), (21.8, 77.0)]),     # central Indian forest
 (150, [(20.0, 73.2), (16.0, 73.6), (13.0, 74.6), (8.5, 76.8), (8.6, 77.6), (12.0, 76.6), (16.0, 74.8), (20.0, 74.2)]),        # Sahyadri
 (150, [(28.9, 79.0), (28.3, 81.5), (27.1, 84.5), (26.6, 89.0), (26.0, 89.0), (26.6, 84.0), (27.6, 81.0), (28.5, 78.5)]),      # Terai
 (140, [(28.3, 96.5), (27.0, 91.5), (25.0, 90.0), (22.0, 92.0), (16.0, 94.0), (16.0, 99.0), (28.3, 99.0)]),                    # eastern hills
 (150, [(9.9, 79.7), (9.9, 81.5), (5.8, 81.5), (5.8, 79.7)]),                                                                # Lanka
 (170, [(25.5, 86.0), (24.0, 85.0), (22.5, 86.0), (22.0, 88.0), (21.5, 90.5), (22.6, 91.0), (24.5, 88.5)]),                    # Bengal west and south
 (190, [(14.5, 76.0), (11.0, 76.8), (11.0, 79.0), (16.0, 79.6), (16.5, 78.5)]),                                              # southern Deccan
 (190, [(25.5, 73.2), (24.0, 73.0), (22.5, 73.4), (22.0, 76.5), (24.5, 77.5), (26.5, 76.0)]),                                  # Aravalli and west Malwa
 (200, [(21.6, 70.2), (21.6, 71.2), (21.0, 71.2), (21.0, 70.2)]),                                                            # Gir
 (210, [(33.2, 73.5), (32.3, 76.0), (30.5, 78.0), (29.9, 77.6), (31.8, 75.2), (32.8, 73.2)]),                                  # Punjab foothills
]
DESERTS = [[(29.6, 73.5), (28.6, 70.9), (26.8, 69.6), (24.9, 70.3), (24.6, 71.2), (26.0, 72.6), (28.2, 74.6)], [(31.4, 62.9), (31.0, 65.5), (29.5, 66.0), (29.2, 62.5)],
 [(32.3, 61.8), (31.9, 64.0), (30.9, 63.3), (30.9, 61.6)], [(29.2, 60.0), (29.2, 64.5), (27.6, 64.5), (27.4, 60.0)]]
MARSH = [[(24.5, 67.2), (24.5, 68.3), (23.6, 68.6), (23.6, 67.2)], [(22.6, 88.0), (22.7, 90.9), (21.5, 90.9), (21.5, 88.0)], [(17.2, 94.6), (17.2, 96.2), (15.6, 96.0), (15.6, 94.3)], [(24.5, 69.0), (24.3, 71.0), (23.6, 71.0), (23.6, 69.0)],
 [(16.9, 81.2), (16.9, 82.3), (15.7, 81.2), (15.7, 80.6)], [(20.6, 86.1), (20.6, 86.9), (19.9, 86.4), (19.9, 85.9)]]
# Oil patches near real fields where there is one, elsewhere for play. lat lon
OILS = [(24.75, 68.9), (26.1, 68.95), (26.75, 61.9), (26.9, 65.4), (28.5, 69.2), (31.9, 62.3), (33.3, 72.6), (31.9, 73.2), (30.9, 70.9), (25.9, 71.5), (22.9, 72.7), (22.5, 75.2),
 (28.3, 78.2), (26.0, 80.5), (26.3, 84.0), (23.6, 87.0), (24.4, 91.9), (27.2, 94.6), (20.4, 94.9), (21.9, 95.1), (17.6, 96.4), (16.5, 80.3), (10.9, 79.3), (12.0, 78.5), (16.9, 76.6),
 (20.6, 76.6), (22.0, 81.0), (19.6, 84.6), (8.7, 80.95), (33.7, 62.9), (31.0, 66.4), (30.3, 90.4), (9.3, 76.75), (19.3, 75.0), (34.9, 69.6), (34.35, 74.3), (27.6, 86.0), (21.5, 92.5)]
RIGS = [(24.3, 61.8), (23.9, 65.5), (22.6, 67.6), (19.4, 71.4), (15.3, 72.6), (9.0, 75.0), (10.3, 80.9), (15.8, 82.3), (20.3, 88.3), (14.8, 95.3)]

# ------------------------------------------------------------------ raster helpers
yy, xx = np.mgrid[0:GH, 0:GW]
CX, CY = xx * C + 5, yy * C + 5
def poly_mask(pts, k=4):
    im = Image.new('L', (GW * k, GH * k)); ImageDraw.Draw(im).polygon([(x / C * k, y / C * k) for x, y in pts], fill=255)
    return np.asarray(im.resize((GW, GH), Image.BOX)) > 127
LL = lambda L: [px(lon, lat) for lat, lon in L]
ell = lambda x, y, rx, ry: ((CX - x) / rx) ** 2 + ((CY - y) / ry) ** 2 <= 1
def blur(a, r):
    a = a.astype(np.float32)
    for ax in (0, 1):
        p = np.pad(a, [(r + 1, r) if i == ax else (0, 0) for i in (0, 1)], mode='edge'); c = np.cumsum(p, axis=ax, dtype=np.float64)
        n = 2 * r + 1; a = (np.take(c, range(n, c.shape[ax]), axis=ax) - np.take(c, range(0, c.shape[ax] - n), axis=ax)) / n
    return a
def label(mask):
    """4-connected parts of a mask: list of cell lists, and the label of every cell."""
    lab = np.full(mask.shape, -1, int); parts = []
    for r, c in zip(*np.nonzero(mask)):
        if lab[r, c] >= 0: continue
        n = len(parts); lab[r, c] = n; L = [(r, c)]
        for a, b in L:
            for u, v in ((a + 1, b), (a - 1, b), (a, b + 1), (a, b - 1)):
                if 0 <= u < GH and 0 <= v < GW and mask[u, v] and lab[u, v] < 0: lab[u, v] = n; L.append((u, v))
        parts.append(L)
    return parts, lab
def walk(pts, step=3.0):
    """Points every few units along a line, with the length so far."""
    out = [(pts[0][0], pts[0][1], 0.0)]; s = 0.0
    for (a, b), (c, d) in zip(pts, pts[1:]):
        m = math.hypot(c - a, d - b); n = max(1, int(m / step))
        for i in range(1, n + 1): out.append((a + (c - a) * i / n, b + (d - b) * i / n, s + m * i / n))
        s += m
    return out

# ------------------------------------------------------------------ sea and land
print('land')
land = np.zeros((GH, GW), bool)
K = 4; im = Image.new('L', (GW * K, GH * K)); dr = ImageDraw.Draw(im)
def stretch(lon, lat):
    # Lanka is drawn a quarter larger about its middle and a little further south-east, so that a city and its farms fit.
    if 79.4 < lon < 82.1 and 5.7 < lat < 9.95 and not (lon < 79.95 and lat > 9.05): return 80.95 + (lon - 80.7) * 1.25, 7.6 + (lat - 7.7) * 1.1
    return lon, lat
for f in json.load(open(SRC + '/ne_10m_land.geojson'))['features']:
    g = f['geometry']
    for poly in ([g['coordinates']] if g['type'] == 'Polygon' else g['coordinates']):
        for i, ring in enumerate(poly):
            a = np.array([p[:2] for p in ring])
            if a[:, 0].max() < 57 or a[:, 0].min() > 101 or a[:, 1].max() < 3 or a[:, 1].min() > 40: continue
            dr.polygon([(u / C * K, v / C * K) for u, v in (px(*stretch(*p)) for p in a)], fill=0 if i else 255)
land = np.asarray(im.resize((GW, GH), Image.BOX)) > 127
liberties.append('Lanka is drawn 25% wider and 10% taller, moved a little south-east, so a city and its farms fit and the strait stays open.')
# Kerala: the coast is pushed out a little to leave a lowland between the sea and the Ghats.
land |= poly_mask(LL([(12.0, 75.0), (11.0, 75.35), (9.9, 75.85), (8.7, 76.3), (8.3, 76.9), (9.0, 76.9), (12.0, 75.6)]))
liberties.append('The Kerala coast is pushed out by up to about 40 units, so the lowland under the Ghats holds a city.')
land[(CX > px(94.5, 0)[0]) & (CY > px(0, 7.5)[1])] = False      # northern Sumatra
land[(CX < px(60.3, 0)[0]) & (CY > px(0, 24.6)[1])] = False   # a corner of Arabia
land[(CX > px(97.9, 0)[0]) & (CY > px(0, 10.5)[1])] = False
parts, lab = label(land)
for L in parts:
    if len(L) < 9: 
        for r, c in L: land[r, c] = False
parts, lab = label(~land)
for L in parts:
    if len(L) < 60:
        for r, c in L: land[r, c] = True
liberties.append('Islands smaller than about 30 by 30 units, inland lakes and the tip of Sumatra are left out.')

# ------------------------------------------------------------------ height
print('height')
Z = 6; big = np.zeros((8 * 256, 8 * 256), np.float32)
for tx in range(42, 50):
    for ty in range(24, 32):
        a = np.asarray(Image.open(f'{SRC}/dem/{tx}_{ty}.png').convert('RGB')).astype(np.float32)
        big[(ty - 24) * 256:(ty - 23) * 256, (tx - 42) * 256:(tx - 41) * 256] = a[..., 0] * 256 + a[..., 1] + a[..., 2] / 256 - 32768
def heights(k):
    """Height at k samples a cell each way."""
    u = (np.arange(GW * k) + .5) * C / k / KX / S + LON0; v = LAT0 - (np.arange(GH * k) + .5) * C / k / S
    X = (u + 180) / 360 * 2 ** Z * 256 - 42 * 256; r = np.radians(v); Y = (1 - np.log(np.tan(r) + 1 / np.cos(r)) / math.pi) / 2 * 2 ** Z * 256 - 24 * 256
    return big[np.clip(Y, 0, 2047).astype(int)][:, np.clip(X, 0, 2047).astype(int)]
fine = heights(4); elev = fine.reshape(GH, 4, GW, 4).mean((1, 3)); low = fine.reshape(GH, 4, GW, 4).min((1, 3)); high = fine.reshape(GH, 4, GW, 4).max((1, 3))
elev = np.where(land, np.maximum(elev, 1), -50)
relief = blur(high - low, 1)                      # metres of rise and fall inside about 30 units

# ------------------------------------------------------------------ mountains
print('mountains')
lat_ = LAT0 - CY / S; lon_ = CX / KX / S + LON0
need_ = np.full((GH, GW), 620.0)                   # how rough ground must be before it blocks the way
need_[lat_ < 24.8] = 330; need_[(lon_ > 91) & (lat_ < 28)] = 480; need_[(lon_ < 71) & (lat_ < 31)] = 420
rock = (relief > need_) | (elev > 4700) | (elev > 3300) & (relief > 380)
rock = blur(rock, 2) > .5
for w_, h_, p in RANGES:                           # the lower ranges are too narrow for the height test, so they are drawn by hand
    for x, y, d in walk(LL(p), 20): rock |= ell(x + 12 * math.sin(d / 70), y, w_, h_)
rock &= land
parts, lab = label(rock)
for L in parts:
    if len(L) < 14:
        for r, c in L: rock[r, c] = False
parts, lab = label(land & ~rock)                   # pockets nobody could reach
for L in parts:
    if len(L) < 45:
        for r, c in L: rock[r, c] = True
g = np.where(land, LAND, SEA).astype(np.uint8); g[rock] = ROCK

# ------------------------------------------------------------------ city spots
sites = []; where = {}; true = {}
for q in SITES:
    name, reg, la, lo = q[:4]; pla, plo = q[4:] if len(q) > 4 else (la, lo); x, y = px(plo, pla); x, y = round(x), round(y)
    sites.append({'x': x, 'y': y, 'name': name, 'region': reg}); where[name] = (x, y)
    a, b = px(lo, la); d = math.hypot(a - x, b - y)
    true[name] = (a, b)
# ------------------------------------------------------------------ passes, valleys, clearings
def carve(pts, hw):
    for x, y, _ in walk(pts, 4):
        m = (abs(CX - x) <= hw * C + 2) & (abs(CY - y) <= hw * C + 2) & (g > 1); g[m] = LAND
VALLEY = {'Srinagara': (185, 105), 'Kailasakuta': (165, 95), 'Kabul': (165, 105), 'Rasa': (230, 100), 'Udabhandapura': (170, 110), 'Pragjyotishapura': (190, 85), 'Armabil': (160, 100), 'Tiz': (150, 110), 'Mahodayapura': (72, 100), 'Madurai': (92, 74), 'Thaton': (98, 72), 'Anuradhapura': (120, 88), 'Vesali': (130, 110)}
for s in sites:
    a, b = VALLEY.get(s['name'], (135, 92)); g[ell(s['x'], s['y'], a, b) & (g > 1)] = LAND
for n in ('Srinagara', 'Kailasakuta', 'Kabul', 'Rasa'): liberties.append(f'The valley of {n} is widened to about {VALLEY[n][0] * 2} by {VALLEY[n][1] * 2} units, so a city fits.')
ROUTES = [(n, hw, LL(p)) for n, hw, p in PASSES]
for n, hw, p in ROUTES: carve(p, hw)
liberties.append('Passes and roads are about 40 to 50 units wide, far wider than the real ones, so an army can use them.')

# ------------------------------------------------------------------ rivers
print('rivers')
RAW = {}
for f in json.load(open(SRC + '/ne_10m_rivers_lake_centerlines.geojson'))['features']:
    if f['geometry']: 
        q = f['geometry']; RAW.setdefault(f['properties'].get('name'), []).extend([[p[:2] for p in l] for l in ([q['coordinates']] if q['type'] == 'LineString' else q['coordinates'])])
def main_line(L):
    """Joins the pieces of a river from its longest one outwards."""
    L = sorted(L, key=len, reverse=True); ch = L.pop(0)
    far = lambda p, q: math.hypot(p[0] - q[0], p[1] - q[1])
    while True:
        best = None
        for l in L:
            for m in (l, l[::-1]):
                for end in (0, 1):
                    gapd = far(ch[-1], m[0]) if end else far(m[-1], ch[0]); tip = m[-1] if end else m[0]
                    if gapd < .35 and min(far(tip, p) for p in ch[::5] + [ch[0], ch[-1]]) > .12 and (not best or len(m) > len(best[0])): best = (m, end, l)
        if not best: return ch
        ch = ch + best[0] if best[1] else best[0] + ch; L.remove(best[2])
def height_at(lon, lat):
    x, y = px(lon, lat); return elev[min(GH - 1, max(0, int(y / C))), min(GW - 1, max(0, int(x / C)))]
river = np.zeros((GH, GW), np.int16); rivers = []
for i, (name, raw, top, mouth, named) in enumerate(RIVERS):
    ch = main_line(RAW[raw]) if raw else HOOGHLY
    if name == 'Irrawaddy': ch = ch + [(95.5, 17.0)] if ch[-1][1] < ch[0][1] else ch[::-1] + [(95.5, 17.0)]
    if height_at(*ch[0]) < height_at(*ch[-1]): ch = ch[::-1]
    k = next((j for j, p in enumerate(ch) if height_at(*p) < top), 0); ch = ch[k:] + [p for p in mouth]
    P = [px(*p) for p in ch]; P = [p for p in P if -20 < p[0] < W + 20 and -20 < p[1] < H + 20]
    Q = []                                         # smooth out bends smaller than the river itself
    L = walk(P, 4)
    for j in range(0, len(L), 7): a = L[max(0, j - 5):j + 6]; Q.append((sum(p[0] for p in a) / len(a), sum(p[1] for p in a) / len(a)))
    if Q[-1] != P[-1]: Q.append(P[-1])
    cells = []; 
    for x, y, s in walk(Q, 2):
        r, c = int(y / C), int(x / C)
        if not (0 <= r < GH - 1 and 0 <= c < GW - 1): continue
        if cells and cells[-1][:2] == (r, c): continue
        if cells and cells[-1][0] != r and cells[-1][1] != c: cells.append((cells[-1][0], c, s))
        cells.append((r, c, s))
    for r, c, s in cells: river[r:r + 2, c:c + 2] = i + 1
    rivers.append({'name': name, 'pts': Q, 'cells': cells, 'width': 20, 'fords': [], 'want': [px(lo, la) for la, lo in named]})
# A city never stands in a river: its own footprint is kept dry by moving the spot sideways.
def free(x, y, me):
    near = (abs(CX - x) < 56) & (abs(CY - y) < 42)
    return not (river[near] > 0).any() and not (g[near] == SEA).any() and x > 130 and y > 110 and x < W - 130 and y < H - 110 and all(o is me or dist(o['x'], o['y'], x, y) >= 236 for o in sites)
for s in sites:
    if free(s['x'], s['y'], s): continue
    best = None
    for dx in range(-200, 201, 10):
        for dy in range(-170, 171, 10):
            x, y = s['x'] + dx, s['y'] + dy
            if free(x, y, s) and (best is None or dx * dx + dy * dy < best[0]): best = (dx * dx + dy * dy, x, y)
    if not best: print('  NO ROOM for', s['name']); continue
    s['x'], s['y'] = best[1], best[2]; where[s['name']] = (s['x'], s['y'])
    a, b = VALLEY.get(s['name'], (125, 88)); g[ell(s['x'], s['y'], a * .85, b * .85) & (g > 1)] = LAND
for s in sites:
    d = math.hypot(s['x'] - true[s['name']][0], s['y'] - true[s['name']][1])
    if d > 25: liberties.append(f"{s['name']} stands {round(d)} units (about {round(d / S * 111)} km) from its true place, for room between cities, rivers and the coast.")
liberties.append('Chenab, Ravi, Beas and other rivers begin lower down than in truth, so towns near the hills have room.')
# Every route ends at the city itself, wherever that now stands.
for n, hw, p in ROUTES:
    for e in (0, -1):
        o = min(sites, key=lambda s: math.hypot(s['x'] - p[e][0], s['y'] - p[e][1]))
        if math.hypot(o['x'] - p[e][0], o['y'] - p[e][1]) < 175: p[e] = (o['x'], o['y'])
    carve(p, hw)
g[(river > 0)] = np.where(g[river > 0] == SEA, SEA, SEA)
# Fords: where a road meets a river, at named crossings, and never more than about 260 units apart.
for i, R in enumerate(rivers):
    cells = R['cells']; want = list(R['want'])
    for n, hw, p in ROUTES:
        for x, y, _ in walk(p, 5):
            r, c = int(y / C), int(x / C)
            if 0 <= r < GH and 0 <= c < GW and river[r, c] == i + 1: want.append((x, y))
    at = []
    def ford(s):
        if all(abs(s - q) > 70 for q in at): at.append(s)
    for x, y in want:
        q = min(cells, key=lambda q: math.hypot(q[1] * C + C - x, q[0] * C + C - y))
        if math.hypot(q[1] * C + C - x, q[0] * C + C - y) < 90: ford(q[2])
    # both banks must be open ground, or the ford leads nowhere
    def good(q): 
        r, c = q[0], q[1]; a = g[max(0, r - 4):r + 6, max(0, c - 4):c + 6]; return 0 < r - 4 and r + 6 < GH and c > 4 and c + 6 < GW and (a == ROCK).mean() < .05 and ((a == SEA) & (river[max(0, r - 4):r + 6, max(0, c - 4):c + 6] == 0)).sum() == 0 and len(np.unique(river[max(0, r - 4):r + 6, max(0, c - 4):c + 6])) <= 2
    last = 0; G = [q for q in cells if good(q)]
    for q in G:
        prev = max([a for a in at if a <= q[2]], default=G[0][2] - 130); nxt = min([a for a in at if a > q[2]], default=1e9)
        if q[2] - prev > 250 and nxt - q[2] > 90: ford(q[2])
    R['at'] = sorted(at)
fordm = np.zeros((GH, GW), bool)
for i, R in enumerate(rivers):
    for s in R['at']:
        near = [q for q in R['cells'] if abs(q[2] - s) <= 21]
        for r, c, _ in near: fordm[r:r + 2, c:c + 2] |= river[r:r + 2, c:c + 2] == i + 1
        q = min(near, key=lambda q: abs(q[2] - s)); R['fords'].append([q[1] * C + C, q[0] * C + C])
g[fordm] = LAND
for x, y in [f for R in rivers for f in R['fords']]: g[(abs(CX - x) < 36) & (abs(CY - y) < 36) & (g > 1)] = LAND

# ------------------------------------------------------------------ woods and hills as separate blobs
print('woods and hills')
keep = np.zeros((GH, GW), bool)                    # ground that must stay open
for n, hw, p in ROUTES:
    for x, y, _ in walk(p, 6): keep |= (abs(CX - x) <= hw * C + 3) & (abs(CY - y) <= hw * C + 3)
for R in rivers:
    for x, y in R['fords']: keep |= (abs(CX - x) < 38) & (abs(CY - y) < 38)
for s in sites: keep |= ell(s['x'], s['y'], 112, 78)
OIL = []
def open_spot(x, y, r=60, need=lambda x, y: True):
    """Nearest open ground for an oil patch."""
    for d in range(0, r * 2, 8):
        for k in range(max(1, d // 3)):
            a = x + math.cos(k * math.tau / max(1, d // 3)) * d; b = y + math.sin(k * math.tau / max(1, d // 3)) * d * .8
            if not (60 < a < W - 60 and 60 < b < H - 60): continue
            m = (abs(CX - a) < 32) & (abs(CY - b) < 24)
            if (g[m] == LAND).all() and all(dist(a, b, s['x'], s['y']) > 88 for s in sites) and all(dist(a, b, u, v) > 90 for u, v in OIL): return round(a), round(b)
for s in sites:                                    # first each start's own patch, then the list
    if s['name'] in START:
        for k in range(24):
            q = open_spot(s['x'] + math.cos(k * 2.4) * 120, s['y'] + math.sin(k * 2.4) * 92, 24)
            if q and dist(*q, s['x'], s['y']) < 190: OIL.append(q); break
for la, lo in OILS:
    q = open_spot(*px(lo, la))
    if q: OIL.append(q)
    else: print('  no oil at', la, lo)
for x, y in OIL: keep |= (abs(CX - x) < 42) & (abs(CY - y) < 34)
woods, hills = [], []
def blob(kind, L, x, y, rx, ry, clear=0, full=.72):
    e = 12 + clear; q = np.s_[max(0, int((y - ry * 1.2 - e) / C)):int((y + ry * 1.2 + e) / C) + 1, max(0, int((x - rx * 1.2 - e) / C)):int((x + rx * 1.2 + e) / C) + 1]
    X, Y, G_, K_ = CX[q] - x, CY[q] - y, g[q], keep[q]; m = (X / rx) ** 2 + (Y / ry) ** 2 <= 1; ok = (G_ == LAND) & ~K_
    # a river bank or a road may clip the edge of a wood, but not cut it in two
    if m.sum() < 12 or ok[m].mean() < full or not ok[(X / rx) ** 2 + (Y / ry) ** 2 <= .2].all(): return False
    if clear and (G_[(X / (rx + clear)) ** 2 + (Y / (ry + clear)) ** 2 <= 1] > 1).any(): return False
    w = 1 + .10 * np.sin(np.arctan2(Y, X) * 3 + x) + .06 * np.sin(np.arctan2(Y, X) * 5 + y)
    G_[(((X / rx) ** 2 + (Y / ry) ** 2) <= w) & ok] = kind; L.append([round(x), round(y), round(rx), round(ry)]); return True
def hold(s, kind):
    """Keeps the ground of a city's camp or mine free of everything laid later."""
    q = spots_ok(s, kind, 24, 18)
    if q: keep[(abs(CX - q[0]) < 32) & (abs(CY - q[1]) < 25)] = True
    return bool(q)
def spots_ok(s, kind, hx, hy):
    """True if a camp (wood) or mine (hill) could stand by this city, by the same test the game uses."""
    for r in range(70, 160, 10):
        for k in range(36):
            x = s['x'] + math.cos(k * math.tau / 36) * r; y = s['y'] + math.sin(k * math.tau / 36) * r / YK
            if not (hx + 4 < x < W - hx - 4 and hy + 16 < y < H - hy - 8): continue
            n = sum(g[min(GH - 1, max(0, int((y + math.sin(i * math.tau / 20) * q * .75) / C))), min(GW - 1, max(0, int((x + math.cos(i * math.tau / 20) * q) / C)))] == kind for i in range(20) for q in (22, 32, 42))
            if n <= 6: continue
            a = g[int((y - hy) / C):int((y + hy) / C) + 1, int((x - hx) / C):int((x + hx) / C) + 1]
            if (a == LAND).all(): return x, y
    return None
# each city its own wood and hill first
for s in sites:
    for kind, L in ((WOOD, woods), (ROCK, hills)):
        if hold(s, kind): continue
        done = False
        for size, full in ((1, .72), (.85, .72), (.7, .72), (.6, .72), (.5, .72), (.7, .5), (.5, .5), (.42, .5)):
            for d in (190, 205, 175, 220, 160, 148, 136):
                for k in range(32):
                    t = k * 2.4 + s['x'] * .01; x = s['x'] + math.cos(t) * d; y = s['y'] + math.sin(t) * d / YK
                    if 20 < x < W - 20 and 30 < y < H - 30:
                        sv = g.copy(); n = len(L); had = [q for q in (WOOD, ROCK) if q != kind and spots_ok(s, q, 24, 18)]
                        if blob(kind, L, x, y, 66 * size, 40 * size, 0, full):
                            if spots_ok(s, kind, 24, 18) and all(spots_ok(s, q, 24, 18) for q in had): done = True; break
                            g[:] = sv; del L[n:]
                if done: break
            if done: break
        hold(s, kind)
        if not done: print('  no', 'wood' if kind == WOOD else 'hill', 'fits by', s['name'])
for s in sites:
    for kind in (WOOD, ROCK): hold(s, kind)
# forest country
for gap_, poly in FORESTS:
    m = poly_mask(LL(poly)) & (g == LAND); idx = np.argwhere(m); rnd.shuffle(L := [tuple(q) for q in idx])
    for r, c in L:
        x, y = c * C + 5, r * C + 5
        if any(dist(x, y, a, b) < gap_ for a, b, _, _ in woods): continue
        rx = rnd.uniform(46, 84); blob(WOOD, woods, x, y, rx, rx * rnd.uniform(.55, .68), 14)
# lone outcrops and groves on the empty plains, so a city founded anywhere has something near
for kind, L, gap_, size in ((ROCK, hills, 330, (40, 58)), (WOOD, woods, 300, (44, 62))):
    idx = [tuple(q) for q in np.argwhere(g == LAND)]; rnd.shuffle(idx)
    for r, c in idx[:9000]:
        x, y = c * C + 5, r * C + 5
        if not (60 < x < W - 60 and 60 < y < H - 60): continue
        if (g[ell(x, y, gap_ * .62, gap_ * .48)] == kind).any(): continue
        rx = rnd.uniform(*size) * (.85 if x < px(67, 0)[0] else 1); blob(kind, L, x, y, rx, rx * .62, 30)
# centres for the great ranges, so workers and mines know where the rock is
own = np.zeros((GH, GW), bool)
for a, b, c, d in hills: own |= ell(a, b, c * 1.12, d * 1.12)
mass = (g == ROCK) & ~own; lone = len(hills)
edge = mass & (blur(g == LAND, 4) > .04); idx = [tuple(q) for q in np.argwhere(edge)]; rnd.shuffle(idx)
for r, c in idx:
    x, y = c * C + 5, r * C + 5
    if any(dist(x, y, a, b) < 95 for a, b, _, _ in hills[lone:]): continue
    hills.append([x, y, 55, 33])

# ------------------------------------------------------------------ open ground nobody can reach becomes rock or forest
def reach(x, y):
    m = g == LAND; seen = np.zeros_like(m); q = [(int(y / C), int(x / C))]; seen[q[0]] = True
    for a, b in q:
        for u, v in ((a + 1, b), (a - 1, b), (a, b + 1), (a, b - 1)):
            if 0 <= u < GH and 0 <= v < GW and m[u, v] and not seen[u, v]: seen[u, v] = True; q.append((u, v))
    return seen
start = [list(where[n]) for n in START]
main = reach(*start[0])
parts, lab = label((g == LAND) & ~main)
islands = 0
for L in parts:
    sea = any(g[u, v] == SEA and river[u, v] == 0 for a, b in L for u, v in ((a + 1, b), (a - 1, b), (a, b + 1), (a, b - 1)) if 0 <= u < GH and 0 <= v < GW)
    if sea: islands += 1; continue
    if not any(lab[int(s['y'] / C), int(s['x'] / C)] == lab[L[0]] for s in sites):
        for r, c in L: g[r, c] = ROCK if elev[r, c] > 500 else WOOD
main = reach(*start[0])

# ------------------------------------------------------------------ regions
TC = 20; TW, TH = W // TC, H // TC; rid = [r[0] for r in REGIONS]
region = np.full((TH, TW), -1, int)
for r in range(TH):
    for c in range(TW):
        if (g[r * 2:r * 2 + 2, c * 2:c * 2 + 2] != SEA).any() and land[r * 2:r * 2 + 2, c * 2:c * 2 + 2].any():
            o = min(sites, key=lambda s: dist(s['x'], s['y'], c * TC + 10, r * TC + 10)); region[r, c] = rid.index(o['region'])
regions = []
for k, (i, n, who, sure) in enumerate(REGIONS):
    m = np.argwhere(region == k); mine = [s for s in sites if s['region'] == i]
    regions.append({'id': i, 'name': n, 'about711': who, 'unsure': sure, 'x': round(sum(s['x'] for s in mine) / len(mine)), 'y': round(sum(s['y'] for s in mine) / len(mine))})

# ------------------------------------------------------------------ the look of the land, for the artist
BIOMES = {'w': 'sea', 'v': 'river', 'o': 'ford', 'p': 'plain', 'r': 'green river plain', 't': 'sand desert', 'h': 'dry upland', 'l': 'Deccan plateau, dark soil', 'f': 'forest', 'g': 'wooded country between the forests', 'm': 'mountain or outcrop', 'n': 'bare highland, no way through', 's': 'snow peaks', 'e': 'cold high plain', 'k': 'marsh and delta'}
bio = np.full((GH, GW), 'p')
bio[(lat_ < 21.5) & (elev > 230) & (lon_ < 84)] = 'l'
bio[(lon_ < 71.5) & (elev > 250)] = 'h'; bio[(lon_ < 67.3) & land] = 'h'
nr = blur(river > 0, 6) > .03
bio[nr & (elev < 420)] = 'r'; bio[(lat_ > 23) & (lon_ > 76.5) & (lon_ < 91.5) & (elev < 160)] = 'r'
for gap_, p in FORESTS: bio[poly_mask(LL(p)) & (elev < 2600)] = 'g'
for p in DESERTS: bio[poly_mask(LL(p)) & ~nr] = 't'
for p in MARSH: bio[poly_mask(LL(p)) & (elev < 60)] = 'k'
bio[(elev > 3100) & (lat_ > 27)] = 'e'
bio[g == WOOD] = 'f'; bio[g == ROCK] = 'm'; bio[(g == ROCK) & (elev > 3600)] = 'n'; bio[(g == ROCK) & (elev > 5250)] = 's'
bio[g == SEA] = 'w'; bio[(g == SEA) & (river > 0) & land] = 'v'; bio[fordm] = 'o'

# ------------------------------------------------------------------ write
def rle(flat):
    out = []; i = 0; flat = list(flat)
    while i < len(flat):
        j = i
        while j < len(flat) and flat[j] == flat[i]: j += 1
        out.append(flat[i] + (str(j - i) if j - i > 1 else '')); i = j
    return ''.join(out)
code = [chr(65 + k) if k < 26 else chr(71 + k) for k in range(len(REGIONS))]     # A to Z, then a onwards
def rig(x, y):
    for d in range(0, 160, 10):
        for k in range(max(1, d // 4)):
            a = x + math.cos(k * math.tau / max(1, d // 4)) * d; b = y + math.sin(k * math.tau / max(1, d // 4)) * d
            if 60 < a < W - 60 and 60 < b < H - 60 and (g[(abs(CX - a) < 45) & (abs(CY - b) < 40)] == SEA).all(): return [round(a), round(b)]
rigs = [q for q in (rig(*px(lo, la)) for la, lo in RIGS) if q]
ids = {n: k for k, (n, _, _, _) in enumerate(REGIONS)}
SOURCES = ['Natural Earth 1:10m land and rivers, public domain (github.com/nvkelso/natural-earth-vector)', 'Terrain Tiles on AWS Open Data, zoom 6 (terrarium height tiles; credit Mapzen and its listed sources, such as SRTM, GMTED2010 and ETOPO1)',
 'Wikipedia: Arab conquest of Sindh; Turk Shahis; Karkota dynasty; Taank Kingdom; Dakshina Kosala; Samatata; Jayadeva II; Manavanna of Anuradhapura; Bhinmal; King of India (ruler list: Vijayaditya, Jayasimha II, Kochadaiyan); List of political entities in the 8th century (Maitraka, Pallava, Western Ganga, Tibet, Pyu, Thaton)',
 'INFLIBNET e-book, Major dynasties of north India 647-1200 (Bengal without a settled king before about 750)', 'Town positions: general knowledge of the modern sites, not each checked. Regions with a note under "unsure" need a historian\'s eye.']
text = rle(np.array(list('abcd'))[g].ravel())
json.dump({'W': W, 'H': H, 'C': C, 'TC': TC, 'projection': {'lon0': LON0, 'lat0': LAT0, 'unitsPerDegLon': round(KX * S, 3), 'unitsPerDegLat': round(S, 3)}, 'ground': text, 'biomes': BIOMES, 'biome': rle(bio.ravel()),
 'regionCodes': {code[k]: REGIONS[k][0] for k in range(len(REGIONS))}, 'region': rle([code[v] if v >= 0 else '.' for v in region.ravel()]), 'regions': regions, 'starts': start, 'sites': sites,
 'marks': [{'name': n, 'x': round(px(lo, la)[0]), 'y': round(px(lo, la)[1])} for n, la, lo in MARKS], 'passes': [{'name': n, 'at': [round(v) for v in px(*PASS_AT[n][::-1])] if n else None, 'pts': [[round(a), round(b)] for a, b in p]} for n, hw, p in ROUTES],
 'woods': woods, 'hills': hills, 'oils': [list(q) for q in OIL], 'rigs': rigs, 'rivers': [{'name': R['name'], 'width': R['width'], 'pts': [[round(a), round(b)] for a, b in R['pts']], 'fords': R['fords']} for R in rivers],
 'liberties': liberties, 'sources': SOURCES}, open(OUT + '/akhand.json', 'w'), ensure_ascii=False, separators=(',', ':'), default=lambda v: v.item())

# ------------------------------------------------------------------ checks
print('checks')
back = [(a, int(n or 1)) for a, n in re.findall(r'([a-d])(\d*)', text)]; assert sum(n for _, n in back) == GW * GH
L_ = (g != SEA).sum(); print('  cells', GW * GH, 'land', L_, 'share', {k: round(float((g == v).sum() / GW / GH), 3) for k, v in (('open', 0), ('water', 1), ('wood', 2), ('rock', 3))})
worst = []; cut = []
for s in sites:
    m = np.hypot(CX - s['x'], (CY - s['y']) * YK) <= 165; share = float((g[m] == LAND).mean()); foot = (abs(CX - s['x']) <= 50) & (abs(CY - s['y']) <= 34)
    w, h_ = spots_ok(s, WOOD, 24, 18), spots_ok(s, ROCK, 24, 18); oil = min(dist(s['x'], s['y'], *o) for o in OIL); ok = bool(main[int(s['y'] / C), int(s['x'] / C)])
    worst.append((share, s['name'])); 
    if not ok: cut.append(s['name'])
    if share < .45 or not (g[foot] == LAND).all() or not w or not h_: print('  LOOK', s['name'], round(share, 2), 'foot clear', bool((g[foot] == LAND).all()), 'wood', w, 'hill', h_)
    s['oil'] = oil
near = min((dist(a['x'], a['y'], b['x'], b['y']), a['name'], b['name']) for i, a in enumerate(sites) for b in sites[:i])
print('  sites', len(sites), 'closest pair', near, 'least open land', sorted(worst)[:5]); print('  not joined by land to', START[0], ':', cut)
print('  oil within 190 of', sum(s['oil'] <= 190 for s in sites), 'sites; starts', [round(s['oil']) for s in sites if s['name'] in START]); print('  regions', len(regions), 'woods', len(woods), 'hills', len(hills), '(', lone, 'of them lone )', 'oils', len(OIL), 'rigs', len(rigs), 'fords', sum(len(R['fords']) for R in rivers))
print('  json', os.path.getsize(OUT + '/akhand.json'), 'ground string', len(text), 'starts apart', round(dist(*start[0], *start[1])))

# ------------------------------------------------------------------ the picture
exec(open(OUT + '/layout_picture.py').read()) if os.path.exists(OUT + '/layout_picture.py') else None
