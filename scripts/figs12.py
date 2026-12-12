
exec(open("/workspace/geminids/compute.py").read().split("res=dict")[0])
# ---------- FIG 1 ----------
fig=plt.figure(figsize=(12,10.2),dpi=200)
ax=fig.add_axes([0.03,0.04,0.64,0.85])
ax.set_aspect("equal"); ax.set_xlim(-1.4,2.05); ax.set_ylim(-1.32,2.12)
for s in ax.spines.values(): s.set_visible(False)
ax.set_xticks([]); ax.set_yticks([])
# AU grid circles
for rr in [0.5,1.5,2.0]:
    t_=np.linspace(0,2*np.pi,400); ax.plot(rr*np.cos(t_),rr*np.sin(t_),color=FAINT,lw=0.4,ls=(0,(2,4)),alpha=0.6)
ax.text(1.5*np.cos(D(135))-0.05,1.5*np.sin(D(135))+0.05,"1.5 AU",color=FAINT,fontsize=8,rotation=45,ha="center")

PHo=orbit(PH["a"],PH["e"],PH["i"],PH["O"],PH["w"]); STo=orbit(ST["a"],ST["e"],ST["i"],ST["O"],ST["w"])
EAo=orbit(EA["a"],EA["e"],0,0,EA["w"]); MEo=orbit(ME["a"],ME["e"],ME["i"],ME["O"],ME["w"])
# Phaethon: solid where above ecliptic, dashed below
above=PHo[2]>=0
ax.plot(np.where(above,PHo[0],np.nan),np.where(above,PHo[1],np.nan),color=PHA,lw=2.0,label="(3200) Phaethon, north of ecliptic")
ax.plot(np.where(~above,PHo[0],np.nan),np.where(~above,PHo[1],np.nan),color=PHA,lw=2.0,ls=(0,(5,3)),label="(3200) Phaethon, south of ecliptic")
ax.plot(STo[0],STo[1],color=GOLD,lw=1.1,alpha=0.9,label="Geminid stream mean orbit (IAU MDC)")
ax.plot(EAo[0],EAo[1],color=EARTH,lw=1.8,label="Earth")
ax.plot(MEo[0],MEo[1],color=MERC,lw=1.3,label="Mercury")
ax.add_patch(Circle((0,0),0.045,color="#D99A1E",zorder=5)); ax.text(0.07,-0.09,"Sun (focus)",fontsize=9)
# line of nodes of Phaethon
On=D(PH["O"]); L=2.7
ax.plot([-L*np.cos(On)*0.0+ -0.0, 0],[0,0],alpha=0)
nodeA=None
ax.plot([np.cos(On)*1.25,-np.cos(On)*1.25],[np.sin(On)*1.25,-np.sin(On)*1.25],color=INK,lw=0.7,ls=(0,(1,2)))
ax.text(np.cos(On)*1.27+0.03,np.sin(On)*1.27-0.02,"ascending\nnode Ω",fontsize=8,va="top")
# perihelion & aphelion of Phaethon
k_peri=0; k_ap=len(PHo[0])//2
ax.plot(PHo[0][k_peri],PHo[1][k_peri],"o",color=PHA,ms=5,zorder=6)
ax.annotate("perihelion  q = %.3f AU"%q,(PHo[0][k_peri],PHo[1][k_peri]),xytext=(0.30,-0.80),fontsize=9.5,arrowprops=dict(arrowstyle="-",color=PHA,lw=0.7))
ax.plot(PHo[0][k_ap],PHo[1][k_ap],"o",color=PHA,ms=5,zorder=6)
ax.annotate("aphelion  Q = %.3f AU"%Qa,(PHo[0][k_ap],PHo[1][k_ap]),xytext=(0.15,2.0),fontsize=9.5,arrowprops=dict(arrowstyle="-",color=PHA,lw=0.7))
# major axis
ax.plot([PHo[0][k_peri],PHo[0][k_ap]],[PHo[1][k_peri],PHo[1][k_ap]],color=PHA,lw=0.5,ls=(0,(4,3)),alpha=0.7)
# Earth at Geminid peak + stream node
ax.plot(posE[0],posE[1],"o",color=EARTH,ms=9,zorder=7)
ax.plot(posS[0],posS[1],"*",color=GOLD,ms=13,zorder=8,mec=INK,mew=0.5)
ax.annotate("Earth, 14 Dec 2026 ~14h UT\nsolar longitude 262.2°\n(Earth's longitude 82.2°)",(posE[0],posE[1]),xytext=(-1.33,1.92),fontsize=9.5,arrowprops=dict(arrowstyle="->",color=EARTH,lw=0.9))
ax.annotate("stream's descending node\nr = %.3f AU  (meteoroids\npass south through ecliptic)"%rS,(posS[0],posS[1]),xytext=(-1.33,1.40),fontsize=9.5,arrowprops=dict(arrowstyle="->",color=GOLD,lw=0.9))
# Phaethon node at 0.895
nuP=D(180-PH["w"]); pP,_,_=state(PH["a"],PH["e"],PH["i"],PH["O"],PH["w"],nuP)
ax.plot(pP[0],pP[1],"D",color=PHA,ms=5,zorder=7)
ax.annotate("Phaethon's own node today\nr = %.3f AU"%rPnode,(pP[0],pP[1]),xytext=(-0.92,0.04),fontsize=8.5,color=PHA,arrowprops=dict(arrowstyle="-",color=PHA,lw=0.6))
# direction arrows of motion
for arr,col,kk in [(PHo,PHA,1150),(EAo,EARTH,500)]:
    ax.annotate("",xy=(arr[0][kk+12],arr[1][kk+12]),xytext=(arr[0][kk],arr[1][kk]),arrowprops=dict(arrowstyle="-|>",color=col,lw=1.4,mutation_scale=16))
