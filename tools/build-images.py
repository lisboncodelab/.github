"""Draws the pictures of the GitHub profile page (profile/*.svg).

    python3 tools/build-images.py ../website-html      (needs: pip install fonttools brotli)

GitHub shows an SVG without web fonts, so all text is turned into shapes. Fonts, colors and smiley come from the website.
"""
import sys, os
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
W = sys.argv[1]; OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'profile')
INK, Y, GREY = '#1b1b1d', '#fff669', '#e9e9ee'
F = {}
for key, name, wt in (('teko', 'teko', 600), ('inter', 'inter', 500), ('bold', 'inter', 700)):
    f = TTFont(f'{W}/public/assets/fonts/{name}-normal-latin.woff2'); f.flavor = None
    ax = {a.axisTag: a.defaultValue for a in f['fvar'].axes}; ax['wght'] = wt
    F[key] = instantiateVariableFont(f, ax)

def width(n, s, size):
    f = F[n]; gs, cm = f.getGlyphSet(), f.getBestCmap()
    return sum(gs[cm[ord(c)]].width for c in s) * size / f['head'].unitsPerEm
def text(n, s, x, y, size, fill):
    f = F[n]; gs, cm = f.getGlyphSet(), f.getBestCmap(); k = size / f['head'].unitsPerEm
    p = SVGPathPen(gs, ntos=lambda v: f'{v:.1f}'.rstrip('0').rstrip('.'))
    for c in s:
        g = cm[ord(c)]; gs[g].draw(TransformPen(p, (k, 0, 0, -k, x, y))); x += gs[g].width * k
    return f'<path fill="{fill}" d="{p.getCommands()}"/>'
def para(n, s, x, y, size, lh, mx, fill):
    out, line = [], ''
    for w in s.split():
        if line and width(n, line + ' ' + w, size) > mx: out.append(line); line = w
        else: line = (line + ' ' + w).strip()
    out.append(line)
    return ''.join(text(n, l, x, y + i * lh, size, fill) for i, l in enumerate(out))

EYES = '<path fill="#1b1b1b" d="M72.8,49.72c2.11-.35,6.7.85,8.05,2.65,3.46,4.62,3.32,13.83,2.1,19.22-.92,4.07-1.84,7.63-5.87,9.23-7.35,2.91-12.33-.7-13.01-8.23-.68-7.5-1.04-21.25,8.74-22.86Z"/><path fill="#1b1b1b" d="M126.7,80.28c-5.87-4.56-4.39-21.99-.21-27.61,3-4.03,10.16-6.98,13.64-1.94,3.86,5.59,2.84,19.52-.68,25.19-2.25,3.62-8.8,7.42-12.74,4.36Z"/>'
def smiley(x, y, size, eyes=EYES):
    return f'<g transform="translate({x} {y}) scale({size/194:.3f})"><path fill="#FFF669" d="M29.49,167.2C16.41,155.09,1.63,132.61.23,114.45c-.88-11.42.78-49.62,5.33-59.16,6.28-13.16,25.79-37.13,38.8-43.56C95.91-13.74,189.88.7,193.79,70.51c1.12,19.95-1.6,51.85-9.5,70.17-19.16,44.41-61.85,60.18-107.9,50.66-15.53-3.21-35.69-13.75-46.9-24.14Z"/><path fill="#1b1b1b" d="M45.01,104c5.2-4.88,7.96,5.7,9.54,8.29,7.51,12.29,29.97,29.08,44.34,31.16,15.14,2.19,23.12-.22,34.16-10.1,12.34-11.04,20.36-26.56,30.52-39.49.38-.65,1.34.53,1.38.71.09.46-1.4,8.17-1.7,9.27-5.31,19.87-26.67,50.61-48.76,52.82-22.33,2.23-48.6-11.19-61.7-28.88-3.43-4.64-13.32-18.58-7.78-23.78Z"/>{eyes}</g>'
