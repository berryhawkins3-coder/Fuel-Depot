from thermal import *
import json
res={}
for name,hp,ha,inc,rf in [('Ellip 250x36000',250,36000,math.radians(28.5),raan_avg),('Circ 2000',2000,2000,math.radians(28.5),raan_avg)]:
    for att in ['nose-sun','along-track']:
        o=simulate(hp,ha,inc,rf,att,N=120,nlam=8)
        res[name+'|'+att]=o
        print(f"{name:16s} {att:11s} ecl={o['ecl']:.3f} | SIDE sun {o['sun_side']:6.1f} alb {o['alb_side']:5.1f} ir {o['ir_side']:5.1f} sp {o['space_side']:.3f} | NOSE sun {o['sun_nose']:6.1f} alb {o['alb_nose']:5.1f} ir {o['ir_nose']:5.1f} | TAIL sun {o['sun_tail']:5.1f} alb {o['alb_tail']:5.1f} ir {o['ir_tail']:5.1f}", flush=True)
json.dump(res,open('rest.json','w'))