# vernal equinox direction
ax.annotate("",xy=(1.55,0),xytext=(1.12,0),arrowprops=dict(arrowstyle="-|>",color=INK,lw=0.8))
ax.text(1.35,0.04,"γ, vernal equinox",fontsize=9,ha="center")
# scale bar
ax.plot([-1.3,-0.3],[-1.22,-1.22],color=INK,lw=1.5); ax.text(-0.8,-1.18,"1 AU",ha="center",fontsize=9)
ax.legend(loc="lower right",fontsize=8.6,frameon=False,bbox_to_anchor=(1.0,0.0))
fig.text(0.06,0.945,"Fig. 1.  The node where Earth cuts the Geminid stream",fontsize=17,weight="bold")
fig.text(0.06,0.895,"To-scale projection on the ecliptic (J2000), viewed from the north. Phaethon from JPL SBDB (epoch JD 2461200.5); stream from IAU MDC (Jenniskens 2023).\nEarth and Mercury from JPL approximate elements. Dotted circles: 0.5, 1.5, 2.0 AU.",fontsize=9.5,color=FAINT)
# --- side-view inset
ax2=fig.add_axes([0.71,0.50,0.27,0.36]); ax2.set_aspect("equal"); ax2.set_xlim(-1.15,1.15); ax2.set_ylim(-0.75,0.85)
ax2.set_xticks([]); ax2.set_yticks([])
for s_ in ax2.spines.values(): s_.set_color(FAINT); s_.set_linewidth(0.6)
ax2.plot([-1.05,1.05],[0,0],color=EARTH,lw=1.6); ax2.text(1.02,-0.09,"ecliptic",fontsize=8.5,ha="right",color=EARTH)
ii=D(PH["i"]); ax2.plot([-1.0*np.cos(ii),1.0*np.cos(ii)],[-1.0*np.sin(ii),1.0*np.sin(ii)],color=PHA,lw=1.8)
ax2.text(0.72,0.40,"Phaethon's\nplane",fontsize=8.5,color=PHA,ha="center")
ax2.add_patch(Arc((0,0),0.9,0.9,theta1=0,theta2=PH["i"],color=INK,lw=1))
ax2.text(0.50,0.07,"i = %.1f°"%PH["i"],fontsize=10)
ax2.plot(0,0,"o",color=INK,ms=4); ax2.text(-0.05,-0.13,"line of nodes\n(seen end-on)",fontsize=7.8,ha="center",va="top")
ax2.set_title("Side view along the line of nodes",fontsize=10,pad=6)
# --- data table
tx=0.71; ty=0.43
rows=[("a","%.4f AU"%PH["a"]),("e","%.4f"%PH["e"]),("q = a(1−e)","%.4f AU"%q),("Q = a(1+e)","%.3f AU"%Qa),("i","%.2f°"%PH["i"]),("Ω (node)","%.2f°"%PH["O"]),("ω","%.2f°"%PH["w"]),("P = a^{3/2} yr","%.1f d = %.2f yr"%(P_d,P_d/365.25))]
fig.text(tx,ty,"(3200) Phaethon, JPL SBDB",fontsize=10.5,weight="bold")
for n,(kk,vv) in enumerate(rows):
    fig.text(tx,ty-0.032*(n+1),kk,fontsize=9.5); fig.text(tx+0.12,ty-0.032*(n+1),vv,fontsize=9.5)