def svg(name, w, h, body, label, style=''):
    open(f'{OUT}/{name}.svg', 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" role="img" aria-label="{label}">{style}{body}</svg>\n')

L = 'stroke-width="5" stroke-linejoin="round" stroke-linecap="round"'
ART = {
 'software': f'<g stroke="{INK}" {L}><rect x="22" y="18" width="256" height="188" rx="14" fill="#fff"/><path d="M22 54V32a14 14 0 0 1 14-14h228a14 14 0 0 1 14 14v22z" fill="{INK}"/><rect x="146" y="76" width="112" height="82" rx="8" fill="{Y}"/><path d="M146 100h112M174 100v58M202 100v58M230 100v58M146 129h112" stroke-width="3.500"/><rect x="203" y="130" width="26" height="27" fill="{INK}" stroke="none"/><path d="M44 146h72M44 166h50" stroke-width="7"/><rect x="146" y="174" width="70" height="18" rx="9" fill="{INK}"/></g><circle cx="42" cy="36" r="5" fill="{Y}"/><circle cx="60" cy="36" r="5" fill="#fff"/>{smiley(44,72,56)}<path d="M226 168l44 18-18 7-8 18z" transform="translate(6 2)" fill="#fff" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>',
 'automation': f'<g stroke="{Y}" {L} fill="{INK}"><rect x="18" y="52" width="88" height="116" rx="8" transform="rotate(-9 62 110)"/><rect x="24" y="50" width="88" height="116" rx="8" transform="rotate(3 68 108)"/><rect x="28" y="54" width="88" height="116" rx="8" fill="{Y}"/><g stroke="{INK}"><path d="M44 78h38M44 98h56M44 116h56M44 134h30"/></g><path d="M134 112h44M164 96l16 16-16 16"/><rect x="198" y="38" width="106" height="150" rx="10"/><path d="M198 70h106M198 100h106M198 130h106M198 160h106M236 38v150" stroke-width="3.500"/></g><g fill="#fff"><rect x="246" y="80" width="46" height="10" rx="5"/><rect x="246" y="110" width="34" height="10" rx="5"/><rect x="246" y="140" width="42" height="10" rx="5" fill="{Y}"/></g>',
 'security-and-compliance': f'<g stroke="{INK}" {L}><rect x="34" y="28" width="140" height="176" rx="12" fill="#fff"/><path d="M92 68h58M92 104h58M92 140h34M92 174h34" stroke-width="6"/><path d="M56 68l7 7 13-14M56 104l7 7 13-14M56 140l7 7 13-14" fill="none"/><circle cx="66" cy="174" r="7" fill="#fff"/><path d="M216 62l72 26v48c0 40-28 62-72 74-44-12-72-34-72-74V88z" fill="{INK}"/></g><path d="M184 136l22 22 42-46" fill="none" stroke="{Y}" stroke-width="12" stroke-linecap="round" stroke-linejoin="round"/>',
 'it-support': f'<g stroke="{INK}" {L}><rect x="32" y="56" width="216" height="126" rx="14" fill="{Y}"/><path d="M4 184h272l-13 22a10 10 0 0 1-8 4H25a10 10 0 0 1-8-4z" fill="#fff"/><path d="M118 195h44"/><path d="M60 88h66M60 112h48" stroke-width="7"/><rect x="60" y="134" width="60" height="22" rx="11" fill="{INK}"/><path d="M182 14h108a14 14 0 0 1 14 14v62a14 14 0 0 1-14 14h-68l-26 24v-24h-14a14 14 0 0 1-14-14V28a14 14 0 0 1 14-14z" fill="{INK}"/></g><path d="M212 60l17 17 32-35" fill="none" stroke="{Y}" stroke-width="11" stroke-linecap="round" stroke-linejoin="round"/>',
 'websites-and-marketing': f'<g stroke="{INK}" {L}><rect x="20" y="22" width="210" height="150" rx="14" fill="{Y}"/><path d="M20 54h210"/><path d="M44 84h70M44 104h50" stroke-width="7"/><rect x="44" y="126" width="62" height="24" rx="12" fill="{INK}"/><rect x="142" y="78" width="66" height="70" rx="8" fill="#fff"/><rect x="196" y="112" width="104" height="96" rx="14" fill="#fff"/><path d="M216 184l22-28 16 18 12-12 18 22" fill="none"/><circle cx="224" cy="136" r="7" fill="{Y}"/></g><circle cx="40" cy="38" r="5" fill="{INK}"/><circle cx="58" cy="38" r="5" fill="{INK}"/>{smiley(152,90,46)}',
}
def card(name, bg, title, desc, art, extra=''):
    dark = bg == INK
    line = {'#fff': '#c9c9d0', INK: '#45454b'}.get(bg, bg)
    arrow = f'<g transform="translate(56 348)"><circle r="24" fill="{Y if dark else INK}"/><path d="M-9 0h17M1-8l8 8-8 8" fill="none" stroke="{INK if dark else Y}" stroke-width="3.500" stroke-linecap="round" stroke-linejoin="round"/></g>'
    svg('card-' + name, 520, 404, f'<rect x="1" y="1" width="518" height="402" rx="18" fill="{bg}" stroke="{line}" stroke-width="2"/>'
        + text('teko', title, 32, 68, 46, '#fff' if dark else INK) + para('inter', desc, 32, 108, 21, 30, 452, '#d5d5da' if dark else '#2c2c30')
        + (extra or f'{arrow}<g transform="translate(196 178) scale(.93)">{art}</g>'), f'{title}. {desc}')

card('software', Y, 'Software', 'We build web apps, customer portals and online shops, and connect the systems you already use.', ART['software'])
card('automation', INK, 'Automation', 'We automate data entry, supplier invoices, reports and messages.', ART['automation'])
card('it-support', '#fff', 'IT support and Microsoft 365', 'We fix your team’s computer problems, manage laptops and set up Microsoft 365.', ART['it-support'])
card('security-and-compliance', Y, 'Security and compliance', 'We prepare your company for NIS2, GDPR, ISO 27001 and other EU rules.', ART['security-and-compliance'])
card('websites-and-marketing', GREY, 'Websites and marketing', 'We design websites and brands, and help people find you on Google.', ART['websites-and-marketing'])
b = 'Tell us about your project'; bw = width('bold', b, 20) + 48
card('contact', INK, 'Contact us', 'Tell us what you need. We reply within 24 hours on business days.', '', f'<rect x="32" y="312" width="{bw:.0f}" height="60" rx="12" fill="{Y}"/>' + text('bold', b, 56, 349, 20, INK) + smiley(364, 196, 128))

# Banner: headline on the left, smiley in front of a browser window, a document and a shield on the right.
pic = (f'<g transform="translate(872 44) rotate(3 160 110) scale(1.180)">{ART["software"].split("<circle")[0].replace(f'v22z" fill="{INK}"', f'v22z" fill="{Y}"')}<circle cx="42" cy="36" r="5" fill="{INK}"/><circle cx="60" cy="36" r="5" fill="{INK}"/></g>'
       f'<g transform="translate(806 208) rotate(-8 60 80)" stroke="{INK}" {L}><rect width="128" height="166" rx="12" fill="#fff"/><path d="M52 42h50M52 78h50M52 114h34" stroke-width="6"/><path d="M22 42l7 7 13-14M22 78l7 7 13-14M22 114l7 7 13-14" fill="none"/></g>'
       f'<g transform="translate(964 156) scale(1.150)"><path d="M216 62l72 26v48c0 40-28 62-72 74-44-12-72-34-72-74V88z" transform="translate(-20 -20) scale(.95)" fill="{INK}" stroke="{Y}" stroke-width="5" stroke-linejoin="round"/><path d="M158 109l21 21 40-44" fill="none" stroke="{Y}" stroke-width="12" stroke-linecap="round" stroke-linejoin="round"/></g>')
style = '<style>.e{transform-box:fill-box;transform-origin:center;animation:b 6s infinite}@keyframes b{0%,95%,100%{transform:none}97.500%{transform:scaleY(.1)}}@media (prefers-reduced-motion:reduce){.e{animation:none}}</style>'
face = smiley(928, 196, 200, f'<g class="e">{EYES}</g>')
svg('banner', 1280, 460, f'<rect x="1" y="1" width="1278" height="458" rx="24" fill="{INK}" stroke="#45454b" stroke-width="2"/>'
    + text('teko', 'We build your', 68, 170, 124, '#fff') + text('teko', 'software and', 68, 278, 124, '#fff') + text('teko', 'run your IT.', 68, 386, 124, Y) + pic + face,
    'LisbonCodeLab: We build your software and run your IT.', style)

# Password Vault: a drawing of the popup, with invented logins.
rows = [('Example Webmail', 'ana@example.com', '#fff669'), ('Example Bank', 'ana@example.com', '#ffffff'), ('Example Shop', 'office@example.com', '#b9b9c2')]
r = ''
for i, (n, u, c) in enumerate(rows):
    y = 152 + i * 62
    r += (f'<rect x="96" y="{y}" width="328" height="52" rx="10" fill="{"#333338" if i == 0 else "#26262a"}"/><rect x="108" y="{y+10}" width="32" height="32" rx="8" fill="{c}"/>' + text('bold', n[8], 118, y + 32, 18, INK)
          + text('bold', n, 154, y + 24, 15, '#fff') + text('inter', u, 154, y + 42, 13, '#b9b9c2')
          + (f'<rect x="356" y="{y+12}" width="56" height="28" rx="7" fill="{Y}"/>' + text('bold', 'Fill', 371, y + 31, 14, INK) if i == 0 else ''))
svg('password-vault', 520, 404, f'<rect x="1" y="1" width="518" height="402" rx="18" fill="{Y}"/><rect x="76" y="36" width="368" height="332" rx="18" fill="{INK}"/>' + smiley(96, 54, 30)
    + text('bold', 'Password Vault', 138, 75, 17, '#fff') + '<rect x="96" y="98" width="328" height="40" rx="10" fill="none" stroke="#55555c" stroke-width="2"/><circle cx="116" cy="117" r="6" fill="none" stroke="#b9b9c2" stroke-width="2.500"/><path d="M121 122l5 5" stroke="#b9b9c2" stroke-width="2.500" stroke-linecap="round"/>'
    + text('inter', 'Search', 136, 123, 14, '#b9b9c2') + r, 'Drawing of the Password Vault popup: a search field and a list of logins, with a Fill button on the first one')
