"""Rebuild the portfolio with Python 3.9+ from any directory."""
import json
from html import escape
from pathlib import Path
from xml.etree import ElementTree

root = Path(__file__).resolve().parents[1]
data = json.loads((root/'projects.json').read_text())
projects = {p['id']: p for p in data['projects']}
m = data['measurements']
navy, steel, mint, white = '#11283e', '#476682', '#78e3c5', '#f7fafc'
teal, faint = '#006e62', '#c6d6e1'
base = 'https://github.com/Nitishkumar-eng/'


def put(path, value):
    target = root/path
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(value.strip()+'\n', encoding='utf-8')


class Drawing:
    def __init__(self, w, h, name, bg=navy):
        self.parts = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">',
                      f'<title>{escape(name)}</title>']
        if bg:
            self.box(0, 0, w, h, bg, 12)

    def box(self, x, y, w, h, color, r=0, stroke='none'):
        self.parts.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{color}" stroke="{stroke}"/>')

    def line(self, path, color=steel, width=1):
        self.parts.append(f'<path d="{path}" fill="none" stroke="{color}" stroke-width="{width}" stroke-linejoin="round"/>')

    def label(self, x, y, label, size, color=white, weight=400, spacing=0, anchor='start'):
        self.parts.append(f'<text x="{x}" y="{y}" fill="{color}" font-family="Arial, Helvetica, sans-serif" font-size="{size}" letter-spacing="{spacing}" font-weight="{weight}" text-anchor="{anchor}">{escape(label)}</text>')

    def save(self, path):
        s = '\n'.join(self.parts+['</svg>'])
        ElementTree.fromstring(s)
        put(path, s)


def emblem(d, x, y, scale):
    # A pair of routed initials inside a rotated package.
    d.parts.append(f'<g transform="translate({x} {y}) scale({scale})">')
    for a in range(0, 360, 90):
        d.parts.append(f'<g transform="rotate({a})">')
        for i in range(-5, 6):
            u = i*9
            length = 74 + (5-abs(i))*7
            bend = i*6
            d.line(f'M{u} -54 V-65 l{bend} {-abs(bend)} V-{length+27}', '#365571', 1.4)
            d.box(u+bend-2,-length-29,4,4,'#62829a',2)
            d.box(u-2,-60,4,9,'#7996ab',1)
        d.parts.append('</g>')
    d.box(-53,-53,106,106,'#1b3952',9,'#91aabe')
    d.box(-46,-46,92,92,navy,5,'#44637e')
    d.line('M-30 23 V-22 L-4 22 V-22',white,6)
    d.line('M10 23 V-22 H26 L34 -14 V-2 L26 6 H10',mint,6)
    d.box(-41,-41,5,5,mint,2.5)
    d.parts.append('</g>')


tagline = 'RTL Design · Design Verification · SoC Architecture'
degree = 'Final-year B.E. Electronics and Communication Engineering'
place = 'Class of 2027   ·   Bengaluru, India'


def hero(mobile):
    w, h = (400,190) if mobile else (880,210)
    d = Drawing(w,h,'Nitishkumar Patil')
    if mobile:
        emblem(d,352,41,.285)
        d.label(20,54,'Nitishkumar Patil',32,white,700,-1)
        d.label(20,87,tagline,14,mint,700)
        d.label(20,118,'Final-year B.E. Electronics and',15,faint)
        d.label(20,139,'Communication Engineering',15,faint)
        d.label(20,168,place,14,white)
    else:
        emblem(d,738,105,.91)
        d.label(38,76,'Nitishkumar Patil',54,white,700,-2)
        d.label(40,112,tagline,20,mint,700,-.25)
        d.label(40,154,degree,17,faint)
        d.label(40,179,place,17,faint)
    d.save('assets/banners/'+('mobile' if mobile else 'profile')+'.svg')


def diagram(d, key, dark):
    ink, paper, accent, wire = (white,'#233e55',mint,'#89a8bc') if dark else (navy,'#fff',teal,steel)

    def node(x,y,w,name,focus=False):
        d.box(x,y,w,28,accent if focus else paper,4,accent if focus else wire)
        d.label(x+w/2,y+19,name,13,navy if focus and dark else white if focus else ink,700,0,'middle')

    def arrow(x,y,length):
        d.line(f'M{x} {y} h{length} l-5 -4 m5 4 l-5 4',wire,1.6)

    if key=='quad':
        for y in (88,140):
            d.line(f'M127 {y+14} H273',wire,2)
            for x in (153,247):
                d.line(f'M{x} 102 V154',wire,2)
                d.box(x-6,y+8,12,12,accent,2)
            for x in (35,273):
                node(x,y,92,'RV32I')
        d.label(200,132,'2 × 2',14,ink,700,0,'middle')
    elif key=='edge':
        node(25,88,86,'RV32I',True)
        arrow(111,102,45)
        node(156,88,87,'SRAM')
        arrow(243,102,44)
        node(287,88,87,'DMA')
        d.line('M330 116 v23 l-4 -5 m4 5 l4 -5',wire,1.6)
        node(287,140,87,'INT8',True)
        d.line('M287 154 H68 V117 l-4 5 m4 -5 l4 5',wire,1.6)
        d.label(172,147,'scores',13,ink,400,0,'middle')
    elif key=='cache':
        node(25,89,81,'Lookup')
        arrow(106,103,43)
        node(149,89,102,'Writeback',True)
        arrow(251,103,43)
        node(294,89,81,'Refill')
        d.line('M65 117 V155 H335 V118 l-4 5 m4 -5 l4 5',wire,1.6)
        d.label(200,148,'Clean miss',13,ink,400,0,'middle')
    elif key=='lens':
        node(25,114,77,'Reports')
        arrow(102,128,30)
        node(132,114,102,'Compare',True)
        for y,name in ((88,'CI gate'),(140,'HTML')):
            d.line(f'M234 128 H260 V{y+14}',wire,1.6)
            arrow(260,y+14,24)
            node(284,y,90,name)


