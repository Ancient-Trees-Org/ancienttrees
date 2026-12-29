"""Read the Swedish county tree inventories into one pool, score each girth against its own species, mark nature reserves.

    SWEDEN_DL=<folder> python3 scripts/sweden_register_pool.py     writes <folder>/pool2.json

<folder> holds one directory per unzipped GeoPackage (names in load()) and NR/ with Naturvardsverket's
nature reserve shapefile. Downloads and licences: OPEN_DATA_SURVEY.md, "Sweden, second route".
q = girth divided by the 99th percentile of healthy trees of the same species.
"""
import sqlite3,glob,json,math,struct,re,sys,os
from collections import defaultdict,Counter
D=os.environ.get("SWEDEN_DL","out/tmp/sweden")+"/"; S=D
# SWEREF99TM -> WGS84 (Lantmateriet Gauss-Kruger formulas)
a=6378137.0; f=1/298.257222101; e2=f*(2-f); n=f/(2-f); ar=a/(1+n)*(1+n*n/4+n**4/64)
d1=n/2-2*n*n/3+37*n**3/96-n**4/360; d2=n*n/48+n**3/15-437*n**4/1440; d3=17*n**3/480-37*n**4/840; d4=4397*n**4/161280
As=e2+e2**2+e2**3+e2**4; Bs=-(7*e2**2+17*e2**3+30*e2**4)/6; Cs=(224*e2**3+889*e2**4)/120; Ds=-(4279*e2**4)/1260
def ll(E,N):
    x=N/(0.9996*ar); y=(E-500000)/(0.9996*ar)
    xp=x-sum(d*math.sin(2*k*x)*math.cosh(2*k*y) for k,d in((1,d1),(2,d2),(3,d3),(4,d4)))
    yp=y-sum(d*math.cos(2*k*x)*math.sinh(2*k*y) for k,d in((1,d1),(2,d2),(3,d3),(4,d4)))
    p=math.asin(math.sin(xp)/math.cosh(yp)); l=math.radians(15)+math.atan(math.sinh(yp)/math.cos(xp))
    s=math.sin(p)
    p=p+s*math.cos(p)*(As+Bs*s**2+Cs*s**4+Ds*s**6)
    return round(math.degrees(p),6),round(math.degrees(l),6)
b1=n/2-2*n*n/3+5*n**3/16+41*n**4/180; b2=13*n*n/48-3*n**3/5+557*n**4/1440; b3=61*n**3/240-103*n**4/140; b4=49561*n**4/161280
def en(lat,lon):
    p=math.radians(lat); dl=math.radians(lon-15); s=math.sin(p)
    A=e2;B=(5*e2**2-e2**3)/6;C=(104*e2**3-45*e2**4)/120;DD=1237*e2**4/1260
    ps=p-s*math.cos(p)*(A+B*s**2+C*s**4+DD*s**6)
    xp=math.atan(math.tan(ps)/math.cos(dl)); yp=math.atanh(math.cos(ps)*math.sin(dl))
    N=0.9996*ar*(xp+sum(b*math.sin(2*k*xp)*math.cosh(2*k*yp) for k,b in((1,b1),(2,b2),(3,b3),(4,b4))))
    E=0.9996*ar*(yp+sum(b*math.cos(2*k*xp)*math.sinh(2*k*yp) for k,b in((1,b1),(2,b2),(3,b3),(4,b4))))+500000
    return E,N
def pt(b):
    env={0:0,1:32,2:48,3:48,4:64}[(b[3]>>1)&7]; o=8+env; t=struct.unpack("<I",b[o+1:o+5])[0]
    if t%1000==4: o+=9
    return struct.unpack("<dd",b[o+5:o+21])
def rows(folder,geom=None):
    f=glob.glob(D+folder+"/*.gpkg")[0]; c=sqlite3.connect(f); c.row_factory=sqlite3.Row
    t,g=c.execute("select table_name,column_name from gpkg_geometry_columns").fetchone()
    for r in c.execute(f'select * from "{t}"'):
        r=dict(r); b=r.pop(g)
        if b:
            try: yield r,pt(b)
            except Exception: pass
