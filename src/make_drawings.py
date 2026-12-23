"""Draws src/timetable.html (four shows a night) and src/hum.html (the binaural hum). Run from the repo root."""
import math
X=lambda m: 118+(m-300)*(762/360)  # minutes from noon; 300 = 5 pm, 660 = 11 pm
SHOWS=(330,390,450,510)            # into the tree at 5:30, 6:30, 7:30, 8:30; tickets are half an hour earlier
o=['<div class="art timetable"><svg viewBox="0 0 900 372" role="img" aria-label="Timetable: four shows with tickets for 5, 6, 7 and 8 pm. Each has half an hour in the pool room, 45 minutes in the tree room, a waking in the shadow of the dawn room, then as long as they like in the New Awakening Bar">',
'<style>.timetable svg{display:block;width:100%;height:auto}.timetable text{font-family:"Zen Kaku Gothic New",sans-serif;fill:#f1eadc}.timetable .nowl{animation:tt 18s linear infinite}@keyframes tt{from{transform:translateX(0)}to{transform:translateX(762px)}}@media(prefers-reduced-motion:reduce){.timetable .nowl{animation:none}}</style><rect width="900" height="372" fill="#050403"/>']
for h in range(5,12):
    x=X(h*60); o.append(f'<line x1="{x:.0f}" y1="42" x2="{x:.0f}" y2="352" stroke="#f1eadc" stroke-opacity=".12"/><text x="{min(x,874):.0f}" y="28" text-anchor="middle" font-size="15" opacity=".7">{h} pm</text>')
for n,y in (('pool',58),('tree',122),('dawn',186),('bar',250)): o.append(f'<text x="14" y="{y+30}" font-size="16" letter-spacing="1">{n}</text>')
def blk(a,b,y,h,c,op,txt='',fs=15):
    r=f'<rect x="{X(a)+1.5:.1f}" y="{y}" width="{X(b)-X(a)-3:.1f}" height="{h}" rx="4" fill="{c}" fill-opacity="{op}" stroke="{c}" stroke-opacity=".9"/>'
    if txt: r+=f'<text x="{(X(a)+X(b))/2:.1f}" y="{y+h/2+5:.1f}" text-anchor="middle" font-size="{fs}" style="fill:#fff6e2">{txt}</text>'
    return r
for k,S in enumerate(SHOWS):
    c=('#f2c14e','#d9583f','#d8c9a6','#b98a5a')[k]
    o+=[blk(S-30,S,58,48,c,.22,f'{(S-30)//60} pm'),blk(S,S+20,122,48,c,.12,'in',13),blk(S+20,S+45,122,48,c,.42,'dream',14),blk(S+50,S+60,186,48,c,.75),blk(S+60,630,246+k*27,23,c,.22,'as long as they like' if k==0 else '')]
o.append('<line class="nowl" x1="118" y1="42" x2="118" y2="352" stroke="#ffe2a0" stroke-width="2"/></svg></div>')
open('src/timetable.html','w').write('\n'.join(o))
def wave(beat,y,amp=20):
    return 'M'+' L'.join(f'{250+i} {y+amp*abs(math.sin(math.pi*beat*i/600))*math.sin(2*math.pi*70*i/600):.1f}' for i in range(601))
h=['<div class="art hum"><svg viewBox="0 0 900 250" role="img" aria-label="Three slow pulses: theta in the pool room, a slower delta in the tree room, and a faster alpha and theta crossover in the shadow of the dawn room"><style>.hum svg{display:block;width:100%;height:auto}.hum text{font-family:"Zen Kaku Gothic New",sans-serif;fill:#f1eadc}.hum path{fill:none;stroke-width:1.3}</style><rect width="900" height="250" fill="#050403"/>']
for n,w,bt,y,c in (('pool room','theta',6,50,'#f2c14e'),('tree room','delta',2,125,'#d9583f'),('dawn room','alpha and theta',8,200,'#ffe2a0')):
    h.append(f'<text x="28" y="{y-2}" font-size="19">{n}</text><text x="28" y="{y+20}" font-size="15" opacity=".65">{w}</text><path d="{wave(bt,y)}" stroke="{c}"/>')
h.append('</svg></div>'); open('src/hum.html','w').write('\n'.join(h))
