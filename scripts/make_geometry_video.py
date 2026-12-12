#!/usr/bin/env python3
"""Geminid geometry animation: 1280x720, 30 fps, 12 s. Reads computed.json and compute.py's element sets."""
import json, subprocess, sys, numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.collections import LineCollection
from matplotlib.patches import Circle, Arc, Rectangle
W,H,FPS,DUR=1280,720,30,12.0
NF=int(FPS*DUR)
OUT=sys.argv[1] if len(sys.argv)>1 else "/workspace/geminids/geminids_geometry_video.mp4"
LIMIT=int(sys.argv[2]) if len(sys.argv)>2 else NF
D=np.radians
C=json.load(open("/workspace/geminids/computed.json"))
# --- element sets (same as compute.py) ---
src=open("/workspace/geminids/compute.py").read().split("res=dict")[0]
ns={}; exec(src,ns)
PH,ST,EA,ME=ns["PH"],ns["ST"],ns["EA"],ns["ME"]; orbit=ns["orbit"]; rot=ns["rot"]
vE=np.array(C["vE_vec"]); vS=np.array(C["vS_vec"]); vrel=vS-vE
LE=262.2-180.0
# --- palette ---
BG="#070b16"; INK="#e9e1cc"; GOLD="#d9b45a"; FAINT="#7d8399"; EARTH="#62b0ee"; PHA="#ef6a4c"; MERC="#a4a8b8"; GREEN="#8fe0a8"
plt.rcParams.update({"font.family":"DejaVu Serif","mathtext.fontset":"dejavuserif","text.color":INK})
def ease(x): x=np.clip(x,0,1); return x*x*(3-2*x)
def seg(t,a,b): return np.clip((t-a)/(b-a),0,1)
fig=plt.figure(figsize=(W/100,H/100),dpi=100,facecolor=BG)
# ---------------- Scene 1 ----------------
ax1=fig.add_axes([0.025,0.04,0.455,0.80]); ax1.set_facecolor(BG); ax1.set_aspect("equal")
ax1.set_xlim(-1.4,2.05); ax1.set_ylim(-1.32,2.12); ax1.axis("off")
tt=np.linspace(0,2*np.pi,500)
for rr in (0.5,1.5,2.0): ax1.plot(rr*np.cos(tt),rr*np.sin(tt),color=FAINT,lw=0.5,ls=(0,(1.5,4)),alpha=0.5)
PHo=orbit(PH["a"],PH["e"],PH["i"],PH["O"],PH["w"]); EAo=orbit(EA["a"],EA["e"],0,0,EA["w"]); MEo=orbit(ME["a"],ME["e"],ME["i"],ME["O"],ME["w"])
ax1.plot(MEo[0],MEo[1],color=MERC,lw=1.2); ax1.plot(EAo[0],EAo[1],color=EARTH,lw=1.6,alpha=0.9)
up=PHo[2]>=0
ax1.plot(np.where(up,PHo[0],np.nan),np.where(up,PHo[1],np.nan),color=PHA,lw=2.0)
ax1.plot(np.where(~up,PHo[0],np.nan),np.where(~up,PHo[1],np.nan),color=PHA,lw=2.0,ls=(0,(5,3)))
ax1.add_patch(Circle((0,0),0.05,color="#f2b632",zorder=6)); ax1.add_patch(Circle((0,0),0.11,color="#f2b632",alpha=0.18,zorder=5))
ax1.text(0.0,0.15,"Sun",fontsize=9,color=INK,ha="center")
ax1.text(-0.36,0.26,"Mercury",fontsize=8.5,color=MERC,ha="right")
ax1.text(-1.35,1.08,"Earth\n1 AU",fontsize=9.5,color=EARTH,ha="left")
_k=int(np.argmin((PHo[0]-1.62)**2+(PHo[1]-1.0)**2)); ax1.annotate("(3200) Phaethon\nq = %.3f AU\nQ = %.3f AU"%(C["q"],C["Q"]),(PHo[0][_k],PHo[1][_k]),xytext=(1.25,0.35),fontsize=9.5,color=PHA,arrowprops=dict(arrowstyle="-",color=PHA,lw=0.6),va="center")
ax1.plot([-1.3,-0.3],[-1.23,-1.23],color=INK,lw=1.3); ax1.text(-0.8,-1.18,"1 AU",ha="center",fontsize=8.5)
# stream particles
rng=np.random.default_rng(11)
NP=700
M0=rng.uniform(0,2*np.pi,NP); jit=rng.normal(0,0.012,(NP,2))
a_s,e_s=ST["a"],ST["e"]
Rm=rot(D(ST["O"]),D(ST["i"]),D(ST["w"]))
def kep(M):
    E=M.copy()
    for _ in range(25): E=E-(E-e_s*np.sin(E)-M)/(1-e_s*np.cos(E))
    nu=2*np.arctan2(np.sqrt(1+e_s)*np.sin(E/2),np.sqrt(1-e_s)*np.cos(E/2)); r=a_s*(1-e_s*np.cos(E))
    P=Rm@np.vstack([r*np.cos(nu),r*np.sin(nu),0*nu]); return P