fig.text(tx,ty-0.032*10,"Mercury: q = 0.307 AU, so Phaethon's\nperihelion lies at less than half\nMercury's least distance.",fontsize=8.8,color=INK)
fig.savefig("/workspace/geminids/fig1_phaethon_orbit.png",dpi=200); plt.close(fig)

# ---------- FIG 2 ----------
# plane of the triangle: basis from vE and vS
e1=velE/np.linalg.norm(velE); n_=np.cross(velE,velS); n_/=np.linalg.norm(n_); e2=np.cross(n_,e1)
P2=lambda v: np.array([np.dot(v,e1),np.dot(v,e2)])
E2,S2,R2=P2(velE),P2(velS),P2(vrel)
fig=plt.figure(figsize=(12.5,9.2),dpi=200)
ax=fig.add_axes([0.02,0.06,0.62,0.80]); ax.set_aspect("equal")
ax.set_xticks([]); ax.set_yticks([]); [s_.set_visible(False) for s_ in ax.spines.values()]
O_=np.array([0,0])
def vec(a,b,col,lab,xy,lw=2.6):
    ax.annotate("",xy=b,xytext=a,arrowprops=dict(arrowstyle="-|>",color=col,lw=lw,mutation_scale=22,shrinkA=0,shrinkB=0))
    ax.text(xy[0],xy[1],lab,color=col,fontsize=12.5,ha="center",va="center")
