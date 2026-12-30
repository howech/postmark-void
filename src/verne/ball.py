import math, json
m=4.0; d=0.076; A=math.pi*d*d/4; Cd=0.16; g=9.81
def shoot(v0,el):
    x=y=0.0; vx=v0*math.cos(math.radians(el)); vy=v0*math.sin(math.radians(el)); t=0; dt=0.01
    while True:
        rho=1.225*math.exp(-y/8500); v=math.hypot(vx,vy); k=0.5*rho*Cd*A/m
        ax=-k*v*vx; ay=-g-k*v*vy
        nx=x+vx*dt; ny=y+vy*dt; vx+=ax*dt; vy+=ay*dt; t+=dt
        if ny<0: return x+(nx-x)*(y/(y-ny)), t, math.degrees(math.atan2(-vy,vx))
        x,y=nx,ny
for v0 in (650,700,750,800):
    best=max((shoot(v0,e)[0],e) for e in range(20,50,2)); print(v0,best)