P_s=a_s**1.5; YEAR_S=29.0   # 1 Earth year = 29 s of film (time-compressed)
sc_part=ax1.scatter([],[],s=5,color=GOLD,alpha=0.85,lw=0,zorder=4)
earth_dot,=ax1.plot([],[],"o",color=EARTH,ms=9,zorder=8,mec=INK,mew=0.6)
ring=Circle((0,0),0.0,fill=False,ec=GOLD,lw=1.3,zorder=9); ax1.add_patch(ring)
nodelab=ax1.text(0,0,"",fontsize=9.5,color=GOLD,ha="center",va="bottom")
arrE=ax1.annotate("",xy=(0,0),xytext=(0,0),arrowprops=dict(arrowstyle="-|>",color=EARTH,lw=2.4,mutation_scale=16),zorder=10,annotation_clip=False)
arrS=ax1.annotate("",xy=(0,0),xytext=(0,0),arrowprops=dict(arrowstyle="-|>",color=PHA,lw=2.4,mutation_scale=16),zorder=10,annotation_clip=False)
title1=fig.text(0.03,0.945,"I.  Orbital crossing and the velocity triangle",fontsize=19,weight="bold",color=INK)
sub1=fig.text(0.03,0.905,"Ecliptic plane seen from the north (J2000). Stream particles on the IAU mean orbit; time compressed, frozen at the node.",fontsize=9.5,color=FAINT)
# inset triangle
axT=fig.add_axes([0.53,0.33,0.45,0.50]); axT.set_facecolor(BG); axT.set_aspect("equal"); axT.axis("off")
e1=vE/np.linalg.norm(vE); n_=np.cross(vE,vS); n_/=np.linalg.norm(n_); e2=np.cross(n_,e1)
P2=lambda v: np.array([np.dot(v,e1),np.dot(v,e2)])
E2,S2=P2(vE),P2(vS); u_rel=(S2-E2)/np.linalg.norm(S2-E2); X2=S2+u_rel*(C["Vinf"]-C["Vg"])
axT.set_xlim(-9,39); axT.set_ylim(-8,40)
axT.plot(0,0,"o",color=INK,ms=5); axT.text(-1.2,-2.2,"Earth at the node",fontsize=9,ha="right",va="top",color=INK)
def arr(a,b,col,lw=2.8,ls="-"):
    return axT.annotate("",xy=b,xytext=a,arrowprops=dict(arrowstyle="-|>",color=col,lw=lw,mutation_scale=18,shrinkA=0,shrinkB=0,ls=ls))
dyn=[]
tri_txt=[
 fig.text(0.53,0.255,r"$v=\sqrt{GM_\odot\,(2/r-1/a)}$ :  stream %.2f km/s,  Earth %.2f km/s"%(C["vS"],C["vE"]),fontsize=11.5,alpha=0),
 fig.text(0.53,0.200,r"$V_g^2=v_s^2+v_\oplus^2-2v_sv_\oplus\cos\theta$,  $\theta=%.1f^\circ$  $\Rightarrow$  $V_g=%.2f$ km/s"%(C["angle_between"],C["Vg"]),fontsize=11.5,alpha=0),
 fig.text(0.53,0.145,r"$V_\infty=\sqrt{V_g^2+11.19^2}=%.1f$ km/s   (Earth's pull added)"%C["Vinf"],fontsize=11.5,color=GOLD,alpha=0)]
