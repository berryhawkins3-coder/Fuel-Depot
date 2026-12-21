import math
SIG=5.670374419e-8
D=9;L=60;R=4.5
A_side=math.pi*D*L; A_end=math.pi*R*R; A_wet=A_side+2*A_end
Tc=95.0
# baseline LEO nose-sun fluxes
side=(0.0,40.8,78.7); nose=(825.4,6.5,85.3); tail=(0.0,87.5,85.3)
def T(fl,al,ep,extra_ir=0.0):
    s,a,ir=fl
    return ((al*(s+a)+ep*(ir+extra_ir))/(ep*SIG))**0.25
def drive(Ts):
    return (A_side*max(Ts['side']**4.67-Tc**4.67,0)+A_end*max(Ts['nose']**4.67-Tc**4.67,0)+A_end*max(Ts['tail']**4.67-Tc**4.67,0))/A_wet
base=drive({'side':T(side,.15,.9),'nose':T(nose,.15,.9),'tail':T(tail,.15,.9)})
C=1.40/base
def Q(Ts): return C*drive(Ts)
print('baseline', Q({'side':T(side,.15,.9),'nose':T(nose,.15,.9),'tail':T(tail,.15,.9)}))

# neighbour outer skin temps (orbit avg) for various coatings, nose-sun, LEO
print('\nNeighbour (empty tanker) skin temps, nose-sun LEO:')
for nm,al,ep in [('bare SS',0.4,0.2),('white Z-93',0.15,0.9),('photonic',0.027,0.969)]:
    print(f"  {nm}: side {T(side,al,ep):.0f} K, nose {T(nose,al,ep):.0f} K, tail {T(tail,al,ep):.0f} K")

# Case A: nose-to-tail train along sun line, sunward ship ahead of depot nose. Gap g between nose of depot and tail of leader.
# view factor disk to disk coaxial radius R separated by g: F = (1/(2R^2))*(S - sqrt(S^2 - 4 R^4)) with S = 2R^2 + g^2? 
def vf_disk(g):
    x=g/R
    # coaxial equal disks radius R
    X=2+x*x
    return 0.5*(X-math.sqrt(X*X-4))
print('\nCase A: nose-to-tail train (leader shades depot nose). Leader tail faces depot nose.')
for g in [1,5,10,20,50]:
    F=vf_disk(g)
    for nm,al,ep in [('leader bare SS',0.4,0.2),('leader white',0.15,0.9)]:
        # leader tail temp
        Tl=T(tail,al,ep)
        # depot nose: solar blocked ~fully if aligned; receives leader tail IR * F plus Earth IR on remaining view
        # approx: nose sees leader with F, rest of hemisphere mostly space/earth as before scaled by (1-F)
        s,a,ir=nose
        q = 0.15*a*(1-F) + 0.9*(ir*(1-F) + ep*SIG*Tl**4 * F)
        Tn=(q/(0.9*SIG))**0.25
        Ts={'side':T(side,.15,.9),'nose':Tn,'tail':T(tail,.15,.9)}
        print(f"  gap {g:3d} m F={F:.3f} {nm} (tail {Tl:.0f} K): depot nose {Tn:.0f} K -> Q={Q(Ts):.3f} kW ({100*(Q(Ts)/1.4-1):+.1f}%)")

# Case B: broadside depot (along-track), neighbour on sun side. Compare to broadside baseline.
bs_side=(160.7,45.9,86.7); bs_end=(278.7,37.9,71.4)
base_bs=drive({'side':T(bs_side,.15,.9),'nose':T(bs_end,.15,.9),'tail':T(bs_end,.15,.9)})
Qbs=C*base_bs
print(f"\nBroadside single depot Q={Qbs:.2f} kW")
# neighbour sun-side: blocks direct solar on depot barrel (~100%), but its facing side radiates IR.
# depot sun-facing half receives neighbour IR. Use view factor ~0.17 of whole cylinder -> portion of sunlit half.
for sep,F in [(9.5,0.168),(12,0.126),(20,0.073)]:
  for nm,al,ep in [('neighbour bare',0.4,0.2),('neighbour white',0.15,0.9)]:
    Tn=T(bs_side,al,ep)  # neighbour side temp approx
    # depot side average: remove direct solar; add neighbour emission*F_cyl (avg over depot barrel)
    s,a,ir=bs_side
    q = 0.15*(0.0*(s)+a) + 0.9*ir + 0.9*(ep*SIG*Tn**4)*F  # assume neighbour surface emissivity ep toward depot
    Tside=(q/(0.9*SIG))**0.25
    Ts={'side':Tside,'nose':T(bs_end,.15,.9),'tail':T(bs_end,.15,.9)}
    print(f"  sep {sep} {nm} (side {Tn:.0f} K): depot side {Tside:.0f} K -> Q={Q(Ts):.2f} kW vs broadside {Qbs:.2f}, vs nose-sun baseline 1.40 ({100*(Q(Ts)/1.4-1):+.1f}%)")

# Case C: neighbour on nadir side blocking Earth IR/albedo, nose-sun depot
print('\nCase C: neighbour on Earth side of nose-sun depot')
for sep,blk,F in [(9.5,0.433,0.168),(12,0.32,0.126)]:
  for nm,al,ep in [('neighbour bare',0.4,0.2),('neighbour white',0.15,0.9),('neighbour low-e facing depot (eps 0.05)',0.15,0.05)]:
    Tnb=T(side,0.15,0.9) if 'low-e' not in nm else T(side,0.15,0.9)
    # neighbour temp set by its own environment; if low-e coating on depot-facing side, outer side still white; temp similar ~197K
    s,a,ir=side
    emit_nb = ep*SIG*Tnb**4
    q = 0.15*a*(1-blk) + 0.9*ir*(1-blk) + 0.9*emit_nb*F + 0.9* (ir*0.0)
    # blocked fraction applies to Earth IR & albedo incident; neighbour occupies F of view
    Tside=(q/(0.9*SIG))**0.25
    Ts={'side':Tside,'nose':T(nose,.15,.9),'tail':T(tail,.15,.9)}
    print(f"  sep {sep} {nm}: depot side {Tside:.0f} K (baseline {T(side,.15,.9):.0f}) -> Q={Q(Ts):.2f} kW ({100*(Q(Ts)/1.4-1):+.1f}%)")

# Case D: broadside sun shading equivalent by attitude only already; evaluate raft of 3: one sunward, one nadir
