import math, numpy as np
SIG=5.670374419e-8; S0=1361.0
R=4.5
D=9; L=60
A_side=math.pi*D*L; A_end=math.pi*R*R

def shade_fraction(sep, direction, n=4000):
    """Fraction of depot barrel surface for which the neighbour cylinder blocks the given direction (2D cross-section).
    sep: center spacing. direction: unit vector in cross-section plane pointing TOWARD the source."""
    blocked=0
    phis=np.linspace(0,2*math.pi,n,endpoint=False)
    d=np.array(direction,float); d/=np.linalg.norm(d)
    c2=np.array([sep,0.0])
    for ph in phis:
        p=np.array([R*math.cos(ph),R*math.sin(ph)])
        nrm=p/R
        if np.dot(nrm,d)<=0:  # surface facing away from source: not illuminated anyway; exclude from illuminated set
            continue
        # ray p + t d, t>0 intersects neighbour?
        oc=p-c2
        b=np.dot(oc,d); c=np.dot(oc,oc)-R*R
        disc=b*b-c
        if disc>0:
            t=-b-math.sqrt(disc)
            if t>1e-9: blocked+=1
    # illuminated count
    illum=sum(1 for ph in phis if np.dot(np.array([math.cos(ph),math.sin(ph)]),d)>0)
    return blocked/illum

print("Side-by-side pair, sun in cross-section plane from the neighbour side:")
for sep in [9.0,9.5,10.0,12.0,15.0,20.0]:
    f=shade_fraction(sep,(1,0))
    print(f"  spacing {sep:4.1f} m: fraction of sun-facing barrel blocked = {f:.3f}")

# Earth is extended source: nadir direction, neighbour on nadir side. integrate over Earth angular radius
def earth_block_fraction(sep, alt_km=350, n=2000):
    rho=math.asin(6371/(6371+alt_km))
    # source directions within +-rho of nadir, weight by... approx uniform in angle times cos? use radiance weighting later; simple average over angle with Lambertian approx
    angs=np.linspace(-rho,rho,61)
    vals=[]; w=[]
    for a in angs:
        d=(math.sin(a), -math.cos(a))  # nadir = -y
        # neighbour located on nadir side: center at (0,-sep). rotate so neighbour side is +x? redo: put neighbour along -y
        vals.append(shade_fraction_general(sep,a))
    return np.mean(vals)

def shade_fraction_general(sep, a, n=3000):
    # neighbour center at (0,-sep); source direction from surface toward Earth: angle a from nadir (-y)
    d=np.array([math.sin(a), -math.cos(a)])
    c2=np.array([0.0,-sep])
    phis=np.linspace(0,2*math.pi,n,endpoint=False)
    blocked=0; facing=0
    for ph in phis:
        p=np.array([R*math.cos(ph),R*math.sin(ph)]); nrm=p/R
        if np.dot(nrm,d)<=0: continue
        facing+=1
        oc=p-c2; b=np.dot(oc,d); c=np.dot(oc,oc)-R*R; disc=b*b-c
        if disc>0:
            t=-b-math.sqrt(disc)
            if t>1e-9: blocked+=1
    return blocked/max(facing,1)
print("\nNeighbour on nadir side, blocking Earth (extended source, LEO 350 km angular radius):")
for sep in [9.0,9.5,10.0,12.0,15.0]:
    print(f"  spacing {sep:4.1f} m: Earth-facing barrel fraction blocked = {earth_block_fraction(sep):.3f}")

# view factor from depot to neighbour (for IR exchange), 2D infinite cylinders equal radii
def vf_cyl(sep):
    X=sep/(2*R)
    # view factor from one infinite cylinder to the other equal cylinder
    return (1/math.pi)*(math.sqrt(X*X-1)+math.asin(1/X)-X)
print("\nView factor cylinder->parallel cylinder:")
for sep in [9.0,9.5,10,12,15,20]:
    print(f"  spacing {sep}: F={vf_cyl(sep):.3f}")