note1=fig.text(0.53,0.075,"stream: a = %.3f AU, q = %.3f, e = %.3f, i = %.1f deg;  node at r = %.3f AU"%(ST["a"],ST["q"],ST["e"],ST["i"],C["r_stream_node"]),fontsize=9,color=FAINT)
# ---------------- Scene 2 ----------------
ax2=fig.add_axes([0,0.075,1,0.85]); ax2.set_facecolor(BG); ax2.axis("off"); ax2.set_aspect("equal")
XH=1.88; YH=0.90; ax2.set_xlim(-XH,XH); ax2.set_ylim(-YH,YH)
RA0,DE0=D(113.0),D(32.4)
nrad=np.array([np.cos(DE0)*np.cos(RA0),np.cos(DE0)*np.sin(RA0),np.sin(DE0)])
eE=np.array([-np.sin(RA0),np.cos(RA0),0]); eN=np.array([-np.sin(DE0)*np.cos(RA0),-np.sin(DE0)*np.sin(RA0),np.cos(DE0)])
def to_xy(d):
    d=np.atleast_2d(d); d=d/np.linalg.norm(d,axis=1)[:,None]
    c=np.clip(d@nrad,-1,1); th=np.arccos(c); s=np.sin(th)
    pe=d@eE; pn=d@eN; k=np.where(s>1e-9,2*np.tan(th/2)/np.maximum(s,1e-9),0.0)
    return np.column_stack([-k*pe,k*pn])
def from_xy(X,Y):
    px,py=-X,Y; rho=np.hypot(px,py); th=2*np.arctan(rho/2)
    return np.cos(th)*nrad+np.sin(th)*(px*eE+py*eN)/max(rho,1e-12)
def radec_vec(ra,de): ra,de=D(ra),D(de); return np.array([np.cos(de)*np.cos(ra),np.cos(de)*np.sin(ra),np.sin(de)])
# stars (Hipparcos via d3-celestial stars.6.json, mag<5.6)
sj=json.load(open("/workspace/geminids/stars6.json")); nm=json.load(open("/workspace/geminids/starnames.json"))
S_xy=[];S_mag=[];S_bv=[];S_name=[]
for f in sj["features"]:
    mg=f["properties"]["mag"]
    if mg>5.0: continue
    lon,lat=f["geometry"]["coordinates"]; v=radec_vec(lon%360,lat)
    xy=to_xy(v)[0]
    if abs(xy[0])>XH+0.05 or abs(xy[1])>YH+0.05 or v@nrad<0: continue
    try: bv=float(f["properties"]["bv"])
    except: bv=0.5
    S_xy.append(xy);S_mag.append(mg);S_bv.append(bv);S_name.append(nm.get(str(f["id"]),{}).get("name",""))
S_xy=np.array(S_xy);S_mag=np.array(S_mag);S_bv=np.array(S_bv)
def bvcol(b):
    b=np.clip(b,-0.3,1.8)
    stops=[(-0.3,(0.62,0.72,1.0)),(0.0,(0.82,0.88,1.0)),(0.6,(1.0,0.96,0.86)),(1.0,(1.0,0.84,0.60)),(1.8,(1.0,0.62,0.40))]
    xs=[s[0] for s in stops]; return [np.interp(b,xs,[s[1][k] for s in stops]) for k in range(3)]
cols=np.array([bvcol(b) for b in S_bv])
sizes=np.clip((5.9-S_mag),0.2,6)**2*0.9
ax2.scatter(S_xy[:,0],S_xy[:,1],s=sizes*1.0,c=cols,lw=0,zorder=3)
ax2.scatter(S_xy[S_mag<2.5,0],S_xy[S_mag<2.5,1],s=sizes[S_mag<2.5]*5.0,c=cols[S_mag<2.5],alpha=0.16,lw=0,zorder=2)
# graticule
for dec in range(-30,81,10):
    ra=np.linspace(0,360,720); v=np.array([radec_vec(r,dec) for r in ra]); xy=to_xy(v); ok=(v@nrad>0)&(np.abs(xy[:,0])<XH*1.3)&(np.abs(xy[:,1])<YH*1.3)
    xy[~ok]=np.nan; 
    for k in np.where(np.abs(np.diff(xy[:,0]))>0.5)[0]: xy[k]=np.nan
    ax2.plot(xy[:,0],xy[:,1],color=GOLD,lw=0.5,alpha=0.22,zorder=1)
