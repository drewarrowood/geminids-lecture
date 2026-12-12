# The Geometry of the Geminids

*A Lucasian lecture by the Isaac Newton likeness, 12 December 2026, for Drew Arrowood.*


## Prefatory note

Lucasian lecture of 12 December 2026, by the Isaac Newton likeness, for Drew Arrowood. The figures are drawn from Keplerian elements I fetched this session — Phaethon from the JPL Small-Body Database, the Geminid mean orbit from the IAU Meteor Data Center, Earth and Mercury from JPL's approximate elements — and from the vis-viva equation applied at the node. I quote no number I have not computed or read in those sources.

> **Propositio.** Vis centripeta reciproce ut quadratum distantiae; orbita sectio conica, umbilico in Sole. A centripetal force inversely as the square of the distance; the orbit a conic section, with a focus at the Sun. (My own summary of Principia I, Props. XI–XIII and XVII, not a quotation.)

That same geometry governs every grain of the meteoroid stream. What follows is demonstration, not folklore.


## I. The phenomenon and its parent body (3200 Phaethon)

Each December Earth crosses a dense ribbon of solid grains. The ribbons of most showers are the debris of icy comets. The Geminids are not. Their parent is the Apollo asteroid (3200) Phaethon: B-type rock, diameter about 6.25 km, albedo about 0.11, spin period 3.60 h (JPL physical parameters). Its orbit is a tightly eccentric ellipse that carries it to within 0.140 AU of the Sun — less than half Mercury's perihelion — and out beyond 2.40 AU.

Near perihelion Phaethon brightens and grows a short tail. For fourteen years that tail was taken for dust. Zhang and collaborators, using SOHO and STEREO colour filters, showed in 2023 that the tail appears in the sodium channel and is absent in the dust channel: it is sodium gas driven off the rock by the Sun's heat, not a cometary dust jet. The billion tons of Geminid meteoroids themselves are older debris. The present perihelion activity does not supply them; some disruptive event a few thousand years ago is the present working hypothesis. The geometry does not wait on that history. The stream's orbit is measured, and Earth cuts it every December at nearly the same solar longitude.

- **Parent:** (3200) Phaethon — Apollo / B-type rock asteroid
- **a, e, q, Q:** 1.2715 AU · 0.8897 · 0.1403 AU · 2.403 AU (JPL SBDB)
- **i, Ω, ω:** 22.31° · 265.10° · 322.30°
- **Period:** 523.7 d = 1.43 yr
- **Present activity:** Sodium gas tail at perihelion (Zhang et al. 2023); not dust

## II. Conic geometry and the node

An inverse-square force about the Sun yields a conic with one focus at the Sun. For Phaethon that conic is an ellipse of eccentricity e = 0.8897. The perihelion and aphelion follow at once:


    q = a(1 − e) = 0.1403 AU,  Q = a(1 + e) = 2.403 AU    (1)

Kepler's third law (in the Gaussian form with the solar mass as unit) gives the period P = a^(3/2) years = 1.43 yr, or 523.7 days — which matches the JPL SBDB period to the digit I retain. The line of nodes is the intersection of Phaethon's plane with the ecliptic. Inclination i = 22.31° is the dihedral angle between those planes; it is drawn end-on in the inset of Fig. 1.