vec(O_,E2,EARTH,"",(0,0))
vec(O_,S2,PHA,"",(0,0))
vec(E2,S2,GOLD,"",(0,0))
mE=E2/2; mS=S2/2; mR=(E2+S2)/2
ax.text(mE[0],mE[1]-2.2,r"$\mathbf{v}_\oplus$ = %.2f km/s"%np.linalg.norm(velE),color=EARTH,fontsize=12.5,ha="center",va="top")
ax.text(mS[0]-2.2,mS[1]+0.8,r"$\mathbf{v}_{\rm stream}$ = %.2f km/s"%np.linalg.norm(velS),color=PHA,fontsize=12.5,ha="right")
ax.text(mR[0]+1.4,mR[1]-1.0,r"$\mathbf{v}_{\rm rel}=\mathbf{v}_{\rm stream}-\mathbf{v}_\oplus$"+"\n|v_rel| = V_g = %.2f km/s"%Vg,color="#7A5A0C",fontsize=12,ha="left")
ax.add_patch(Arc((0,0),11,11,theta1=0,theta2=np.degrees(np.arctan2(S2[1],S2[0])),color=INK,lw=1.1))
ax.text(6.4,2.0,"%.1f°"%theta_SE,fontsize=12)
ax.plot(0,0,"o",color=INK,ms=5); ax.text(-0.6,-0.9,"Earth at the node",fontsize=9.5,ha="right",va="top")
# radiant direction (opposite v_rel), drawn from Earth
rd=-R2/np.linalg.norm(R2)*9
ax.annotate("",xy=rd,xytext=O_,arrowprops=dict(arrowstyle="-|>",color=GREEN,lw=1.4,ls="--",mutation_scale=16))
ax.text(rd[0]+0.9,rd[1]+0.2,"toward the radiant (−v_rel)\nRA %.1f°, Dec +%.1f°"%(RA,DEC),color=GREEN,fontsize=10.5,ha="left",va="center")
apx=E2/np.linalg.norm(E2)*9
ax.text(31.5,-1.3,"apex of Earth's way",fontsize=9.5,color=EARTH,ha="center",va="top")
hr=-S2/np.linalg.norm(S2)*7
ax.annotate("",xy=hr,xytext=O_,arrowprops=dict(arrowstyle="-|>",color=PHA,lw=1.0,ls=":",mutation_scale=14))
ax.text(hr[0]-3.0,hr[1]-4.2,"heliocentric radiant (−v_stream)\nRA %.0f°, Dec +%.0f°"%(RAh,DECh),color=PHA,fontsize=9.5,ha="left",va="top")
xs=[0,E2[0],S2[0],rd[0],hr[0]]; ys=[0,E2[1],S2[1],rd[1],hr[1]]
ax.set_xlim(min(xs)-9,max(xs)+13); ax.set_ylim(min(ys)-9,max(ys)+5)
fig.text(0.04,0.945,"Fig. 2.  The velocity triangle at the node, and the aberration of the radiant",fontsize=17,weight="bold")
fig.text(0.04,0.915,"Drawn to scale in the plane that contains both heliocentric velocities (1 cm of arrow = the same km/s everywhere). Earth's gravity not yet included.",fontsize=9.5,color=FAINT)
tx=0.665; y=0.84
lines=[("Vis-viva",None),(r"$v=\sqrt{GM_\odot\left(\frac{2}{r}-\frac{1}{a}\right)}$,  $\sqrt{GM_\odot/1\,\mathrm{AU}}=29.785$ km/s",None),
("Stream, a = %.3f AU (q 0.145, e 0.889):"%ST["a"],None),("   at r = 1 AU:  v = %.2f km/s"%vS1,None),("   at the node r = %.3f AU:  v = %.2f km/s"%(rS,np.linalg.norm(velS)),None),
("Phaethon, a = %.3f AU, at r = 1 AU: %.2f km/s"%(PH["a"],vPh1),None),
("Earth, a = 1, r = %.4f AU:  v = %.2f km/s"%(rE,np.linalg.norm(velE)),None),("",None),
("Subtraction (law of cosines)",None),(r"$V_g^2=v_s^2+v_\oplus^2-2v_sv_\oplus\cos\theta$",None),
("   θ = %.1f°   ⇒   V_g = %.2f km/s"%(theta_SE,Vg),None),("   IAU MDC (Jenniskens 2023): 33.8 km/s",None),("",None),
("Earth's pull adds its escape speed",None),(r"$V_\infty=\sqrt{V_g^2+v_{esc}^2}$, $v_{esc}=11.19$ km/s",None),("   ⇒ V_∞ = %.1f km/s  (IMO: 35 km/s)"%Vinf,None),("",None),
("Aberration",None),("   radiant moved %.1f° from −v_stream toward"%shift,None),("   the apex; it ends %.1f° from the apex."%elong_apex,None),
("   computed RA %.1f°, Dec +%.1f°"%(RA,DEC),None),("   IAU MDC: RA 113.0°, Dec +32.4°",None)]
for txt,_ in lines:
    bold = txt in ("Vis-viva","Subtraction (law of cosines)","Earth's pull adds its escape speed","Aberration")
    fig.text(tx,y,txt,fontsize=10.6 if not bold else 11.2,weight="bold" if bold else "normal"); y-=0.034 if txt else 0.014
fig.savefig("/workspace/geminids/fig2_velocity_triangle.png",dpi=200); plt.close(fig)
print("E2",E2,"S2",S2)