one, four = m['reduction']
count, total = m['iris']
requests, configs = m['cache']
features = {
    'quad': ('Four RV32I cores on a wormhole mesh', f'{one/four:.2f}×','RTL speedup · 4 vs 1 worker','4,096 inputs · XY reduction · seed 0'),
    'edge': ('Firmware loads INT8 weights through DMA', f'{count}/{total}','bit-exact score vectors','RTL simulation · Iris holdout · seed 42'),
    'cache': ('AXI4 dirty miss and four-beat refill',f'{requests:,}','requests checked',f'RTL sweep · {configs} cache configurations'),
    'lens': ('Context checks before PPA comparisons',str(m['sources']),'hardware repositories','Archived reports + one FIFO rerun')
}


def card(key,dark):
    p = projects[key]
    blurb,number,result,detail = features[key]
    bg,ink,soft,accent,border = (navy,white,faint,mint,'#38536a') if dark else ('#f2f6f9',navy,steel,teal,'#d8e2e9')
    d = Drawing(400,304,p['title'],None)
    d.box(5,5,390,294,bg,11,border)
    d.label(25,32,p['domain'].upper(),12,accent,700,1.4)
    d.line('M358 35 l13 -13 m-11 0 h11 v11',accent,2)
    d.label(24,63,p['title'],25,ink,700,-.6)
    diagram(d,key,dark)
    d.label(200,194,blurb,15,soft,400,0,'middle')
    d.line('M25 211 H375',border)
    d.label(24,251,number,32,accent,700,-1)
    d.label(374,248,result,15,ink,700,0,'end')
    d.label(25,278,detail,14,soft)
    d.save('assets/projects/'+key+('-dark' if dark else '')+'.svg')


def chart(key,title,labels,context,unit):
    a,b = m[key]
    delta = 100*(b/a-1)
    d = Drawing(400,212,title,None)
    d.box(5,5,390,202,navy,10)
    d.label(24,38,title,18,white,700)
    d.label(375,39,f'{delta:+.1f}%' if key=='dma' else f'{delta:+.2f}%',22,mint,700,-.5,'end')
    d.label(24,66,context,14,faint)
    for i,v in enumerate((a,b)):
        y = 91+39*i
        d.label(24,y+13,labels[i],14,white)
        d.box(128,y,round(169*v/max(a,b),3),15,mint if i else '#85a6c2',2)
        d.label(375,y+13,f'{v:,}' if key=='dma' else f'{v:.3f}',16,white,700,0,'end')
    d.label(24,184,unit,14,faint)
    d.save('assets/charts/'+key+'.svg')


def repo(key):
    p = projects[key]
    return base+p['repo']+('/tree/main/edge' if key=='edge' else '')


def evidence(key,field='report'):
    p = projects[key]
    return base+p['repo']+'/blob/'+p['revision']+'/'+p[field]


def linked(key, label, field='report'):
    return f'[{label}]({evidence(key,field)})'


def gallery(charts=False):
    items = []
    for key in (['dma','int8'] if charts else features):
        if charts:
            alt = chart_text[key]
            image = f'<img width="378" src="assets/charts/{key}.svg" alt="{alt}">'
            url = evidence(key)
        else:
            url = repo(key)
            alt = escape(projects[key]['title']+' · '+' '.join(features[key]))
            image = (f'<picture><source media="(prefers-color-scheme: dark)" srcset="assets/projects/{key}-dark.svg">'
                     f'<img width="378" src="assets/projects/{key}.svg" alt="{alt}"></picture>')
        items.append(f'<a href="{url}">{image}</a>')
    return '<p align="center">\n'+'\n'.join(items)+'\n</p>'


chart_text = {
    'dma': 'Pravaha RTL cycles, single vs dual bank, four seeds and 816 bytes total. %s vs %s.' % tuple(m['dma']),
    'int8': 'INT8 post-route estimated mW, baseline vs isolated, 256 sparse packets. %s vs %s.' % tuple(m['int8'])
}
hardware = ('[Artix-7 calculator](projects/artix.md) · [Krishibodh automation](projects/krishibodh.md) · '
            '[ESP32 and MQTT prototype](projects/iot.md)')


