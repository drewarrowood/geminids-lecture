
import numpy as np, json, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Arc, FancyArrowPatch, Circle, Polygon, Rectangle
D=np.radians
PAPER="#F3ECDD"; INK="#2A2119"; FAINT="#8C7E6A"; EARTH="#2E5C8A"; PHA="#9A3324"; GOLD="#A87912"; MERC="#6E6A64"; GREEN="#3F7D4E"
plt.rcParams.update({"font.family":"DejaVu Serif","text.color":INK,"axes.edgecolor":INK,"axes.labelcolor":INK,"xtick.color":INK,"ytick.color":INK,"figure.facecolor":PAPER,"axes.facecolor":PAPER,"savefig.facecolor":PAPER,"mathtext.fontset":"dejavuserif"})
K=29.78469  # km/s, circular speed at 1 AU (2*pi AU/yr; sqrt(GM_sun/1 AU))
def rot(O,i,w):
    cO,sO,ci,si,cw,sw=np.cos(O),np.sin(O),np.cos(i),np.sin(i),np.cos(w),np.sin(w)
    return np.array([[cO*cw-sO*sw*ci,-cO*sw-sO*cw*ci, sO*si],[sO*cw+cO*sw*ci,-sO*sw+cO*cw*ci,-cO*si],[sw*si,cw*si,ci]])
def state(a,e,i,O,w,nu):
    p=a*(1-e*e); r=p/(1+e*np.cos(nu))
    R=rot(D(O),D(i),D(w))
    pos=R@np.array([r*np.cos(nu),r*np.sin(nu),0])
    vel=R@(K/np.sqrt(p)*np.array([-np.sin(nu),e+np.cos(nu),0]))
    return pos,vel,r
def orbit(a,e,i,O,w,n=1500):
    nu=np.linspace(0,2*np.pi,n); p=a*(1-e*e); r=p/(1+e*np.cos(nu))
    R=rot(D(O),D(i),D(w)); return (R@np.vstack([r*np.cos(nu),r*np.sin(nu),0*nu]))
# Phaethon JPL SBDB (epoch JD 2461200.5)
PH=dict(a=1.271464620522807,e=0.8896722828597828,i=22.3105271198726,O=265.09880621357,w=322.3001681114366)
q=PH["a"]*(1-PH["e"]); Qa=PH["a"]*(1+PH["e"]); P_d=365.25636*PH["a"]**1.5
# Geminid stream mean orbit: IAU MDC, Jenniskens 2023 (row 7)
ST=dict(q=0.145,e=0.889,i=22.9,O=261.6,w=324.3); ST["a"]=ST["q"]/(1-ST["e"])
# Earth (EM bary) and Mercury: JPL approx elements, J2000 ecliptic (rates ignored)
EA=dict(a=1.00000261,e=0.01671123,i=0.0,O=0.0,w=102.93768193)
ME=dict(a=0.38709927,e=0.20563593,i=7.00497902,O=48.33076593,w=77.45779628-48.33076593)
# stream at its descending node: argument of latitude 180 deg
nuS=D(180-ST["w"]); posS,velS,rS=state(ST["a"],ST["e"],ST["i"],ST["O"],ST["w"],nuS)
lamsun=262.2; LE=lamsun-180.0   # Earth heliocentric ecliptic longitude at IMO peak
nuE=D(LE-EA["w"]); posE,velE,rE=state(EA["a"],EA["e"],0,0,EA["w"],nuE)
vrel=velS-velE; Vg=np.linalg.norm(vrel); vesc=11.19
Vinf=np.sqrt(Vg**2+vesc**2)
rad=-vrel/Vg
eps=D(23.4392911)
def ecl2eq(v):
    x,y,z=v; return np.array([x, y*np.cos(eps)-z*np.sin(eps), y*np.sin(eps)+z*np.cos(eps)])
def radec(v):
    x,y,z=ecl2eq(v/np.linalg.norm(v)); return (np.degrees(np.arctan2(y,x))%360, np.degrees(np.arcsin(z)))
RA,DEC=radec(rad)
radH=-velS/np.linalg.norm(velS); RAh,DECh=radec(radH)
apex=velE/np.linalg.norm(velE)
ang=lambda u,v: np.degrees(np.arccos(np.clip(np.dot(u,v)/np.linalg.norm(u)/np.linalg.norm(v),-1,1)))
theta_SE=ang(velS,velE); elong_apex=ang(rad,apex); elong_apexH=ang(radH,apex); shift=ang(rad,radH)
vS1=K*np.sqrt(2/1.0-1/ST["a"]); vPh1=K*np.sqrt(2-1/PH["a"])
# Phaethon's own descending node distance
nuP=D(180-PH["w"]); _,_,rPnode=state(PH["a"],PH["e"],PH["i"],PH["O"],PH["w"],nuP)
res=dict(q=q,Q=Qa,P_days=P_d,P_yr=P_d/365.25,stream_a=ST["a"],r_stream_node=rS,rE=rE,vS=np.linalg.norm(velS),vE=np.linalg.norm(velE),vS_1AU=vS1,vPh_1AU=vPh1,
  angle_between=theta_SE,Vg=Vg,Vinf=Vinf,RA=RA,DEC=DEC,RA_helio=RAh,DEC_helio=DECh,elong_apex=elong_apex,elong_apex_helio=elong_apexH,aberr_shift=shift,rPh_descnode=rPnode,
  vS_vec=velS.tolist(),vE_vec=velE.tolist(),vrel_vec=vrel.tolist())
json.dump(res,open("/workspace/geminids/computed.json","w"),indent=1)
for k,v in res.items():
    if not k.endswith("vec"): print(k, round(v,4))