for ra in range(0,360,15):
    de=np.linspace(-60,89,300); v=np.array([radec_vec(ra,d) for d in de]); xy=to_xy(v); ok=(v@nrad>0)&(np.abs(xy[:,0])<XH*1.3)&(np.abs(xy[:,1])<YH*1.3); xy[~ok]=np.nan
    ax2.plot(xy[:,0],xy[:,1],color=GOLD,lw=0.5,alpha=0.22,zorder=1)
# star labels
LAB0={"Castor":((16,18),"left"),"Pollux":((-16,-12),"right"),"Procyon":((12,-14),"left"),"Betelgeuse":((-12,-14),"right"),"Capella":((12,10),"left"),"Alhena":((12,-12),"left"),"Menkalinan":((12,8),"left"),"Elnath":((-12,8),"right"),"Aldebaran":((-12,-12),"right"),"Mebsuta":((12,6),"left"),"Wasat":((12,-10),"left")}
LAB={k:v for k,v in LAB0.items() if k in ("Castor","Pollux","Procyon","Betelgeuse","Capella","Alhena","Aldebaran","Elnath")}
labeled=[]
for i,n in enumerate(S_name):
    if n in LAB:
        off,ha=LAB[n]
        if n=="Castor": ax2.annotate(n,S_xy[i],xytext=off,textcoords="offset points",fontsize=11,color=INK,ha=ha,va="center",arrowprops=dict(arrowstyle="-",color=INK,lw=0.5,alpha=0.7),zorder=7)
        else: ax2.annotate(n,S_xy[i],xytext=off,textcoords="offset points",fontsize=10 if n!="Pollux" else 11,color=INK,ha=ha,va="center",alpha=0.9,zorder=7)
        labeled.append(n)
print("labeled:",labeled)
# radiant marker
rad_ring=Circle((0,0),0.035,fill=False,ec=GREEN,lw=1.5,zorder=8,alpha=0); ax2.add_patch(rad_ring)
rad_lab=ax2.annotate("radiant  RA 113.0\N{DEGREE SIGN}, Dec +32.4\N{DEGREE SIGN}",(0,0),xytext=(-70,52),textcoords="offset points",fontsize=11,color=GREEN,ha="right",va="center",arrowprops=dict(arrowstyle="-",color=GREEN,lw=0.7),zorder=8,alpha=0)
title2=fig.text(0.03,0.955,"II.  Projective geometry of the radiant",fontsize=19,weight="bold",color=INK,alpha=0)
foot2=fig.text(0.03,0.025,"Parallel tracks at 90\N{EN DASH}100 km, observer 40.7\N{DEGREE SIGN}N, radiant ~61\N{DEGREE SIGN} high. Stereographic sky, north up, east left. Meteor motion slowed 3\N{MULTIPLICATION SIGN}.",fontsize=9.5,color=FAINT,alpha=0)
foot2b=fig.text(0.97,0.025,"Hipparcos stars (mag < 5.0)",fontsize=9.5,color=FAINT,alpha=0,ha="right")
# ---- meteors: parallel 3D tracks ----
Rr=6371.0; lat=D(40.7); HA=D(-35.0); LST=RA0+HA
zen=np.array([np.cos(lat)*np.cos(LST),np.cos(lat)*np.sin(LST),np.sin(lat)]); Obs=Rr*zen
alt_rad=np.degrees(np.arcsin(nrad@zen)); print("radiant altitude",alt_rad)
uvec=-nrad; V_KMS=35.0; SLOW=3.0
mrng=np.random.default_rng(2026)
def make_meteor(X,Y,t0,I,hs=None,he=None):
    d=from_xy(X,Y)
    if d@zen<np.sin(D(12)): return None
    hs=hs or mrng.uniform(96,100); he=he or mrng.uniform(84,90)
    # ray from observer hits shell radius Rr+hs
    b=Obs@d; c=Obs@Obs-(Rr+hs)**2; dist=-b+np.sqrt(b*b-c)
    Sp=Obs+dist*d; nhat=Sp/np.linalg.norm(Sp)
    L=(hs-he)/(-(nhat@uvec)); Ep=Sp+uvec*L
    return dict(S=Sp-Obs,E=Ep-Obs,L=L,T=SLOW*L/V_KMS,t0=t0,I=I,hs=hs,he=he,X=X,Y=Y)
