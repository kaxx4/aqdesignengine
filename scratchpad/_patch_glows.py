"""Fix two glow bugs found on the element export sheet (2026-11-30):
1. sn_kit2.facet_star: every star defined the SAME filter id 'isoft2' with its own blur, so the first
   star's blur won for all, and the small highlight dot shared a blur sized for the whole star; the blur
   overran the dot's filter region and painted a hard SQUARE. Now: per-star ids, and the dot gets its own blur.
2. sn_kit3.holo_star / gem: the halo was a white disc blurred by the fixed 7px 'isoft', which on a big
   element is just a hard grey disc. Now a radial gradient that fades to nothing at any size."""
import os
E = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "engine")

f = os.path.join(E, "sn_kit2.py"); s = open(f, encoding="utf-8").read()
old_a = """    glow_html = (f'<circle cx="{cx}" cy="{cy}" r="{R*0.9}" fill="{color}" opacity=".45" filter="url(#isoft2)"/>' if glow else "")
    fl = f'style="filter:blur({blur}px)"' if blur else ""
    p.svg(0, 0, W, p.H, f'<defs><filter id="isoft2" x="-60%" y="-60%" width="220%" height="220%"><feGaussianBlur stdDeviation="{R*0.35:.0f}"/></filter></defs>'
          f'<g {fl}>{glow_html}<g filter="url(#grainS)">{body}</g>'
          f'<circle cx="{cx - R*0.18:.0f}" cy="{cy - R*0.2:.0f}" r="{R*0.12:.0f}" fill="#fff" opacity=".9" filter="url(#isoft2)"/></g>', z=z, tag="decor")"""
new_a = """    gb, hb = p.id("fsg"), p.id("fsh")          # per-star filter ids: a shared id makes the first star's blur win
    glow_html = (f'<circle cx="{cx}" cy="{cy}" r="{R*0.9}" fill="{color}" opacity=".45" filter="url(#{gb})"/>' if glow else "")
    fl = f'style="filter:blur({blur}px)"' if blur else ""
    p.svg(0, 0, W, p.H, f'<defs><filter id="{gb}" x="-100%" y="-100%" width="300%" height="300%"><feGaussianBlur stdDeviation="{R*0.3:.0f}"/></filter>'
          f'<filter id="{hb}" x="-150%" y="-150%" width="400%" height="400%"><feGaussianBlur stdDeviation="{R*0.06:.0f}"/></filter></defs>'
          f'<g {fl}>{glow_html}<g filter="url(#grainS)">{body}</g>'
          f'<circle cx="{cx - R*0.18:.0f}" cy="{cy - R*0.2:.0f}" r="{R*0.1:.0f}" fill="#fff" opacity=".85" filter="url(#{hb})"/></g>', z=z, tag="decor")"""
assert old_a in s; s = s.replace(old_a, new_a); open(f, "w", encoding="utf-8").write(s)

f = os.path.join(E, "sn_kit3.py"); s = open(f, encoding="utf-8").read()
old_g = """f'<ellipse cx="{cx}" cy="{cy}" rx="{w*0.8:.0f}" ry="{h*0.6:.0f}" fill="#BFEFFF" opacity=".35" filter="url(#isoft)"/>'"""
new_g = """f'<radialGradient id="{gid}h"><stop offset="0" stop-color="#BFEFFF" stop-opacity=".5"/><stop offset="1" stop-color="#BFEFFF" stop-opacity="0"/></radialGradient>'
            f'<ellipse cx="{cx}" cy="{cy}" rx="{w*0.95:.0f}" ry="{h*0.7:.0f}" fill="url(#{gid}h)"/>'"""
old_h = """f'<defs>{_holo_defs(gid)}</defs><circle cx="{cx}" cy="{cy}" r="{R*1.1}" fill="#fff" opacity=".35" filter="url(#isoft)"/>'"""
new_h = """f'<defs>{_holo_defs(gid)}<radialGradient id="{gid}h"><stop offset="0" stop-color="#fff" stop-opacity=".45"/>'
          f'<stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient></defs><circle cx="{cx}" cy="{cy}" r="{R*1.2}" fill="url(#{gid}h)"/>'"""
assert old_g in s and old_h in s
s = s.replace(old_g, new_g).replace(old_h, new_h); open(f, "w", encoding="utf-8").write(s)
print("patched")
