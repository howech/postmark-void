import warnings, json, math; warnings.filterwarnings("ignore")
from astropy.utils import iers
iers.conf.auto_download=False; iers.conf.iers_degraded_accuracy='ignore'
from astropy.time import Time, TimeDelta
from astropy.coordinates import get_sun, TETE
import astropy.units as u
PARIS=2+20/60+14/3600  # deg E of Greenwich (2°20'14")
def sun(t):
    s=get_sun(t).transform_to(TETE(obstime=t)); g=t.sidereal_time('apparent','greenwich'); return s,g
def dms(x,secprec=0):
    sgn='-' if x<0 else ''; x=abs(x); d=int(x); m=int((x-d)*60); s=(x-d-m/60)*3600
    return d,m,round(s,secprec)
def hms(hours):
    h=int(hours); m=int((hours-h)*60); s=(hours-h-m/60)*3600; return h,m,s
rows=[]
days=["Vendredi","Samedi","Dimanche","Lundi","Mardi","Mercredi","Jeudi"]
for d in range(1,16):
    # Paris mean noon = UT 12h - PARIS/15 h
    t=Time(f"1867-11-{d:02d} 12:00:00",scale='ut1')-TimeDelta(PARIS/15*3600,format='sec')
    s,g=sun(t)
    ha=((g - s.ra).wrap_at(180*u.deg).deg + PARIS)  # local hour angle at Paris, deg
    eot_min = ha/15*60   # apparent - mean at Paris mean noon, minutes
    tm_midi_vrai = 12 - eot_min/60
    sd=959.63/s.distance.to(u.au).value
    wd=["Lundi","Mardi","Mercredi","Jeudi","Vendredi","Samedi","Dimanche"][t.datetime.weekday()]
    rows.append(dict(d=d,wd=wd,ra=s.ra.hms,dec=-s.dec.deg,tm=tm_midi_vrai,sd=sd))
out=[]
for r in rows:
    h,m,sec=r['ra']; dd,dm,ds=dms(r['dec'],1); th,tm_,ts=hms(r['tm'])
    out.append(dict(d=r['d'],wd=r['wd'],ra=f"{int(h)} {int(m):02d} {sec:05.2f}",dec=f"{dd} {dm:02d} {ds:04.1f}",tm=f"{th} {tm_:02d} {ts:05.2f}",sd=f"16 {r['sd']-960:04.1f}"))
    print(out[-1])
json.dump(out,open('cdt.json','w'))
# Nemo sight 8 Nov 1867
lat=30+7/60; lonP=137.25; lonG=lonP+PARIS
t=Time("1867-11-08 03:00:00",scale='ut1')
for _ in range(4):
    s,g=sun(t); lha=(g-s.ra).wrap_at(180*u.deg).deg+lonG
    lha=(lha+180)%360-180
    t=t-TimeDelta(lha/15*3600/1.0027,format='sec')
s,g=sun(t)
dec=s.dec.deg; zd=lat-dec; hv=90-zd
sd=959.63/s.distance.to(u.au).value/3600
hp=8.794/3600/s.distance.to(u.au).value
dip=1.76*math.sqrt(3.0)/60   # deg, eye 3 m
refr=1/math.tan(math.radians(hv+7.31/(hv+4.4)))/60
par=hp*math.cos(math.radians(hv))
hs=hv-sd+refr-par+dip
paris_mt=(t.datetime.hour+t.datetime.minute/60+t.datetime.second/3600+t.datetime.microsecond/3.6e9 + PARIS/15)%24
lmt_app_noon=(paris_mt + lonP/15)%24
print("UT",t.iso,"dec",dec,"zd",zd,"hv",hv,"hs",hs,"sd",sd*60,"dip",dip*60,"refr-par",(refr-par)*60,"ParisMT",paris_mt,"LMT",lmt_app_noon)
json.dump(dict(dec=dec,zd=zd,hv=hv,hs=hs,sd=sd,dip=dip,rp=refr-par,pmt=paris_mt,lmt=lmt_app_noon,lat=lat),open('sight.json','w'))