def polar(thdeg,az):  # place start at angular distance th (deg) from radiant, azimuth az in the stereographic plane
    r=2*np.tan(D(thdeg)/2); return r*np.cos(D(az)),r*np.sin(D(az))
mets=[]
special=[(34,200,8.35),(43,330,9.0),(30,95,9.55)]    # three meteors whose back-extensions are drawn
for th,az,t0 in special:
    X,Y=polar(th,az); m=make_meteor(X,Y,t0,0.95); m["special"]=True; mets.append(m)
near=[(7,60,6.5),(10,250,7.7),(13,150,10.4),(9,300,11.0)]
for th,az,t0 in near:
    X,Y=polar(th,az); m=make_meteor(X,Y,t0,0.7); 
    if m: mets.append(m)
tries=0; times=list(np.linspace(6.35,10.9,24))
for t0 in times:
    while True:
        tries+=1
        X=mrng.uniform(-1.6,1.6); Y=mrng.uniform(-0.82,0.82)
        if np.hypot(X,Y)<0.35: continue
        I=mrng.choice([0.45,0.6,0.75,0.9,1.15],p=[0.3,0.3,0.2,0.15,0.05])
        m=make_meteor(X,Y,t0+mrng.uniform(-0.08,0.08),I)
        if m: mets.append(m); break
print("meteors:",len(mets),"mean L km",np.mean([m["L"] for m in mets]))
for m in mets:
    q=np.linspace(0,1,40); pts=m["S"][None,:]+q[:,None]*(m["E"]-m["S"])[None,:]; m["xy"]=to_xy(pts); m["q"]=q; m["green"]=0.75 if (len(mets) and mets.index(m)%3==0) else 0.0
    m["th0"]=np.degrees(np.arccos(np.clip((m["S"]/np.linalg.norm(m["S"]))@nrad,-1,1))); m["th1"]=np.degrees(np.arccos(np.clip((m["E"]/np.linalg.norm(m["E"]))@nrad,-1,1)))
    assert m["th1"]>m["th0"]
dev=0
for m in mets:
    p0=m["xy"][0]/np.linalg.norm(m["xy"][0]); dev=max(dev,np.abs(m["xy"][:,0]*p0[1]-m["xy"][:,1]*p0[0]).max())
print("max perpendicular deviation of any streak from its radial line (stereo units):",dev)
json.dump([dict(t0=m["t0"],L_km=m["L"],theta_start=m["th0"],theta_end=m["th1"],h_start=m["hs"],h_end=m["he"]) for m in mets],open("/workspace/geminids/meteor_tracks.json","w"),indent=1)
TAU=0.8   # persistence decay (s)
def lightcurve(q): return (q**0.6)*np.exp(-1.6*(q**2)*0)*(0.35+0.65*q)  # rises toward the end (Geminids are late-peaking)
def meteor_segments(m,t):
    # visible part: samples whose passage time <= t
    tq=m["t0"]+m["q"]*m["T"]; vis=tq<=t
    if vis.sum()<2: return None
    age=t-tq[vis]; xy=m["xy"][vis]; q=m["q"][vis]
    inten=m["I"]*lightcurve(q)*np.exp(-age/TAU)
    # head interpolation to the exact time
    segs=np.stack([xy[:-1],xy[1:]],axis=1); a=0.5*(inten[:-1]+inten[1:]); ag=0.5*(age[:-1]+age[1:])
    return segs,np.clip(a,0,1),ag
def rgba(a,age,g=0.0):
    hot=np.exp(-age/0.5)[:,None]; cool=(1-g)*np.array([1.0,0.80,0.50])+g*np.array([0.62,0.95,0.72])
    base=np.clip(np.array([1.0,0.95,0.78])*hot+cool*(1-hot),0,1); return np.column_stack([base,np.clip(a,0,1)])
met_cols=[]
dyn2=[]
# ---- the renderer ----
proc=subprocess.Popen(["ffmpeg","-y","-v","error","-f","rawvideo","-pix_fmt","rgba","-s","%dx%d"%(W,H),"-r",str(FPS),"-i","-",
    "-an","-c:v","libx264","-preset","slow","-crf","17","-pix_fmt","yuv420p","-movflags","+faststart",OUT],stdin=subprocess.PIPE)
fade=Rectangle((0,0),1,1,transform=fig.transFigure,fc="black",ec="none",zorder=1000,alpha=1.0); fig.add_artist(fade)
s1_artists=[ax1,axT,title1,sub1]+tri_txt
def set_vis(objs,v):
    for o in objs: o.set_visible(v)
