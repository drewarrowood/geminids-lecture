
exec(open("/workspace/geminids/compute.py").read().split("res=dict")[0])
fig=plt.figure(figsize=(16,7.6),dpi=200)
fig.text(0.03,0.94,"Fig. 3.  Perspective geometry of the radiant, and the zenithal cosine law",fontsize=17,weight="bold")
# (a) parallel lines in space -> vanishing point
ax=fig.add_axes([0.02,0.06,0.30,0.80]); ax.set_aspect("equal"); ax.axis("off")
ax.set_xlim(-0.2,10.2); ax.set_ylim(-2.6,9.4)
O=np.array([1.0,0.6]); dirv=np.array([np.cos(D(58)),np.sin(D(58))])
ax.plot(*O,"o",color=INK,ms=6); ax.text(O[0]-0.15,O[1]-0.55,"observer O",fontsize=10,ha="left")
# parallel tracks (all with direction -dirv: coming from the radiant direction)
for k,off in enumerate([1.4,2.6,3.8,5.0]):
    nrm=np.array([dirv[1],-dirv[0]]); base=O+nrm*off
    p1=base+dirv*2.0; p2=base+dirv*6.2
    ax.annotate("",xy=p1,xytext=p2,arrowprops=dict(arrowstyle="-|>",color=PHA,lw=2.0,mutation_scale=14))
    for p in (p1,p2): ax.plot([O[0],p[0]],[O[1],p[1]],color=FAINT,lw=0.5,ls=(0,(3,3)))
# direction to radiant from O
R=O+dirv*8.6
ax.annotate("",xy=R,xytext=O,arrowprops=dict(arrowstyle="-|>",color=GREEN,lw=1.6,mutation_scale=16))
ax.text(R[0]-0.25,R[1]+0.15,"to the radiant\n(parallel to every track)",color=GREEN,fontsize=10,ha="right",va="bottom")
# angle theta for one track
nrm=np.array([dirv[1],-dirv[0]]); M=O+nrm*3.8+dirv*4.1
ang_t=np.degrees(np.arctan2(*(M-O)[::-1])); ang_r=58
ax.plot([O[0],M[0]],[O[1],M[1]],color=INK,lw=1.0)
ax.add_patch(Arc(O,2.6,2.6,theta1=ang_t,theta2=ang_r,color=INK,lw=1.1))
ax.text(O[0]+1.55*np.cos(D((ang_t+ang_r)/2)),O[1]+1.55*np.sin(D((ang_t+ang_r)/2)),"θ",fontsize=14)
ax.text(5.2,-2.5,"Parallel lines in space share one vanishing point.\nA track of length L at distance d, seen at angle θ\nfrom the radiant, subtends about (L/d)·sin θ.",fontsize=10,ha="center",va="bottom")
ax.set_title("(a)  Parallel tracks, one vanishing point",fontsize=12.5,loc="left")
# (b) sky: azimuthal-equidistant projection around radiant
ax=fig.add_axes([0.34,0.06,0.32,0.80]); ax.set_aspect("equal"); ax.axis("off")
RA0,DE0=D(112.0),D(33.0)   # IMO 2026 radiant
def proj(ra,de):
    ra,de=D(ra),D(de)
    c=np.sin(DE0)*np.sin(de)+np.cos(DE0)*np.cos(de)*np.cos(ra-RA0); c=np.clip(c,-1,1); rho=np.arccos(c)
    k=np.where(rho>1e-9,rho/np.sin(np.maximum(rho,1e-9)),1.0)
    x=k*np.cos(de)*np.sin(ra-RA0); y=k*(np.cos(DE0)*np.sin(de)-np.sin(DE0)*np.cos(de)*np.cos(ra-RA0))
    return -np.degrees(x),np.degrees(y)   # east to the left
tt=np.linspace(0,2*np.pi,400)
for th in [30,60,90]:
    ax.plot(th*np.cos(tt),th*np.sin(tt),color=FAINT,lw=0.5,ls=(0,(2,3)))
    ax.text(th*np.cos(D(-62))+1,th*np.sin(D(-62)),"θ = %d°"%th,fontsize=8.5,color=FAINT)
