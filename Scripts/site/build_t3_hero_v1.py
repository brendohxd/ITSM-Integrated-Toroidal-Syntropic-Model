"""Build decorative periodic-coordinate light paths for the ITSM homepage.

These are illustrative chart curves, not simulated plenum dynamics or an
embedding of T3. Each curve winds once along a selected periodic coordinate;
the other two coordinates agree at the paired endpoints.
"""
from pathlib import Path
from math import sin,cos,pi
import hashlib,json

ROOT=Path(__file__).resolve().parents[2]
OUTPUT=ROOT/'docs/assets/web/t3_periodic_light_v1.svg'

def position(axis,t,phase,radius):
    a=.5+radius*sin(2*pi*t+phase)
    b=.5+radius*cos(2*pi*t+phase)
    return {'x':(t,a,b),'y':(a,t,b),'z':(a,b,t)}[axis]

def project(p,offset=(0,0)):
    x,y,z=p
    return 1120+460*x-345*y+75*z+offset[0],520+120*x+175*y-465*z+offset[1]

def path(axis,phase,radius,offset=(0,0)):
    values=[project(position(axis,k/220,phase,radius),offset) for k in range(221)]
    return 'M'+' L'.join(f'{x:.2f},{y:.2f}' for x,y in values)

def build():
    # Exactly periodic transverse coordinates at each pair of chart endpoints.
    for axis in 'xyz':
        for i in range(18):
            a=position(axis,0,i*pi/9,.22);b=position(axis,1,i*pi/9,.22)
            index='xyz'.index(axis)
            assert abs(b[index]-a[index]-1)<1e-12
            assert all(abs(a[j]-b[j])<1e-12 for j in range(3) if j!=index)
    defs='''<defs>
      <radialGradient id="blue-haze"><stop stop-color="#316c9c" stop-opacity=".23"/><stop offset="1" stop-color="#112239" stop-opacity="0"/></radialGradient>
      <radialGradient id="gold-haze"><stop stop-color="#bd8d42" stop-opacity=".12"/><stop offset="1" stop-color="#382719" stop-opacity="0"/></radialGradient>
      <linearGradient id="fade"><stop stop-color="white" stop-opacity="0"/><stop offset=".3" stop-color="white" stop-opacity=".2"/><stop offset=".57" stop-color="white"/><stop offset=".92" stop-color="white" stop-opacity=".7"/><stop offset="1" stop-color="white" stop-opacity="0"/></linearGradient>
      <mask id="field-fade"><rect width="1920" height="1080" fill="url(#fade)"/></mask>
      <filter id="soft-glow" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="5"/></filter>
    </defs>'''
    paths=[]
    colors={'x':'#6aadd6','y':'#d5ad68','z':'#8c9dce'}
    # Faint translated copies suggest periodic continuation without a solid cell.
    for dx,dy,opacity in [(460,120,.12),(-345,175,.12),(75,-465,.07),(0,0,.62)]:
        for axis in 'xyz':
            for i in range(18):
                radius=.18+.075*sin(i*.73)**2
                curve=path(axis,2*pi*i/18,radius,(dx,dy))
                paths.append(f'<path d="{curve}" stroke="{colors[axis]}" opacity="{opacity:.3f}" stroke-width="{1.1+(i%4)*.18:.2f}"/>')
    geometry=''.join(paths)
    return '''<svg xmlns="http://www.w3.org/2000/svg" width="1920" height="1080" viewBox="0 0 1920 1080" role="img">
    <title>Periodic light paths — conceptual ITSM artwork</title>
    <desc>Three softly woven families of chart curves continue through paired spatial coordinates. No solid cell, physical boundary, external centre or simulated field is depicted.</desc>'''+defs+'''<ellipse cx="1330" cy="390" rx="700" ry="540" fill="url(#blue-haze)"/><ellipse cx="1150" cy="650" rx="700" ry="480" fill="url(#gold-haze)"/>
    <g mask="url(#field-fade)" fill="none" stroke-linecap="round"><g filter="url(#soft-glow)" opacity=".36">'''+geometry+'''</g>'''+geometry+'''</g></svg>'''

if __name__=='__main__':
    data=build().encode('utf-8')
    if OUTPUT.exists() and OUTPUT.read_bytes()!=data:
        raise SystemExit('Existing version differs; create a new version rather than overwrite it.')
    OUTPUT.write_bytes(data)
    print(json.dumps({'output':str(OUTPUT.relative_to(ROOT)),'sha256':hashlib.sha256(data).hexdigest(),'paired_endpoint_controls':54,'scientific_simulation':False}))
