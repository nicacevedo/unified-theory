import mpmath as mp
r=1
Phi=lambda s: ((1+s)*mp.log(1+s)+(1-s)*mp.log(1-s))/2 if s<1 else mp.log(2)
for f in [0.5,0.1,0.01]:
    c=r/(2*(f+r))*(mp.digamma(1+f/(2*r))+mp.euler+2*mp.log(2))
    ideal=mp.quad(lambda t: f*mp.e**(-f*t)*Phi(mp.e**(-r*t)),[0,1,10,mp.inf])
    print(f, mp.log(2)-c, ideal, f*(mp.log(2)-mp.pi**2/24))