# meteors: start at angular distance th0, length ∝ sin(theta)
rng=np.random.default_rng(7)
for k in range(15):
    phi=D(k*24+rng.uniform(-6,6)); th0=rng.uniform(12,68)
    L=30*np.sin(D(th0+6))
    t0,t1=th0,th0+L
    ax.annotate("",xy=(t1*np.cos(phi),t1*np.sin(phi)),xytext=(t0*np.cos(phi),t0*np.sin(phi)),arrowprops=dict(arrowstyle="-|>",color=GOLD,lw=1.6,mutation_scale=10))
for nm,ra,de in [("Castor",113.65,31.89),("Pollux",116.33,28.03)]:
    x,y=proj(ra,de); ax.plot(x,y,"*",color=INK,ms=11); ax.annotate(nm,(x,y),xytext=((-42,-50) if nm=="Pollux" else (58,-18)),fontsize=10,ha="right" if nm=="Pollux" else "left",arrowprops=dict(arrowstyle="-",color=INK,lw=0.6))
ax.plot(0,0,"o",mfc="none",mec=GREEN,ms=13,mew=1.8)
ax.annotate("radiant (IMO 2026)\nRA 112°, Dec +33°",(0,0),xytext=(-72,96),color=GREEN,fontsize=9.5,ha="center",arrowprops=dict(arrowstyle="-",color=GREEN,lw=0.7))
ax.set_xlim(-112,112); ax.set_ylim(-112,112)
ax.text(0,-104,"Sky around the radiant (azimuthal equidistant, east left).\nTrack lengths drawn ∝ sin θ: short near the radiant, longest at θ = 90°.",fontsize=10,ha="center",va="bottom")
ax.set_title("(b)  What the eye sees",fontsize=12.5,loc="left")
# (c) slab cos z
ax=fig.add_axes([0.68,0.06,0.31,0.80]); ax.set_aspect("equal"); ax.axis("off")
ax.set_xlim(-0.5,10.5); ax.set_ylim(-1.6,9.4)
ax.add_patch(Rectangle((0,3.0),10,2.0,fc="#E3D6BC",ec=INK,lw=0.8))
ax.text(9.85,4.0,"meteor layer\n~90–100 km",fontsize=9,ha="right",va="center")
ax.plot([0,10],[0.4,0.4],color=INK,lw=1.4); ax.text(0.1,-0.05,"ground",fontsize=9,va="top")
z=D(50); d=np.array([np.sin(z),-np.cos(z)])
A,B=np.array([3.0,5.0]),np.array([7.0,5.0])
for s_ in np.linspace(0,1,7):
    P=A+(B-A)*s_; ST_=P-d*3.6
    ax.annotate("",xy=P,xytext=ST_,arrowprops=dict(arrowstyle="-|>",color=PHA,lw=1.2,mutation_scale=10))
ax.plot([A[0],B[0]],[A[1],B[1]],color=EARTH,lw=3.0)
ax.text(5.0,5.15,"area A",color=EARTH,fontsize=10.5,ha="center",va="bottom",bbox=dict(fc=PAPER,ec="none",pad=1))
# perpendicular cross-section
Ap=A-d*3.6; nrm=np.array([np.cos(z),np.sin(z)])
Bp=Ap+nrm*(4.0*np.cos(z))
ax.plot([Ap[0],Bp[0]],[Ap[1],Bp[1]],color=GOLD,lw=3.0)
ax.text((Ap[0]+Bp[0])/2-0.25,(Ap[1]+Bp[1])/2+0.35,"A cos z",color="#7A5A0C",fontsize=11,ha="right")
# zenith & angle z at B
ax.plot([B[0],B[0]],[B[1],B[1]+3.4],color=INK,lw=0.9,ls=(0,(4,3))); ax.text(B[0]+0.1,B[1]+3.45,"zenith",fontsize=9)
ax.add_patch(Arc(B,2.2,2.2,theta1=90,theta2=90+np.degrees(z),color=INK,lw=1.1))
ax.text(B[0]-0.75,B[1]+1.35,"z",fontsize=14)
ax.text(5.0,-1.5,"Rate ∝ flux × A cos z = flux × A sin h_R\n(h_R = radiant altitude). At z = 50°: cos z = %.2f.\nThe IMO ZHR correction divides by sin h_R."%np.cos(z),fontsize=10,ha="center",va="bottom")
ax.set_title("(c)  The cosine law of the slab",fontsize=12.5,loc="left")
fig.savefig("/workspace/geminids/fig3_radiant_perspective.png",dpi=200); plt.close(fig)