def num(v):
    try: return float(str(v).replace(",","."))
    except: return 0
def load():
    out=[]
    def add(cty,id,sp,g,vit,E,N,**k):
        if g<200: return
        la,lo=ll(E,N); out.append(dict(c=cty,id=str(id),sp=(sp or "").strip().lower(),g=int(g),vit=(vit or "").strip(),E=E,N=N,lat=la,lon=lo,**{x:str(y).strip() for x,y in k.items() if y and str(y).strip()}))
    for r,p in rows("Lste.Tradinv_punkt_97_08"): add("E",r["ORIGINALID"],r["TRADSLAG"],num(r["OMKRETS"]),r["VITALITET"],*p,hab=r["NATURTYP"],near=r["NARMASTE_G"],com=r["ANMARKNING"],date=(r["INMATNINGS"] or "")[:10],kom=r["KOMMUN"],hol=r["HALSTADIUM"])
    for r,p in rows("Lstf.miljoovervakning_skyddstrad_flan_alla"): add("F",r["obj_idnr"],r["tradslag"],num(r["stamomkret"]),r["tradstatus"],*p,near=r["lokalnamn"],com=r.get("anmarkning") or r.get("kommentar"),hab=r["omrskydd"],date=(r["inv_datum"] or "")[:10],kom=r["kommun"],hol=r["skyddsvrde"])
    for r,p in rows("Lstg.LSTG_Skyddsvardatrad_Jattetrad"): add("G",r["OBJECTID_1"],r["TRADSLAG"],num(r["OMKRETS"]),r["VITALITET"],*p,hab=r["NATURTYP"],com=r["KOMMENTAR"],date=(r["DATUM"] or "")[:10],hol=r["HALSTADIE"],nm=r["NATURMINNE"])
    for r,p in rows("Lstm.LstM_GI_ADELLOV_TOT"): add("M",r["LOPNR"],r["TRADSLAG"],num(r["OMKRETS"]),r["VITALITET"],*p,hab=r["NATURTYP"],com=r["KOMMENTAR"],date=(r["DATUM"] or "")[:10],kom=r["KOMMUN"],hol=r["HALSTADIUM"],nm=r["NATURMINNE"],near=r["LOKAL"])
    for r,p in rows("Lstx.LstX_GI_Alla_inv_trad"): add("X",r["OBJECTID"],r["Trädslag"],num(r["Stamomkret"]),r["Trädstatu"],*p,hab=r["Biotop_Omg"],com=r["Allmänna_"],date=(r["Datum"] or "")[:10],near=r["Lokalnamn"],hol=r["Hålstadie"])
    for cty,f in(("AB","stockholm"),("O","vastra-gotaland")):
        for r in json.load(open(f"data/registers/sweden-{f}-skyddsvarda-trad.json"))["entries"]:
            E,N=en(r["latitude"],r["longitude"]); add(cty,r["register_id"],r["species_sv"],r["girth_cm"],r.get("vitality"),E,N,date=r.get("inventoried"),kom=r.get("municipality"),hol=r.get("hollow"),com=" ".join(str(r[k]) for k in r if k in("flags","naturminne","tomt","private_plot","note")),hab=r.get("exposure"))
    return out
