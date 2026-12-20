C='M235.9 154.7A86 86 0 1 0 235.9 265.3';G='M407.9 154.7A86 86 0 1 0 428 210H360';CR='M170 170V250M146 196H194'
T='translate(256 256) scale(.98) translate(-256 -210)'
def svg(p,rounded=True,xmlns=False,attrs=''):
    clip=f'<clipPath id="{p}k"><rect width="512" height="512" rx="116"/></clipPath>' if rounded else ''
    g0=f'<g clip-path="url(#{p}k)">' if rounded else '<g>'
    x=' xmlns="http://www.w3.org/2000/svg"' if xmlns else ''
    return (f'<svg{x} viewBox="0 0 512 512"{attrs}><defs>{clip}'
     f'<linearGradient id="{p}g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ff7448"/><stop offset="1" stop-color="#ec4127"/></linearGradient>'
     f'<radialGradient id="{p}y" cx=".35" cy=".7" r=".8"><stop offset="0" stop-color="#ffd65a"/><stop offset="1" stop-color="#ffb52e"/></radialGradient>'
     f'<linearGradient id="{p}w" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".22"/><stop offset="1" stop-color="#fff" stop-opacity=".04"/></linearGradient>'
     f'<mask id="{p}m" maskUnits="userSpaceOnUse" x="0" y="0" width="512" height="512"><rect width="512" height="512" fill="#fff"/><path d="{G}" fill="none" stroke="#000" stroke-width="72" stroke-linecap="round" stroke-linejoin="round" transform="{T}"/></mask></defs>'
     f'{g0}<rect width="512" height="512" fill="url(#{p}g)"/><circle cx="470" cy="40" r="102" fill="url(#{p}y)"/><circle cx="40" cy="520" r="150" fill="url(#{p}w)"/></g>'
     f'<g mask="url(#{p}m)"><path d="{C}" fill="none" stroke="#fff" stroke-width="44" stroke-linecap="round" transform="{T}"/></g>'
     f'<path d="{G}" fill="none" stroke="#fff" stroke-width="44" stroke-linecap="round" stroke-linejoin="round" transform="{T}"/>'
     f'<path d="{CR}" stroke="#ffc83a" stroke-width="20" stroke-linecap="round" transform="{T}"/></svg>')
if __name__=='__main__':
    open('square.svg','w').write(svg('s',False,True))
    open('round.svg','w').write(svg('r',True,True))