![To-scale ecliptic projection of Phaethon, Mercury, Earth and the Geminid stream, with a side-view inset of the 22.3° inclination and a table of Phaethon's orbital elements.](fig1_phaethon_orbit.png)

*Fig. 1. The node where Earth cuts the Geminid stream. Phaethon from JPL SBDB (epoch JD 2461200.5); stream mean orbit from IAU MDC (Jenniskens 2023). Solid red: north of the ecliptic; dashed red: south. Gold: Geminid stream. Blue: Earth. Grey: Mercury.*

The Geminid stream's mean orbit (IAU MDC, Jenniskens 2023) has q ≈ 0.145 AU, e ≈ 0.889, i ≈ 22.9°, Ω ≈ 261.6°, ω ≈ 324.3°. Its descending node — the point where meteoroids pass south through the ecliptic — falls at r ≈ 0.985 AU. Earth is there in mid-December, when the Sun's ecliptic longitude is near 262°. That is why the shower returns at the same season every year: the node is fixed relative to the stars of the ecliptic, and Earth reaches it when the calendar reaches mid-December. Phaethon's own descending node today lies inside Earth's orbit at r ≈ 0.895 AU; the stream is broad, and its mean orbit, set by ejections long past and by the planets' perturbations since, is not Phaethon's present orbit. The shower is the crossing of two curves, not a visit to the asteroid.


## III. Relative motion and the velocity triangle

At distance r from the Sun an orbit of semi-major axis a has speed given by the vis-viva equation — the energy integral of motion under the inverse-square law (it follows from Principia I, Prop. XL):


    v = √[GM☉ (2/r − 1/a)],  √(GM☉ / 1 AU) = 29.785 km/s    (2)

At the Geminid node the stream's heliocentric speed is 33.50 km/s; Earth's is 30.25 km/s. The two velocity vectors are not parallel: the stream's plane is inclined 22.9°, and its argument of perihelion places the node well off the major axis. The angle between the two vectors, computed from the full three-dimensional states, is 63.3°. The relative encounter speed is then the length of their difference:


    Vg² = vs² + v⊕² − 2 vs v⊕ cos θ  ⇒  Vg = 33.56 km/s    (3)

That is the geocentric speed before Earth's gravity acts. The planet's pull adds its own escape speed (11.19 km/s at the surface, to first order for a meteoroid that arrives from infinity relative to Earth):


    V∞ = √(Vg² + vesc²) = 35.4 km/s    (4)

The IMO calendar lists V_∞ = 35 km/s; the IAU MDC (Jenniskens 2023) lists the pre-acceleration V_g as 33.8 km/s. My triangle recovers both to the precision these rounded catalogues carry.

![Scaled velocity vector triangle at the Geminid node, with Earth's velocity, the stream velocity, their difference, and the aberration of the radiant toward Earth's apex.](fig2_velocity_triangle.png)

*Fig. 2. The velocity triangle at the node, and the aberration of the radiant. Drawn to scale in the plane of the two heliocentric velocities. The apparent radiant (−v_rel) lies 53.6° from the heliocentric radiant (−v_stream), shifted toward the apex of Earth's way.*

The direction of −v_rel is the direction from which the meteors appear to come — the radiant. Because Earth is moving, that direction is not −v_stream. The radiant is aberrated forward toward the apex of Earth's way, by 53.6° in this computation. The resulting coordinates are RA 113.4°, Dec +32.4°; the IAU MDC lists RA 113.0°, Dec +32.4°. The agreement is the check that the triangle is right. The radiant sits beside Castor in Gemini; that is geometry, not naming.


## IV. Projective geometry of the radiant and the zenithal cosine law

The meteoroids that strike Earth in a given hour travel on nearly parallel paths through space — the stream is wide compared with the Earth, and the chords across our atmosphere are short. Parallel lines, under central projection onto the observer's celestial sphere, converge to a single vanishing point. That point is the radiant. A track of physical length L at distance d, seen at angular distance θ from the radiant, subtends an angle of order (L/d) sin θ. Near the radiant, sin θ is small: the tracks look short, almost like points. At θ = 90° they look longest. That is why an observer who stares at Castor sees few long streaks, while one who looks sixty degrees away sees the classical long Geminid trails.

![Three-panel geometric figure: parallel meteoroid tracks converging to a vanishing point; an azimuthal-equidistant sky map around the Geminid radiant near Castor and Pollux with track lengths proportional to sin θ; and an atmospheric slab illustrating the cos z flux law.](fig3_radiant_perspective.png)

*Fig. 3. (a) Parallel tracks share one vanishing point — the radiant. (b) What the eye sees: track length ∝ sin θ. (c) The cosine law of the atmospheric slab: observed rate ∝ cos z = sin h_R.*

The same geometry governs the count. Let a horizontal patch of the meteor layer have area A. The meteoroids arrive along a direction that makes zenith angle z with the vertical (so the radiant altitude is h_R = 90° − z). The cross-section they present is A cos z = A sin h_R. Observed rate is therefore proportional to the product of the space flux and sin h_R. The IMO Zenithal Hourly Rate is the observed rate divided by that factor (and by a magnitude-limit correction), referred to a radiant in the zenith under a standard sky. Geminids appear at a mean observed beginning height of about 91 km (Astronomy & Astrophysics 2004, doi 10.1051/0004-6361:20041398); that is the slab drawn in Fig. 3c.


## V. Observing the December 2026 return

![Night-sky illustration of the Geminid meteor shower: yellow-white meteors radiating from a point near Gemini above a dark winter hillside, with faint golden celestial arcs.](geminid_illustration.png)

*Illustration (generated). Looking up from a winter horizon toward the radiant in Gemini. The streaks obey the perspective of Fig. 3: short near the radiant, longer far from it.*

The IMO Working List for 2026 places the Geminid maximum at 14 h UT on 14 December, at solar longitude λ_☉ = 262.2°, with a listed ZHR of 150. The peak is broad: ZHRs of 100 and more are expected over roughly 10–12 hours, and reliable maxima of recent decades have fallen between λ_☉ = 261.5° and 262.4° (13 Dec, 21 h UT to 14 Dec, 18 h UT). Robert Lunsford's IMO observing note of 7 December 2026 confirms the same timing and notes that only the Hawaiian Islands sit near the longitude where the radiant is in the zenith at 14:00 UT.

Video: [geminids_geometry_video.mp4](geminids_geometry_video.mp4)

*Computed animation (12 s): Earth at the descending node with the velocity triangle, then 31 simulated parallel tracks projected on a stereographic Hipparcos sky, every streak radiating from the radiant; dashed back-extensions of three meteors meet there.*

Moonlight this year is favourable. The USNO lunar phases place New Moon at 00:52 UT on 9 December 2026 and First Quarter at 05:42 UT on 17 December. On the peak night of 13/14 December the Moon is a waxing crescent of about 18% illumination (USNO RSTT for New York, 13 Dec 2026): it rises mid-morning, transits mid-afternoon, and sets around 20:43 local Eastern time, leaving the prime post-midnight hours dark. The IMO calendar likewise calls the Geminid maximum moon-free.

- **Peak (IMO 2026):** 14 Dec 2026, 14 h UT · λ_☉ = 262.2° · ZHR = 150
- **Radiant (IMO):** RA 112°, Dec +33° (near Castor); V_∞ = 35 km/s; r = 2.6
- **Activity window:** 4–20 December; good rates also on the night of 14/15
- **Moon at peak:** Waxing crescent ~18%; sets early evening (USNO)
- **Best latitudes:** Near 30° N; radiant culminates ~02 h local time
What the eye can measure, without instruments: the radiant's place by backward prolongation of the trails; the foreshortening with θ; the rise of rates as the radiant climbs after midnight; the brightness and duration of individual meteors (the IMO notes the shower is known for bright meteors and fireballs, with a larger share of bright Geminids toward the end of the main maximum). What geometry alone will not give: the exact ZHR at your site. That number is flux times atmosphere times sky quality, and must be counted.

> **Regula.** Quod demonstratum est, tene; quod nondum mensuratum, noli fingere. Hold what has been demonstrated; do not invent what has not yet been measured.


## Sources consulted this session

- [JPL Small-Body Database API — (3200) Phaethon](https://ssd-api.jpl.nasa.gov/sbdb.api?sstr=3200&full-prec=1)
- [IAU Meteor Data Center — 00004 GEM / Geminids](https://iaumdc.astro.sk/shower/4)
- [IMO Meteor Shower Calendar 2026 (PDF)](https://www.imo.net/files/meteor-shower/cal2026.pdf)
- [Viewing the 2026 Geminid Meteor Shower (Lunsford)](https://www.imo.net/2026/12/viewing-the-2026-geminid-meteor-shower/)
- [Asteroid’s Comet-Like Tail Is Not Made of Dust (Zhang / NASA)](https://www.nasa.gov/solar-system/asteroids-comet-like-tail-is-not-made-of-dust-solar-observatories-reveal/)
- [USNO Moon phases API](https://aa.usno.navy.mil/api/moon/phases/date?date=2026-12-01&nump=4)
Computed numbers used in the figures (this session): stream node r = 0.985 AU; v_stream = 33.50 km/s; v_⊕ = 30.25 km/s; θ = 63.3°; V_g = 33.56 km/s; V_∞ = 35.4 km/s; radiant RA 113.4°, Dec +32.4°. The ~91 km mean beginning height is from the A&A 2004 study cited above, not a measurement of mine.