def profile():
    put('README.md', f"""
<p>
<picture>
  <source media="(max-width: 620px)" srcset="assets/banners/mobile.svg">
  <img width="100%" src="assets/banners/profile.svg" alt="Nitishkumar Patil · {tagline} · {degree} · {place}">
</picture>
</p>

I study ECE at MVJ College of Engineering. I build RISC-V systems and use simulation, formal proofs and physical design reports to test architectural decisions.

**Open to RTL design and verification internships and 2027 graduate roles.**

[LinkedIn](https://linkedin.com/in/nitish-patil0314) · [Project directory](docs/projects.md) · [Test commands](verification.md)

## Selected work

{gallery()}

**Evidence**  ·  {linked('quad','Worker scaling')}  ·  {linked('edge','Iris scores')}  ·  {linked('cache','Cache sweep')}  ·  {linked('lens','Source manifest')}

## Two design decisions

{gallery(True)}

**Pravaha** overlaps reads and writes across two banks. The two-bank design finished sooner on every seed. [See the AXI transfers]({evidence('dma','trace')}).

**INT8** operand isolation raised estimated power on this sparse trace. For this workload, I’d keep the baseline. Both tiles used Nangate45 at 10 ns with post-route gate activity. [See the SiliconLens comparison budget]({evidence('lens','trace')}).

## Engineering practice

- **RTL and architecture** · SystemVerilog, RV32I pipelines, branch prediction and cache replacement.
- **SoC integration** · AXI4 bursts, APB4 peripherals, DMA and clock-domain crossings.
- **Verification** · UVM scoreboards, differential testing, scan ATPG, ECC injection and formal safety proofs.
- **Implementation** · Yosys, OpenSTA and OpenROAD with Python and Tcl for repeatable analysis.

[Browse all projects and results](docs/projects.md) · {linked('vip','AXI4 test plan')} · {linked('async','FIFO proofs')} · {linked('ecc','ECC fault tests')}

### On the bench

{hardware}
""")


def directory():
    lines = ['# Project directory','[Portfolio](../README.md) · [Reproduction guide](../verification.md)',
             'Project names open the current source. Evidence links pin the reviewed revision. All cycle and inference results below come from simulation.']
    previous = ''
    for key,p in projects.items():
        group = 'Selected work' if key in features else p['domain']
        if group!=previous:
            lines.append('## '+group)
            previous = group
        lines.append(f"### [{p['title']}]({repo(key)})")
        lines.append(p['description'])
        if not p.get('report'):
            continue
        note = p['scope']
        if key in features:
            note += ' '+' '.join(features[key][1:3])+'.'
        if key=='cache':
            note += f' The matrix contains {configs} configurations.'
        if key=='quad':
            note += f' {one:,} → {four:,} cycles.'
        if key=='lens':
            note += f" Power budget = {m['budget']}%."
        if key in chart_text:
            note += ' '+chart_text[key]
        lines.append(note)
        refs = [linked(key,p['report'])]
        if p.get('trace'):
            refs.append(linked(key,p['trace'],'trace'))
        lines.append(' · '.join(refs))
    lines.extend(['## Hardware and embedded systems',hardware.replace('](projects/','](../projects/'),
                  'The calculator brief documents board bring-up. The other briefs describe embedded prototypes. No FPGA throughput or measured silicon power is claimed for the simulated SoCs.',
                  '## Evidence boundaries',
                  'Generic Yosys cell counts describe logic structure. Technology mapping uses a specific library or FPGA family. Routed timing and power estimates depend on extracted interconnect, corner and activity. Compare only matching experiments.',
                  '[README design system](design.md)'])
    put('docs/projects.md','\n\n'.join(lines))


def banner(key):
    p = projects[key]
    d = Drawing(880,150,p['title'])
    d.label(35,49,p['domain'].upper(),15,mint,700,1.5)
    d.label(34,103,p['title'],min(38, int(950/len(p['title']))),white,700,-.8)
    if key in features:
        d.parts.append('<g transform="translate(532 -34) scale(.85)">')
        diagram(d,key,True)
        d.parts.append('</g>')
    else:
        emblem(d,760,75,.61)
    d.save('assets/banners/'+key+'.svg')


if __name__ == '__main__':
    import sys
    if len(sys.argv)>1:
        banner(sys.argv[1])
    else:
        hero(False)
        hero(True)
        for key in features:
            for dark in (False,True):
                card(key,dark)
        chart('dma','DMA transfer cycles',['Single bank','Two banks'],'RTL simulation · 816 bytes across four seeds','Cycles to completion · lower is better')
        chart('int8','INT8 tile power',['Baseline','Isolated'],'Post-route estimate · 256 sparse packets','mW · Nangate45 · 10 ns · gate VCD')
        banner('cache')
        profile()
        directory()