def reserves():
    d=open(D+"NR/NR_polygon.dbf","rb").read(); nr,hl,rl=struct.unpack("<IHH",d[4:12]); fs=[];o=32;p=1
    while d[o]!=13:
        fs.append((d[o:o+11].split(b"\0")[0].decode(),p,d[o+16])); p+=d[o+16]; o+=32
    names=[]
    for i in range(nr):
        r=d[hl+i*rl:hl+(i+1)*rl]; names.append({k:r[s:s+l].decode("utf8","replace").strip() for k,s,l in fs})
    b=open(D+"NR/NR_polygon.shp","rb").read(); o=100;i=0;res=[]
    while o<len(b):
        L=struct.unpack(">i",b[o+4:o+8])[0]*2; q=o+8
        if struct.unpack("<i",b[q:q+4])[0]==5 or struct.unpack("<i",b[q:q+4])[0]%10==5:
            box=struct.unpack("<4d",b[q+4:q+36]); np_,npt=struct.unpack("<ii",b[q+36:q+44])
            parts=list(struct.unpack(f"<{np_}i",b[q+44:q+44+4*np_]))+[npt]
            res.append((box,q+44+4*np_,parts,names[i]))
        o=q+L;i+=1
    grid=defaultdict(list)
    for j,(bx,_,_,_) in enumerate(res):
        for x in range(int(bx[0]//5000),int(bx[2]//5000)+1):
            for y in range(int(bx[1]//5000),int(bx[3]//5000)+1): grid[x,y].append(j)
    def find(E,N):
        for j in grid.get((int(E//5000),int(N//5000)),()):
            bx,q,parts,nm=res[j]
            if not(bx[0]<=E<=bx[2] and bx[1]<=N<=bx[3]): continue
            ins=False
            for s,t in zip(parts,parts[1:]):
                v=struct.unpack(f"<{2*(t-s)}d",b[q+16*s:q+16*t]); xs=v[0::2]; ys=v[1::2]
                for k in range(len(xs)-1):
                    if (ys[k]>N)!=(ys[k+1]>N) and E<(xs[k+1]-xs[k])*(N-ys[k])/(ys[k+1]-ys[k])+xs[k]: ins=not ins
            if ins: return nm
    return find,names
M={"ek":"ek","ek-släktet":"ek","skogsek":"ek","skogsek/ek":"ek","ask":"ask","lönn":"lonn","skogslönn":"lonn","bok":"bok","lind":"lind","lind-släktet":"lind","skogslind":"lind","parklind":"lind","alm":"alm","alm-släktet":"alm","skogsalm":"alm","asp":"asp","tall":"tall","björk":"bjork","björk-släktet":"bjork","vårtbjörk":"bjork","glasbjörk":"bjork","oxel":"oxel","gran":"gran","sälg":"salg","al":"al","klibbal":"al","kastanj":"hastk","hästkastanj":"hastk","fågelbär":"fagelbar","sötkörsbär / fågelbär":"fagelbar","pil":"pil","pil (flera arter)":"pil","poppel":"poppel","poppel (utom asp)":"poppel","avenbok":"avenbok","lärk":"lark","lärk, europeisk":"lark","apel":"apel","apel, äpple":"apel","päron":"paron","rönn":"ronn"}
def score(p):
    p[:]=[r for r in p if r['lat']==r['lat']]
    bad=re.compile("dött|döende|låg|saknas|högstubbe|trädet|skadat|försämrad",re.I)
    by=defaultdict(list)
    for r in p:
        r["s"]=M.get(r["sp"],r["sp"]); r["ok"]=not bad.search(r["vit"]) and r["vit"]!=""
        if r["g"]<=1200 and r["ok"]: by[r["s"]].append(r["g"])
    for v in by.values(): v.sort()
    P={s:v[int(len(v)*.99)] for s,v in by.items() if len(v)>=60}
    for r in p: r["q"]=round(r["g"]/P[r["s"]],2) if r["s"] in P else 0
if __name__=="__main__":
    p=load(); find,names=reserves(); print(len(p),Counter(r["c"] for r in p)); print(names[0])
    print({c:Counter(r["vit"] for r in p if r["c"]==c).most_common(7) for c in "E F G M X AB O".split()})
    ours=[]
    for fn in glob.glob("data/cities/*.json"):
        d=json.load(open(fn))
        if d.get("country")=="Sweden":
            for t in d["trees"]: ours.append((t["location"]["latitude"],t["location"]["longitude"],t["id"]))
    print("ours",len(ours))
    for r in p:
        z=find(r["E"],r["N"]) if r["E"]==r["E"] and r["N"]==r["N"] else None
        if z: r["res"]=z.get("NAMN") or str(z)
        r["ours"]=next((i for la,lo,i in ours if abs(la-r["lat"])<.0005 and abs(lo-r["lon"])<.0009),None)
    score(p); json.dump(p,open(S+"/pool2.json","w"),ensure_ascii=False)
    print("test",ll(674032,6580822),"in res",sum("res" in r for r in p),"ours",sum(bool(r["ours"]) for r in p))
