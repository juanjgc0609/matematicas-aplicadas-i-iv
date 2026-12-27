"""Verificación independiente de las cifras narradas de V000 y V001 (cortes finales)."""
import numpy as np
from scipy.integrate import quad
v=lambda t:20+5*t*t; ts=np.linspace(0,2,5); print("L,R",0.5*v(ts[:-1]).sum(),0.5*v(ts[1:]).sum(),quad(v,0,2)[0])
r=lambda t:30*t*np.exp(-t/2); ts=np.linspace(0,8,7); h=8/6
print("pop L,R,exact",h*r(ts[:-1]).sum(),h*r(ts[1:]).sum(),quad(r,0,8)[0])
P=lambda t:40+5*t+(41/60)*t*(6-t); print("P quad",quad(P,0,6)[0])
for n in (6,26):
    ts=np.linspace(0,6,n+1);d=6/n;L=d*P(ts[:-1]).sum();R=d*P(ts[1:]).sum();print(n,L,R,abs(L-354.6)/354.6,abs(R-354.6)/354.6)
q=lambda t:14-(6583/3885)*t+(554/3885)*t*t-t**4/7770
print("q6",q(6),"vol",quad(q,0,6)[0], "min q on [0,6]",min(q(np.linspace(0,6,601))))
J1=lambda q:.8*q-50/q**2; print(J1(2),J1(5))
