# one-point-perspective hall: frames shrink toward a vanishing point, each holding the same lantern and sitters
import math
W,H,cx,cy=900,380,450,176
o=[]
o.append(f'<div class="art mirrorhall"><svg viewBox="0 0 {W} {H}" role="img" aria-label="The liminal hallway: a dim, foggy passage lined with mirrors, people on low benches along both sides, and one gold lantern repeating smaller and smaller into the distance">')
o.append('''<defs><radialGradient id="mhg"><stop offset="0" stop-color="#ffe2a0" stop-opacity=".95"/><stop offset=".25" stop-color="#f2c14e" stop-opacity=".45"/><stop offset="1" stop-color="#f2c14e" stop-opacity="0"/></radialGradient>
<g id="mhsit"><circle cx="0" cy="-47" r="9"/><path d="M-12 0 L-13 -26 Q-12 -38 0 -38 Q12 -38 13 -26 L13 -14 L25 -12 L26 14 L18 14 L17 -3 L-2 0 Z"/></g></defs>
<style>.mirrorhall svg{display:block;width:100%;height:auto}.mirrorhall .g{animation:mh 3.7s ease-out infinite}@keyframes mh{0%{opacity:1}35%,100%{opacity:.5}}@media(prefers-reduced-motion:reduce){.mirrorhall .g{animation:none}}</style>
<rect width="900" height="380" fill="#050403"/>''')
n=11; scales=[.72**i for i in range(n)]
def box(s): return cx-430*s, cy-172*s, cx+430*s, cy+196*s
for i in range(n-1):
    a=box(scales[i]); b=box(scales[i+1]); f=max(.12,1-.085*i)
    # side mirrors, ceiling, floor
    for pts,c,al in (((a[0],a[1],b[0],b[1],b[0],b[3],a[0],a[3]),'#1c2326',.75),((a[2],a[1],b[2],b[1],b[2],b[3],a[2],a[3]),'#1c2326',.75),((a[0],a[1],a[2],a[1],b[2],b[1],b[0],b[1]),'#0d0b0a',1),((a[0],a[3],a[2],a[3],b[2],b[3],b[0],b[3]),'#17110b',1)):
        p=' '.join(f'{pts[k]:.1f},{pts[k+1]:.1f}' for k in range(0,8,2))
        o.append(f'<polygon points="{p}" fill="{c}" fill-opacity="{al*f:.2f}" stroke="#d9a441" stroke-opacity="{.32*f:.2f}" stroke-width="{max(.5,1.6*scales[i]):.2f}"/>')
for i in reversed(range(n-1)):
    s=scales[i]*.86; f=max(.2,1-.08*i); d=i*.09
    ly=cy-128*s
    o.append(f'<g class="g" style="animation-delay:{d:.2f}s"><circle cx="{cx}" cy="{ly:.1f}" r="{58*s:.1f}" fill="url(#mhg)" opacity="{f:.2f}"/><rect x="{cx-8*s:.1f}" y="{ly-10*s:.1f}" width="{16*s:.1f}" height="{20*s:.1f}" rx="{5*s:.1f}" fill="#ffd676" opacity="{f:.2f}"/></g>')
    if i<7:
        for sd in (-1,1):
            bx=cx+sd*300*s; by=cy+128*s
            o.append(f'<g opacity="{f:.2f}"><rect x="{min(bx-sd*46*s,bx+sd*46*s):.1f}" y="{by:.1f}" width="{92*s:.1f}" height="{9*s:.1f}" fill="#3a2717"/>')
            for off in ((-24,24) if sd<0 else (-20,)):
                o.append(f'<use href="#mhsit" transform="translate({bx+off*s:.1f} {by:.1f}) scale({-sd*s:.3f} {s:.3f})" fill="#0b0908" stroke="#e0a94a" stroke-opacity=".55" stroke-width="1.2"/>')
            o.append('</g>')
o.append('''<defs><filter id="mhb" x="-30%" y="-60%" width="160%" height="220%"><feGaussianBlur stdDeviation="26"/></filter><radialGradient id="mhz"><stop offset="0" stop-color="#e9cf95" stop-opacity=".30"/><stop offset=".55" stop-color="#b9a98a" stop-opacity=".12"/><stop offset="1" stop-color="#b9a98a" stop-opacity="0"/></radialGradient></defs>
<ellipse cx="450" cy="172" rx="330" ry="150" fill="url(#mhz)"/>
<g filter="url(#mhb)" class="mhdrift"><ellipse cx="300" cy="322" rx="260" ry="26" fill="#cdbf9f" opacity=".20"/><ellipse cx="640" cy="334" rx="280" ry="24" fill="#cdbf9f" opacity=".18"/><ellipse cx="450" cy="232" rx="190" ry="20" fill="#e6cf9c" opacity=".20"/></g>
<style>.mhdrift{animation:mhd 16s ease-in-out infinite alternate}@keyframes mhd{from{transform:translateX(-26px)}to{transform:translateX(26px)}}@media(prefers-reduced-motion:reduce){.mhdrift{animation:none}}</style>''')
o.append('</svg></div>')
open('/tmp/mirror_svg.html','w').write('\n'.join(o))
