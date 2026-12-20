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


def diagram(d, key, dark, width=400, center=128):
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
    elif key in ('edge','cache'):
        # Card and banner share the same logic. Lay out in local pixels,
        # reserving padding on both edges before distributing the gaps.
        pad = 20
        if key=='edge':
            left, mid, right = pad, width//2-39, width-pad-78
            top, bottom = center-38, center+10
            node(left,top,78,'RV32I',True)
            arrow(left+78,top+14,mid-left-78)
            node(mid,top,78,'SRAM')
            arrow(mid+78,top+14,right-mid-78)
            node(right,top,78,'DMA')
            d.line(f'M{right+39} {top+28} v19 l-4 -5 m4 5 l4 -5',wire,1.6)
            node(right,bottom,78,'INT8',True)
            d.line(f'M{right} {bottom+14} H{left+39} V{top+29} l-4 5 m4 -5 l4 5',wire,1.6)
            d.label(width//2-24,bottom+7,'scores',13,ink,400,0,'middle')
        else:
            left, mid, right = pad, width//2-47, width-pad-72
            top, bypass = center-34, center+30
            node(left,top,72,'Lookup')
            arrow(left+72,top+14,mid-left-72)
            node(mid,top,94,'Writeback',True)
            arrow(mid+94,top+14,right-mid-94)
            node(right,top,72,'Refill')
            d.line(f'M{left+36} {top+28} V{bypass} H{right+36} V{top+29} l-4 5 m4 -5 l4 5',wire,1.6)
            d.label(width//2,bypass-7,'Clean miss',13,ink,400,0,'middle')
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


def package(d,x,y,scale):
    d.parts.append(f'<g transform="translate({x},{y}) scale({scale})">')
    for i in range(-4,5):
        for j in range(-4,5):
            d.box((i-j)*17-3,(i+j)*9+49,6,6,steel,3)
    for z,w,bg,edge in [(35,182,steel,navy),(27,182,navy,steel),(2,158,'#80c9c1',navy),(-3,158,'#d2edeb',steel),(-26,119,steel,navy),(-34,119,navy,steel)]:
        d.parts.append(f'<g transform="translate(0 {z}) scale(1 .52) rotate(45) translate({-w/2} {-w/2})">')
        d.box(0,0,w,w,bg,2,edge)
        if z==-34:
            for i in range(4):
                d.parts.append(f'<g transform="rotate({i*90} 59.5 59.5)">')
                d.box(5,5,46,32,'#345671',1,'#82a5b7')
                for j in range(6):
                    d.line(f'M{10+j*7} 8 v26','#648ba5',2)
                for j in range(4):
                    d.box(6+j*12,42,9,9,'#477493')
                d.line('M55 6 v49 H38',mint,1.4)
                d.parts.append('</g>')
        if z==-3:
            for i in range(4):
                d.parts.append(f'<g transform="rotate({90*i} 79 79)">')
                for j in range(12):
                    d.line(f'M{14+j*11} 4 v12 l6 6 v14',teal,1.5)
                d.parts.append('</g>')
        d.parts.append('</g>')
    d.parts.append('</g>')

def cover(mobile):
    w,h=(400,206) if mobile else (840,224)
    d=Drawing(w,h,'Nitishkumar Patil','#eaf0f4')
    if mobile:
        package(d,337,56,.345)
        d.label(17,25,'BENGALURU, INDIA   /   CLASS OF 2027',11,teal,700,.58)
        serif_name(d,15,79,36)
        d.label(17,119,tagline,14,navy,700,-.25)
        d.label(17,156,'Final-year B.E. Electronics and',16,steel)
        d.label(17,178,'Communication Engineering',16,steel)
    else:
        d.line('M32 32h21',teal,3)
        d.label(65,37,'BENGALURU, INDIA     /     CLASS OF 2027',13,teal,700,1.7)
        serif_name(d,29,116,68)
        d.label(33,159,tagline,18,navy,700)
        d.label(33,192,degree,16,steel)
        package(d,676,102,.855)
    d.save('assets/banners/'+('mobile' if mobile else 'profile')+'-studies.svg')


def serif_name(d,x,y,size):
    d.parts.append(f'<text x="{x}" y="{y}" font-family="Times New Roman,Times,serif" letter-spacing="{-size/32}" fill="{navy}" font-size="{size}">Nitishkumar <tspan font-style="italic" fill="{teal}">Patil</tspan></text>')


def strip(mobile):
    d=Drawing(400 if mobile else 840,155 if mobile else 94,'Engineering results','#f4f7fa')
    for i,(val,label) in enumerate(zip([features[k][1] for k in features],['RTL speedup','Iris score matches','Cache requests','EDA source repos'])):
        x=22+(i%2)*196 if mobile else 25+207*i
        y=(i//2)*73 if mobile else 4
        if (mobile and i%2) or (not mobile and i):
            d.line(f'M{x-19} {y+14}v53',faint)
        d.label(x,y+40,val,29 if mobile else 35,teal,700,-1)
        d.label(x,y+63,label,15 if mobile else 16,steel)
    d.save('assets/banners/results'+('-small' if mobile else '')+'.svg')


def mesh(d):
    # Local endpoints attach to a square of four routers.
    for x in [149,291]:
        d.line(f'M{x} 117 V192',mint,2)
    for i,y in enumerate([117,192]):
        d.line(f'M117 {y} H323',mint,2)
        for j,x in enumerate([20,323]):
            d.box(x,y-25,97,50,'#234661',5,'#6a90a9')
            d.label(x+48,y-5,'RV32I',14,white,700,0,'middle')
            d.box(x+5,y+3,87,17,'#132f46',2)
            d.label(x+48,y+16,'1 KiB RAM',12,faint,400,0,'middle')
            d.box(142+142*j,y-7,14,14,mint,2)
    d.label(220,151,'2 × 2 mesh',16,white,700,0,'middle')
    d.label(220,171,'VC0  /  VC1',13,faint,400,0,'middle')


widths = dict(quad=55,edge=43,cache=43,lens=55)
short = {
    'quad': ('Multi-core','RISC-V NoC SoC','4 vs 1 worker','4,096 inputs','XY · seed 0'),
    'edge': ('RISC-V','Edge AI SoC','Bit-exact Iris','score vectors','RTL · seed 42'),
    'cache': ('RISC-V L1','data cache','AXI4 refill','48 RTL configs',''),
    'lens': ('SiliconLens','EDA analysis','Archived reports','One FIFO rerun','')
}


def panel(key,small):
    major=key in ('quad','edge')
    w=widths[key]*(4 if small else 8)
    h=(225 if major else 183) if small else (294 if major else 230)
    dark=key=='quad'
    ink=white if dark else navy
    high=mint if dark else teal
    soft=faint if dark else steel
    d=Drawing(w,h,projects[key]['title'],dict(quad=navy,edge='#d9edea',cache='#e8eff5',lens='#f1f3f5')[key])
    if small:
        lines=short[key]
        for i,t in enumerate(lines[:2]):
            d.label(14,30+i*23,t,20,ink,700,-.6)
        d.line(f'M{w-26} 23l11 -11m-10 0h10v10',high,1.6)
        if major:
            if dark:
                for x in [77,143]:
                    d.line(f'M{x} 83 V121',mint,2)
                for y in (83,121):
                    d.line(f'M52 {y} H168',mint,2)
                    for x in [77,143]:
                        d.box(x-4,y-4,8,8,mint,1)
                    for x in [15,157]:
                        d.box(x,y-11,48,22,steel,3)
                        d.label(x+24,y+5,'RV32I',13,white,700,0,'middle')
            else:
                for x,y,t in [(14,71,'RV32I'),(100,71,'SRAM'),(100,112,'DMA'),(14,112,'INT8')]:
                    d.box(x,y,58,25,teal,3)
                    d.label(x+29,y+17,t,13,white,700,0,'middle')
                d.line('M72 83h27l-4 -4m4 4l-4 4 M129 96v15l4 -4m-4 4l-4 -4 M100 124H73l4 -4m-4 4l4 4 M43 112V97l4 4m-4 -4l-4 4',steel,1.5)
        else:
            d.label(14,98,features[key][1],28,high,700,-1)
        for i,t in enumerate(lines[2:]):
            d.label(14,(162 if major else 130)+i*22,t,16,soft,700 if i==0 else 400)
    else:
        d.label(21,31,projects[key]['domain'].upper(),13,high,700,1.35)
        d.line(f'M{w-37} 34 l13 -13 m-12 0h12v12',high,2)
        d.label(20,69,projects[key]['title'],28 if major else 24,ink,700,-1)
        if dark:
            mesh(d)
        elif key in ('edge','cache'):
            diagram(d,key,dark,width=w,center=154 if major else 121)
        else:
            factor=min(1,(w-6)/380)
            d.parts.append(f'<g transform="translate({w/2-200*factor} {(154 if major else 121)-128*factor}) scale({factor})">')
            diagram(d,key,dark)
            d.parts.append('</g>')
        captions={
            'quad':('Four workers vs one on a wormhole mesh','4,096 inputs · XY reduction · seed 0'),
            'edge':('DMA loads a two-layer INT8 model','Bit-exact Iris scores · RTL · seed 42'),
            'cache':('Dirty writeback or clean bypass',features[key][3]),
            'lens':('Context checks before PPA comparisons',features[key][3])
        }
        for i,t in enumerate(captions[key]):
            d.label(20,h-45+i*24,t,16 if i==0 else 15,ink if i==0 else soft,700 if i==0 else 400)
    d.save('assets/projects/'+key+('-small' if small else '-studies' if key in ('edge','quad') else '')+'.svg')


skills=[
    ('Architecture','SystemVerilog · RV32I pipelines','Prediction · Cache replacement'),
    ('Integration','AXI4 bursts · APB4 peripherals','DMA · Clock-domain crossings'),
    ('Verification','UVM · Differential tests · Formal','Scan ATPG · ECC fault injection'),
    ('Implementation','Yosys · OpenSTA · OpenROAD','Python · Tcl automation')
]


def practice(small):
    d=Drawing(400 if small else 840,396 if small else 220,'Engineering practice','#edf3f6')
    icons=['M0 0h26v26H0z M5 5h7v16H5z M16 5h5v7h-5z M16 17h5v4h-5z',
           'M0 6h28l-6 -6m6 6l-6 6 M28 20H0l6 -6m-6 6l6 6',
           'M0 18h6V4h9v14h9V4h5 M0 26h30',
           'M0 0h26v26H0z M0 10h16V0 M10 10v16 M17 17h9']
    for i,(title,l1,l2) in enumerate(skills):
        x=20 if small else 26+(i%2)*421
        y=30+(i*97 if small else 6+(i//2)*102)
        d.parts.append(f'<g transform="translate({x} {y-9})">')
        d.line(icons[i],teal,2)
        d.parts.append('</g>')
        d.label(x+48,y,title,19,navy,700,-.3)
        d.label(x+48,y+25,l1,16,steel)
        d.label(x+48,y+46,l2,16,steel)
    d.save('assets/banners/practice'+('-small' if small else '')+'.svg')


# Approximate a 680px README column in GitHub's single- and two-column layouts.
COMPACT_MEDIA = '(max-width: 743px), (min-width: 768px) and (max-width: 1079px)'


def picture(path,alt,width=100,small=None):
    small=small or path+'-small'
    if path=='banners/profile':
        small+='-studies'
    if path in ('banners/profile','projects/quad','projects/edge'):
        path+='-studies'
    return (f'<picture><source media="{COMPACT_MEDIA}" srcset="assets/{small}.svg">'
            f'<img width="{width}%" src="assets/{path}.svg" alt="{escape(alt)}"></picture>')


def gallery(charts=False):
    if charts:
        return '<p align="center">'+' '.join(
            f'<a href="{evidence(k)}"><img width="48%" src="assets/charts/{k}.svg" alt="{chart_text[k]}"></a>'
            for k in chart_text)+'</p>'
    cards=[]
    for k,pct in widths.items():
        alt=projects[k]['title']+' · '+' '.join(features[k])
        cards.append(f'<a href="{repo(k)}">'+picture('projects/'+k,alt,pct)+'</a>')
    return '\n\n'.join('<p align="center">'+' '.join(cards[i:i+2])+'</p>' for i in (0,2))


chart_text = {
    'dma': 'Pravaha RTL cycles, single vs dual bank, four seeds and 816 bytes total. %s vs %s.' % tuple(m['dma']),
    'int8': 'INT8 post-route estimated mW, baseline vs isolated, 256 sparse packets. %s vs %s.' % tuple(m['int8'])
}
hardware = ('[Artix-7 calculator](projects/artix.md) · [Krishibodh automation](projects/krishibodh.md) · '
            '[ESP32 and MQTT prototype](projects/iot.md)')


def profile():
    put('README.md', f"""
<p>{picture('banners/profile','Nitishkumar Patil · '+tagline+' · '+degree+' · '+place,100,'banners/mobile')}</p>

I’m a final-year ECE student at MVJ College of Engineering, Bengaluru. I design RISC-V systems in SystemVerilog and use differential testing, formal proofs and physical design reports to evaluate trade-offs.

**Seeking RTL design and verification internships and 2027 graduate roles.**

[LinkedIn](https://linkedin.com/in/nitish-patil0314) · [All {len({p['repo'] for p in projects.values() if p['domain'] != 'Other software'})} VLSI and EDA repositories](docs/projects.md) · [Reproduction guide](verification.md)

## Selected work

<p>{picture('banners/results',' · '.join(v[1]+' '+v[2] for v in features.values()))}</p>

{gallery()}

**Evidence**  ·  {linked('quad','Worker scaling')}  ·  {linked('edge','Iris scores')}  ·  {linked('cache','Cache sweep')}  ·  {linked('lens','Source manifest')}

## Design trade-offs

{gallery(True)}

**DMA throughput.** Overlapping reads and writes in Pravaha cut total cycles from {m['dma'][0]:,} to {m['dma'][1]:,} across four backpressure seeds. Both designs moved 816 bytes. [See the AXI transfers]({evidence('dma','trace')}).

**INT8 power.** I’d keep the baseline for this sparse workload. Operand isolation raised estimated power by {100*(m['int8'][1]/m['int8'][0]-1):.2f}% with both tiles routed in Nangate45 at 10 ns. [See the SiliconLens comparison budget]({evidence('lens','trace')}).

## Engineering practice

<p>{picture('banners/practice',' · '.join(' / '.join(section) for section in skills))}</p>

[Browse all projects and results](docs/projects.md) · {linked('vip','AXI4 test plan')} · {linked('async','FIFO proofs')} · {linked('ecc','ECC fault tests')}

## Explore by topic

**Processor and memory** · [RV32I branch prediction]({repo('cpu')}) · [Sv32 MMU]({repo('mmu')}) · [JTAG debug]({repo('debug')})

**Interconnect** · [NoC router]({repo('noc')}) · [AXI4 crossbar]({repo('xbar')}) · [Pravaha DMA]({repo('dma')}) · [Round-robin arbiter]({repo('arb')})

**Peripherals** · [AXI4-Lite to APB4]({repo('apb')}) · [Interrupt controller]({repo('irq')})

**Verification and FIFOs** · [AXI4 UVM VIP]({repo('vip')}) · [Asynchronous FIFO]({repo('async')}) · [Synchronous FIFO]({repo('sync')})

**Test and reliability** · [Scan and ATPG]({repo('dft')}) · [SECDED ECC]({repo('ecc')}) · [SRAM BIST and BISR]({repo('sram')})

**Accelerators** · [INT8 inference]({repo('int8')}) · [AES-128]({repo('aes')})

### Debug and memory test

{linked('debug','Single-stepping a stalled RISC-V store','trace')} · {linked('sram','Repairing SRAM with a faulty spare','trace')} · {linked('dft','Scan fault coverage')}

### FPGA and embedded projects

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
        highlights = {
            'quad': f'{one:,} → {four:,} cycles ({one/four:.2f}×)',
            'edge': f'{count}/{total} bit-exact score vectors',
            'cache': f'{requests:,} requests across {configs} configurations',
            'lens': f"{m['sources']} repositories · {m['budget']}% power budget"
        }
        if key in highlights:
            note = f"**{highlights[key]}** · {note}"
        if key in chart_text:
            note += ' '+chart_text[key]
        lines.append(note)
        refs = [linked(key,'Results' if key!='lens' else 'Source manifest')]
        if p.get('trace'):
            refs.append(linked(key, 'Comparison settings' if key=='lens' else p['trace'].split('/')[-1],'trace'))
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
        for small in (False,True):
            cover(small)
            strip(small)
            practice(small)
            for key in features:
                panel(key,small)
        chart('dma','DMA transfer cycles',['Single bank','Two banks'],'RTL simulation · 816 bytes across four seeds','Cycles to completion · lower is better')
        chart('int8','INT8 tile power',['Baseline','Isolated'],'Post-route estimate · 256 sparse packets','mW · Nangate45 · 10 ns · gate VCD')
        banner('cache')
        profile()
        directory()
