import warnings, json; warnings.filterwarnings("ignore")
from astropy.utils import iers
iers.conf.auto_download=False; iers.conf.iers_degraded_accuracy='ignore'
from astropy.time import Time, TimeDelta
from astropy.coordinates import get_sun, TETE
import astropy.units as u
def at(t):
    s=get_sun(t).transform_to(TETE(obstime=t)); g=t.sidereal_time('apparent','greenwich')
    return s,(g-s.ra).wrap_at(180*u.deg).to(u.hourangle).value
out=[]
days=["Mon","Tues","Wed","Thurs","Fri","Sat","Sun"]
for d in range(1,9):
    t=Time(f"1867-07-{d:02d} 12:00:00",scale="ut1")
    for _ in range(3):
        s,ha=at(t); t=t-TimeDelta(ha*3600,format='sec')
    s,ha=at(t); tm=Time(f"1867-07-{d:02d} 12:00:00",scale="ut1")
    eq=(t-tm).sec
    h,m,sec=s.ra.hms; dg,dm,ds=s.dec.dms
    sd=959.63/s.distance.to(u.au).value
    wd=days[t.datetime.weekday()]
    out.append(dict(wd=wd,d=d,ra=f"{int(h)} {int(m):02d} {sec:05.2f}",dec=f"N.23 {int(dm):02d} {ds:04.1f}" if dg>=23 else f"N.22 {int(dm):02d} {ds:04.1f}",sd=f"15 {sd-900:04.2f}",eq=f"{int(eq//60)} {eq%60:05.2f}"))
    print(out[-1])
json.dump(out,open("eph.json","w"))
