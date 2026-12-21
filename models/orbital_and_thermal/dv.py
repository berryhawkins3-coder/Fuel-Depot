import math
MU=3.986004418e14; RE=6371e3; G0=9.80665
def vc(r): return math.sqrt(MU/r)
def vp_ell(rp,ra):
    a=(rp+ra)/2
    return math.sqrt(MU*(2/rp-1/a))
print("Insertion delta-v penalty vs circular 350 km (perigee burn from 350 km circular reference), and vs direct insertion")
r350=RE+350e3
for hp,ha in [(250,2000),(250,5000),(250,10000),(250,36000),(350,2000),(2000,2000),(550,550)]:
    rp=RE+hp*1e3; ra=RE+ha*1e3
    # from circular 350: transfer ellipse 350 -> rp? assume tanker inserts at  perigee of target if hp<=350; compute from 350 circular to target perigee via Hohmann if different
    # Case: launch vehicle injects directly at perigee. Compare inertial speed needed at perigee vs circular speed at 350
    v_needed = vp_ell(rp,ra) if ha!=hp else vc(rp)
    # if perigee differs from 350, the launcher also changes altitude; compare to circular at that perigee too
    dv_vs_350circ = v_needed - vc(r350)
    dv_vs_pericirc = v_needed - vc(rp)
    print(f"{hp}x{ha}: v_perigee={v_needed:.0f} m/s; excess vs circular at same perigee={dv_vs_pericirc:.0f} m/s; vs 350km circular speed={dv_vs_350circ:.0f} m/s")

# plane change
for i in [28.5,53,97.6]:
    pass
veq=465.1
print("\nEarth-rotation assist = 465*cos(i):")
for i in [26,28.5,33,53,97.6]:
    print(f"  i={i}: {veq*math.cos(math.radians(i)):.0f} m/s")
print("SSO penalty vs i=28.5: %.0f m/s"%(veq*(math.cos(math.radians(28.5))-math.cos(math.radians(97.6)))))

# payload model: ship from staging
print("\nPayload sensitivity (ship stage rocket equation), delivered = m0*exp(-dv/ve) - mdry")
for mdry, mprop, isp, dv0, label in [(120e3,1500e3,370,6600,'V3-ish 120t dry, 1500t prop'),(150e3,1600e3,370,6600,'150t dry'),(100e3,1500e3,365,6800,'100t dry')]:
    m0=mdry+mprop; ve=isp*G0
    base=m0*math.exp(-dv0/ve)-mdry
    print(f"-- {label}: baseline delivered {base/1e3:.1f} t at dv={dv0}")
    for ddv in [50,100,200,300,416,470,600,800,1500,3200]:
        new=m0*math.exp(-(dv0+ddv)/ve)-mdry
        print(f"   +{ddv:5d} m/s -> {new/1e3:7.1f} t ({100*(new/base-1):+.1f}%), loss {(base-new)/1e3:.1f} t")