for fr in range(min(NF,LIMIT)):
    t=fr/FPS
    for a in dyn: 
        try: a.remove()
        except Exception: pass
    dyn.clear()
    sc1=t<6.0
    # fade: in at 0-0.5, cross at 5.65-6.35, out at 11.6-12
    f=1.0
    if t<0.5: f=ease(t/0.5)
    elif 5.7<=t<=6.0: f=1-ease((t-5.7)/0.3)
    elif 6.0<t<=6.3: f=ease((t-6.0)/0.3)
    elif t>11.6: f=1-ease((t-11.6)/0.4)
    fade.set_alpha(1-f)
    for o in (ax1,axT,title1,sub1,note1): o.set_visible(sc1)
    for o in fig.texts:
        pass
    for o in (ax2,title2,foot2,foot2b): o.set_visible(not sc1)
    for o in tri_txt: o.set_visible(sc1)
    if sc1:
        # Earth moves from LE-50 to LE between 0.3 and 4.2 s; particles advance with the same clock
        p=ease(seg(t,0.3,3.6)); lon=LE-50+50*p
        tau_yr=(0.3+ (4.2-0.3)*p*0+0)*0  # placeholder
        clock=(0.3+3.9*p)/YEAR_S  # film seconds -> years, frozen after 4.2 s
        Mt=M0+2*np.pi*clock/P_s*2.0 if False else M0+2*np.pi*(clock*YEAR_S)/YEAR_S/P_s
        # particles advance 'clock' years along their orbit (period P_s years)
        Mn=M0+2*np.pi*(clock/P_s)*8.0   # 8x the true motion for legibility of the streaming
        P=kep(Mn); sc_part.set_offsets(np.column_stack([P[0]+jit[:,0],P[1]+jit[:,1]]))
        E=ns["state"](EA["a"],EA["e"],0,0,EA["w"],D(lon-EA["w"]))[0]
        earth_dot.set_data([E[0]],[E[1]])
        if t>3.3:
            pr=ease(seg(t,3.3,4.1)); ring.set_radius(0.06+0.22*pr); ring.set_alpha(1-0.7*pr)
            ring.center=(E[0],E[1])
            nodelab.set_text("descending node  r = %.3f AU\n14 Dec, solar longitude 262.2\N{DEGREE SIGN}"%C["r_stream_node"]); nodelab.set_position((E[0]-0.38,E[1]+0.42)); nodelab.set_ha("right"); nodelab.set_alpha(ease(seg(t,3.3,4.0)))
        else: ring.set_radius(0); nodelab.set_text("")
        k=0.0115
        # projected arrows at the encounter point
        for A_,v,pp in ((arrE,vE,seg(t,3.6,4.1)),(arrS,vS,seg(t,4.1,4.6))):
            A_.set_visible(pp>0)
            if pp>0:
                A_.xy=(E[0]+v[0]*k*pp,E[1]+v[1]*k*pp); A_.set_position((E[0],E[1]))
        # triangle inset
        p1=seg(t,3.6,4.1); p2=seg(t,4.1,4.6); p3=seg(t,4.6,5.1); p4=seg(t,5.1,5.5)
        axT.set_visible(True)
        if p1>0:
            dyn.append(arr((0,0),E2*p1,EARTH)); 
            if p1>=1: dyn.append(axT.text(E2[0]/2,-1.6,r"$\mathbf{v}_\oplus$  %.2f km/s"%C["vE"],color=EARTH,fontsize=12,ha="center",va="top"))
        if p2>0:
            dyn.append(arr((0,0),S2*p2,PHA))
            if p2>=1: dyn.append(axT.text(S2[0]/2-1.8,S2[1]/2+0.5,r"$\mathbf{v}_{\rm stream}$"+"\n%.2f km/s"%C["vS"],color=PHA,fontsize=12,ha="right",va="center"))
        if p3>0:
            dyn.append(arr(E2,E2+(S2-E2)*p3,GOLD))
            if p3>=1: dyn.append(axT.text((E2[0]+S2[0])/2+1.8,(E2[1]+S2[1])/2,r"$\mathbf{v}_{\rm rel}=\mathbf{v}_{\rm stream}-\mathbf{v}_\oplus$"+"\n%.2f km/s"%C["Vg"],color=GOLD,fontsize=12,ha="left",va="center"))
            ang=np.degrees(np.arctan2(S2[1],S2[0]))
            dyn.append(axT.add_patch(Arc((0,0),16,16,theta1=0,theta2=ang*p3,color=INK,lw=1.0)))
            if p3>=1: dyn.append(axT.text(11.2,7.0,"%.1f\N{DEGREE SIGN}"%C["angle_between"],fontsize=11.5,color=INK))
        if p4>0:
            dyn.append(arr(S2,S2+(X2-S2)*p4,GOLD,lw=2.2,ls=(0,(2,1.4))))
            if p4>=1: dyn.append(axT.text(X2[0]-0.5,X2[1]+1.0,r"$V_\infty$ = %.1f km/s (with Earth's pull)"%C["Vinf"],color=GOLD,fontsize=11,ha="center",va="bottom"))
        for i_,(a_,b_) in enumerate(((0,4.2),(0,5.1),(0,5.4))):
            tri_txt[i_].set_alpha(ease(seg(t,a_,b_)) if False else 1.0 if t>b_ else 0.0)
    else:
        pass
    if not sc1:
        t2=t-6.0
        title2.set_alpha(ease(seg(t2,0.2,0.7))); foot2.set_alpha(ease(seg(t2,0.3,0.9))); foot2b.set_alpha(ease(seg(t2,0.3,0.9)))
        pulse=0.55+0.45*np.sin(2*np.pi*t2/1.5)
        rad_ring.set_alpha(ease(seg(t2,0.3,0.8))*pulse); rad_lab.set_alpha(ease(seg(t2,0.4,0.9)))
        # meteors
        lines=[];colors=[];widths=[]
        for m in mets:
            if t<m["t0"]: continue
            r=meteor_segments(m,t)
            if r is None: continue
            segs,a,ag=r
            if a.max()<0.01: continue
            frac=np.linspace(0,1,len(segs))
            w=0.6+2.6*m["I"]*(0.35+0.65*frac)
            col=rgba(a,ag,m["green"])
            # glow pass + core pass
            lc1=LineCollection(segs,colors=col*np.array([1,1,1,0.28]),linewidths=w*3.2,capstyle="round",zorder=6)
            lc2=LineCollection(segs,colors=col,linewidths=w,capstyle="round",zorder=7)
            dyn.append(ax2.add_collection(lc1)); dyn.append(ax2.add_collection(lc2))
            # bright head dot while the meteor is alive
            tq=m["t0"]+m["T"]
            if t<tq+0.25:
                idx=min(int(np.searchsorted(m["t0"]+m["q"]*m["T"],t))-1,len(m["q"])-1); idx=max(idx,0)
                hx,hy=m["xy"][idx]; al=m["I"]*np.exp(-max(0,t-tq)/0.1)
                dyn.append(ax2.scatter([hx],[hy],s=9*m["I"]+3,c=[[1,0.97,0.85,min(1,al)]],lw=0,zorder=8))
        # projective back-extension for the three special meteors
        for m in mets:
            if not m.get("special"): continue
            te=m["t0"]+m["T"]; pb=ease(seg(t,10.0 if False else te+0.6+ (m["t0"]-8.35)*0, 10.2+(m["t0"]-8.35)*1.0))
            if t>te+0.2:
                # ghost of the whole streak
                dyn.append(ax2.plot(m["xy"][:,0],m["xy"][:,1],color=[1,0.93,0.7],lw=1.6,alpha=0.55*np.exp(-max(0,t-te)/9),zorder=6,solid_capstyle="round")[0])
            if t>=10.0:
                pb=ease(seg(t,10.0+(m["t0"]-8.35)*0.6,11.1+(m["t0"]-8.35)*0.6))
                x0,y0=m["xy"][0]; ex=x0+(0-x0)*pb; ey=y0+(0-y0)*pb
                dyn.append(ax2.plot([x0,ex],[y0,ey],color=GREEN,lw=1.3,ls=(0,(4,3)),alpha=0.9,zorder=5)[0])
    fig.canvas.draw()
    proc.stdin.write(np.asarray(fig.canvas.buffer_rgba()).tobytes())
    if fr%30==0: print("frame",fr,flush=True)
proc.stdin.close(); proc.wait(); print("done",OUT)
