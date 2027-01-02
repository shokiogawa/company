import json
# month-end NAV, Jan 2024..Nov 2026, then 2026-12-30
P=[22065,23162,24097,24470,24994,26442,25027,24551,24913,26623,26586,27686,
   27705,26392,25579,24519,26263,27500,28978,29225,30410,32308,32705,33365,
   33732,34542,32176,35897,37737,38017,37521,38905,37791,37716,36180,37329]
J={0:20756,12:27473,24:33507}; LOW=22305
buy=lambda m:J.get(m,P[m-1])
def check05():
    u=sum(30/buy(m) for m in range(36)); return u*37329
def run(sell_price=LOW,skip=6,m0=3.0):
    A=[0];B=[0];ua=0;ub=0;ca=cb=0;cash=0;low=None
    for m in range(36):
        ua+=m0/buy(m);ca+=m0
        if m<=15: ub+=m0/buy(m);cb+=m0
        if m==15:
            low=(ua*LOW-ca); cash=ub*sell_price; ub=0
        if m>15+skip: ub+=m0/buy(m);cb+=m0
        A.append(ua*P[m]-ca); B.append(cash+ub*P[m]-cb)
    return A,B,low,ca,cb,cash
if __name__=='__main__':
    print('05 check 積立',round(check05(),1),'(published 1404.2)')
    A,B,low,ca,cb,cash=run()
    print('low 4/9',round(low,2),'cash',round(cash,2)); print('cont',ca,round(ca+A[-1],2),round(A[-1],2)); print('sold',cb,round(cb+B[-1],2),round(B[-1],2)); print('diff',round(A[-1]-B[-1],2))
    # LIMO comparison, NAV 37162 on 2026-10-23, 34 months
    u=sum(3/buy(m) for m in range(34));print('LIMO-like A',round(u*37162-102,2),'(31.74)')
    ub=sum(3/buy(m) for m in range(22,34));print('LIMO-like C',round(cash-48+ub*37162-36,2),'(-2.01)')
    for nm,sp,sk in [('sell Apr end',24519,6),('resume next month',LOW,0),('skip3',LOW,3),('skip12',LOW,12)]:
        a,b,*_=run(sp,sk);print(nm,round(a[-1]-b[-1],1),'sold profit',round(b[-1],1))
    print([round(x,1) for x in A]);print([round(x,1) for x in B])
