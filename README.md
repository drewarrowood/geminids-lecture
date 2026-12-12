# The Geometry of the Geminids

A lecture (in the voice of the Isaac Newton likeness, for Drew Arrowood) on the December 2026 Geminid meteor shower: (3200) Phaethon's eccentric ellipse, the velocity triangle at the node, the radiant as a vanishing point, and the cosine law of the atmospheric slab.

**Live page:** https://drewarrowood.github.io/geminids-lecture/

## Contents

| Path | What |
|---|---|
| `index.html` | Self-contained static page (no build step, no CDN) |
| `figures/fig1_phaethon_orbit.png` | Ecliptic projection: Sun, Mercury, Earth, Phaethon, the stream's node, inclination inset |
| `figures/fig2_velocity_triangle.png` | Vis-viva, v_rel = v_stream - v_Earth, aberration of the radiant |
| `figures/fig3_radiant_perspective.png` | Vanishing point, sin(theta) foreshortening, cos(z) slab law |
| `figures/geminid_illustration.png` | AI-generated illustration (decoration, not data) |
| `media/geminids_geometry_video.mp4` | 12 s computed animation, 1280x720, 30 fps, H.264 |
| `scripts/` | Everything needed to reproduce the figures and the animation |

## Reproducing

The scripts use absolute paths under `/workspace/geminids/`; copy `scripts/*.py` and `computed.json` there (or edit the paths).

```
python3 compute.py            # vis-viva, velocity triangle, radiant -> computed.json
python3 figs12.py             # fig 1 and fig 2
python3 fig3.py               # fig 3
# star data for the animation (Hipparcos, via d3-celestial, BSD-3):
curl -L -o stars6.json     https://raw.githubusercontent.com/ofrohn/d3-celestial/master/data/stars.6.json
curl -L -o starnames.json  https://raw.githubusercontent.com/ofrohn/d3-celestial/master/data/starnames.json
python3 make_geometry_video.py out.mp4     # needs ffmpeg with libx264
python3 build_html.py          # rebuild index.html from geminids_lecture.md + template.html (run from the repo root as scripts/build_html.py)
```

## Data and method

* Phaethon: JPL Small-Body Database (epoch JD 2461200.5): a = 1.2715 AU, e = 0.8897, q = 0.1403 AU, Q = 2.403 AU, i = 22.31 deg, P = 523.7 d.
* Stream mean orbit and radiant: IAU Meteor Data Center, shower 00004 GEM (Jenniskens 2023). Peak and ZHR: International Meteor Organization 2026 calendar. Moon: US Naval Observatory.
* Earth and Mercury: JPL approximate Keplerian elements (J2000 ecliptic).
* Computed here: stream speed at the node 33.50 km/s, Earth 30.25 km/s, angle 63.3 deg, V_g = 33.56 km/s, V_inf = 35.4 km/s (adding the 11.19 km/s escape speed in quadrature), radiant RA 113.4 deg, Dec +32.4 deg.
* Animation, scene II: 31 parallel tracks in an ablation layer near 84-100 km, observer 40.7 N with the radiant about 61 deg high, projected onto a stereographic sky centred on the radiant (RA 113.0, Dec +32.4). Every streak lies on a line through the radiant to numerical precision (max deviation 4e-15 in plot units). Meteor motion is slowed 3x. The tracks are a simulation, not observations. Scene I is time-compressed.
