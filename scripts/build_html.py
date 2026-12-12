#!/usr/bin/env python3
"""Build index.html from the lecture text (geminids_lecture.md). Run from the repo root: python3 scripts/build_html.py"""
import re, html, pathlib
root=pathlib.Path(__file__).resolve().parent.parent
md=(root/"scripts"/"geminids_lecture.md").read_text(encoding="utf-8").split("\n")
def sub(t):
    t=re.sub(r"a\^\(([^)]+)\)",r"a<sup>\1</sup>",t)
    t=re.sub(r"(?<=[A-Za-z\u221e\u2295\u2609\u03bb])_(\{?[A-Za-z0-9\u2609\u2295\u221e,]{1,6}\}?)(?![A-Za-z0-9/.])",lambda m:"<sub>"+m.group(1).strip("{}")+"</sub>",t)
    return t
def inline(t,allow_sub=True):
    t=html.escape(t,quote=False)
    t=re.sub(r"\*\*(.+?)\*\*",r"<strong>\1</strong>",t)
    t=re.sub(r"(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])",r"<em>\1</em>",t)
    t=re.sub(r"\[([^\]]+)\]\((https?://[^)]+)\)",r'<a href="\2">\1</a>',t)
    if allow_sub and "http" not in t: t=sub(t)
    return t
out=[];i=0;sec_open=False;toc=[];secn=0;props=[]
def flush_props():
    global props
    if props:
        out.append('<dl class="props">'+"".join("<dt>%s</dt><dd>%s</dd>"%(inline(k),inline(v)) for k,v in props)+"</dl>"); props=[]
def figure(name,alt,cap,cls=""):
    out.append('<figure class="plate %s"><a href="figures/%s"><img src="figures/%s" alt="%s" loading="lazy"></a><figcaption>%s</figcaption></figure>'%(cls,name,name,html.escape(alt,quote=True),inline(cap)))
VIDEO_CAP=("Computed animation, 12 s (no camera, no photography). Scene I: Earth meets the stream at its descending node; "
 "v<sub>stream</sub> = 33.50, v<sub>Earth</sub> = 30.25, v<sub>rel</sub> = 33.56 km/s, V<sub>\u221e</sub> = 35.4 km/s with Earth\u2019s pull. "
 "Scene II: 31 parallel tracks in an ablation layer near 84\u2013100 km, seen from 40.7\u00b0 N on a stereographic Hipparcos sky; every streak lies on a line through the radiant "
 "(RA 113.0\u00b0, Dec +32.4\u00b0), and the dashed back-extensions of three meteors meet there. Meteor motion slowed 3\u00d7; the tracks are a simulation, not observations.")
sec_figs={"fig1_phaethon_orbit.png":"fig","fig2_velocity_triangle.png":"fig","fig3_radiant_perspective.png":"fig"}
pending=None
while i<len(md):
    ln=md[i]
    if ln.startswith("# "): title=ln[2:]
    elif ln.startswith("*A Lucasian"): byline=ln.strip("*")
    elif ln.startswith("## "):
        flush_props()
        if sec_open: out.append("</section>")
        secn+=1; h=ln[3:]; sid="s%d"%secn; toc.append((sid,h))
        out.append('<section id="%s"><h2>%s</h2>'%(sid,html.escape(h))); sec_open=True
    elif ln.startswith("- **"):
        m=re.match(r"- \*\*(.+?):\*\* (.+)",ln); props.append((m.group(1),m.group(2)))
    elif ln.startswith("- ["):
        m=re.match(r"- \[(.+?)\]\((.+?)\)",ln)
        if not out[-1].startswith("<ul class=\"src\">"): out.append('<ul class="src">')
        out.append('<li><a href="%s">%s</a></li>'%(m.group(2),html.escape(m.group(1))))
        if not md[i+1].startswith("- ["): out.append("</ul>")
    elif ln.startswith("    ") and ln.strip():
        flush_props()
        m=re.match(r"\s+(.+?)\s{2,}\((\d)\)\s*$",ln.replace("\u00a0"," "))
        eq=ln.strip(); num=""
        m=re.match(r"(.+?)\s+\((\d)\)$",eq)
        if m: eq,num=m.group(1),"("+m.group(2)+")"
        out.append('<div class="eq"><span>%s</span><b>%s</b></div>'%(html.escape(eq.replace("\u00a0"," ")),num))
    elif ln.startswith("!["):
        flush_props()
        m=re.match(r"!\[(.*?)\]\((.+?)\)",ln); cap=md[i+2].strip().strip("*") if md[i+2].startswith("*") else ""
        figure(m.group(2),m.group(1),cap,"wide" if "fig" in m.group(2) else ""); i+=2
    elif ln.startswith("Video:"):
        flush_props()
        out.append('<figure class="plate video"><video controls playsinline loop muted preload="metadata" poster="media/geminids_geometry_poster.jpg"><source src="media/geminids_geometry_video.mp4" type="video/mp4">Your browser cannot play this video; <a href="media/geminids_geometry_video.mp4">download it</a>.</video><figcaption>%s</figcaption></figure>'%VIDEO_CAP); i+=2
    elif ln.startswith("> "):
        flush_props()
        m=re.match(r"> \*\*(.+?)\*\* (.+)",ln); out.append('<aside class="rule"><strong>%s</strong> %s</aside>'%(html.escape(m.group(1)),inline(m.group(2))))
    elif ln.strip() and not ln.startswith("#"):
        flush_props()
        if ln.startswith("Computed numbers"): out.append('<p class="small">%s</p>'%inline(ln))
        else: out.append("<p>%s</p>"%inline(ln))
    i+=1
flush_props()
if sec_open: out.append("</section>")
nav="".join('<a href="#%s">%s</a>'%(a,html.escape(b)) for a,b in toc[:-1])
page=open(root/"scripts"/"template.html",encoding="utf-8").read()
page=page.replace("{{TITLE}}",html.escape(title)).replace("{{BYLINE}}",html.escape(byline)).replace("{{NAV}}",nav).replace("{{BODY}}","\n".join(out))
(root/"index.html").write_text(page,encoding="utf-8"); print("wrote index.html",len(page))
