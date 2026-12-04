#!/usr/bin/env python3
"""speed-lines.py - the two files behind the "fast delivery" lettering of the home page (.h-fast in home.css).

  python3 tools/speed-lines.py <Montserrat-BlackItalic.ttf>

1. assets/fonts/montserrat-900i-caps.woff2 : capitals, digits and punctuation of Montserrat Black Italic (about 5 KB).
2. src/content/speed-lines.json            : where the streaks behind a line have to end, for every capital and digit.

A line of the lettering is cut by five thin wedges that are thick where the line starts and gone a few letters later. The
six bars they leave run on to the left as streaks, and stop just short of the first letter, following its shape, so the
letter stays readable. Units are hundredths of an em; y runs down from the top of the capitals, x from the line's start.
The cuts sit in the middle of an E's arms or in its gaps, so no slivers are left over.

Needs fontTools and brotli. The font is under the SIL Open Font License (assets/fonts/OFL-Montserrat.txt).
"""
import json
import os
import subprocess
import sys
from fontTools.pens.recordingPen import DecomposingRecordingPen
from fontTools.ttLib import TTFont

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
FONT = os.path.join(ROOT, 'assets/fonts/montserrat-900i-caps.woff2')
DATA = os.path.join(ROOT, 'src/content/speed-lines.json')
CHARS = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789'
CAP = 70.0    # height of the capitals
GAP = 6.5     # air between a streak and the letter
START = -18   # the streaks' moving part ends here, left of every letter; from here on they are drawn per letter
CUTS = [(8.9, 2.8, 270), (21.9, 3.9, 330), (34.5, 3.3, 290), (47.6, 3.9, 340), (61.1, 2.8, 250)]  # centre, thickness at the start, reach


def outline(glyphs, name):
    """the glyph as straight segments, in font units"""
    pen = DecomposingRecordingPen(glyphs)
    glyphs[name].draw(pen)
    out, cur, first = [], None, None
    for op, a in pen.value:
        if op == 'moveTo':
            cur = first = a[0]
        elif op == 'lineTo':
            out.append((cur, a[0]))
            cur = a[0]
        elif op == 'qCurveTo':
            for i in range(len(a) - 1):
                q = a[i]
                end = a[i + 1] if i == len(a) - 2 else ((a[i][0] + a[i + 1][0]) / 2, (a[i][1] + a[i + 1][1]) / 2)
                prev = cur
                for k in range(1, 13):
                    t = k / 12
                    p = tuple((1 - t) ** 2 * cur[j] + 2 * (1 - t) * t * q[j] + t * t * end[j] for j in (0, 1))
                    out.append((prev, p))
                    prev = p
                cur = end
        elif op in ('closePath', 'endPath') and cur != first:
            out.append((cur, first))
    return out


def left_edge(segments, y):
    """the leftmost ink of the letter at height y"""
    v = (CAP - min(max(y, 0.3), CAP - 0.3)) * 10
    return min(a[0] + (v - a[1]) * (b[0] - a[0]) / (b[1] - a[1]) for a, b in segments if a[1] != b[1] and (a[1] - v) * (b[1] - v) <= 0) / 10


def num(v):
    s = ('%.1f' % v).rstrip('0').rstrip('.')
    return '0' if s in ('-0', '') else s


def half(cut, x):
    return cut[1] / 2 * (1 - max(x, 0) / cut[2])


def ends(segments):
    """the six bars from START to just before the letter, as one path"""
    out = []
    for k in range(6):
        def top(x, up=CUTS[k - 1] if k else None):
            return up[0] + half(up, x) if up else 0.0

        def bottom(x, down=CUTS[k] if k < 5 else None):
            return down[0] - half(down, x) if down else CAP
        pts = []
        for s in range(9):
            x = 0.0
            for _ in range(4):
                y = top(x) + (bottom(x) - top(x)) * s / 8
                x = max(left_edge(segments, y) - GAP, START + 0.5)
            pts.append((x, y))
        keep = [pts[0]]
        for b, c in zip(pts[1:], pts[2:]):
            a = keep[-1]
            if abs((b[0] - a[0]) * (c[1] - a[1]) - (c[0] - a[0]) * (b[1] - a[1])) > 0.8:
                keep.append(b)
        keep.append(pts[-1])
        out.append('M%s %s' % (START, num(top(0))) + ''.join('L%s %s' % (num(x), num(y)) for x, y in keep) + 'L%s %sZ' % (START, num(bottom(0))))
    return ''.join(out)


def main():
    if len(sys.argv) != 2 or not sys.argv[1].lower().endswith('.ttf'):
        sys.exit(__doc__)
    subprocess.run(['pyftsubset', sys.argv[1], '--unicodes=U+0020-0040,U+0041-005A,U+00A0,U+2013,U+2014,U+2018,U+2019,U+201C,U+201D,U+2026',
                    '--layout-features=kern', '--flavor=woff2', '--no-hinting', '--desubroutinize', '--name-IDs=0,1,2,3,4,5,6,13,14', '--output-file=' + FONT], check=True)
    font = TTFont(FONT)
    if font['OS/2'].sCapHeight != CAP * 10 or font['head'].unitsPerEm != 1000:
        sys.exit('unexpected font: the capitals are not %s hundredths of an em high' % CAP)
    glyphs, names = font.getGlyphSet(), font.getBestCmap()
    rows = [[round(CUTS[k - 1][0] + CUTS[k - 1][1] / 2, 2) if k else 0, round(CUTS[k][0] - CUTS[k][1] / 2, 2) if k < 5 else CAP] for k in range(6)]
    data = {
        '_note': 'Made by tools/speed-lines.py, do not edit by hand. Units: hundredths of an em, y down from the top of the capitals. '
                 'rows: the six streaks where a line starts; cuts: centre, thickness at the start, reach into the letters; '
                 'ends: for each first letter, the streaks from x = start to just before it.',
        'start': START, 'rows': rows, 'cuts': [list(c) for c in CUTS],
        'ends': {c: ends(outline(glyphs, names[ord(c)])) for c in CHARS},
    }
    with open(DATA, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=1, ensure_ascii=False)
        f.write('\n')
    print('%s %d bytes' % (os.path.relpath(FONT, ROOT), os.path.getsize(FONT)))
    print('%s %d bytes, %d letters' % (os.path.relpath(DATA, ROOT), os.path.getsize(DATA), len(data['ends'])))


main()
