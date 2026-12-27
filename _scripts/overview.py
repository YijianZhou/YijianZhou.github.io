"""Generate the homepage schematic. All traces and event locations are illustrative."""
from math import exp, sin
from pathlib import Path
from random import Random

rng = Random(24)
ink, blue, warm = '#263f54', '#1876ac', '#c45427'
svg = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 500 144" width="500" height="144" font-family="Arial, sans-serif">',
       '<title>From seismic waveforms to fault slip (schematic)</title>']


def path(d, color=ink, width=1.3):
    svg.append(f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{width}" stroke-linejoin="round"/>')


def label(x, y, text, color=ink, size=15):
    svg.append(f'<text x="{x}" y="{y}" font-weight="bold" font-size="{size}" text-anchor="middle" fill="{color}">{text}</text>')


for x, name in [(70, 'Waveforms'), (250, 'Seismicity'), (430, 'Fault slip')]:
    label(x, 137, name)
for x in (150, 330):
    path(f'M{x} 63h20m-7 -6l7 6 -7 6', '#7892a3', 2)

# P and S arrivals on three synthetic station records.
for i in range(3):
    y, p, s = 32 + 33*i, 26 + 6*i, 65 + 11*i
    points = []
    for j in range(320):
        x = 4 + j*.41
        amplitude = .6
        for onset, peak in [(p, 10), (s, 17)]:
            if x >= onset:
                amplitude += peak * exp((onset-x)/16)
        value = amplitude * (.58*sin(j*1.6) + rng.uniform(-.5, .5))
        points.append(f'{x:.1f},{y+value:.1f}')
    path('M'+' '.join(points), ink, 1)
    for x, phase, color in [(p, 'P', blue), (s, 'S', warm)]:
        path(f'M{x} {y-13}v26', color, 1.8)
        if not i:
            label(x, 15, phase, color, 14)

# Epicenters outlining a branching fault system in map view.
for x, y, dx, dy, count in [(191,105,115,-89,210), (239,68,-28,-54,76), (267,48,39,36,51)]:
    for _ in range(count):
        t = rng.random()
        cx = x + t*dx + rng.gauss(0, 3)
        cy = y + t*dy + rng.gauss(0, 3.7)
        r = rng.uniform(.8, 2.25)
        svg.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="{blue}" opacity=".72"/>')

# Contrasting slip histories with the same final displacement.
path('M371 12v90h123', '#7892a3')
label(384, 14, 'Slip', ink, 13)
label(476, 116, 'Time', ink, 13)
for rate, color in [(.078, blue), (1.3, warm)]:
    path('M'+' '.join(f'{x},{94-65/(1+exp(-rate*(x-425))):.1f}' for x in range(374,493)), color, 2.6)
label(405, 48, 'Fast', warm, 14)
label(459, 68, 'Slow', blue, 14)
svg.append('</svg>')
Path(__file__).with_suffix('.svg').write_text(
    '\n'.join(svg) + '\n', encoding='utf-8')
