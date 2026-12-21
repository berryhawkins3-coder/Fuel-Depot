# Independent Evaluation Scorecard: Starship Propellant Depot Boil-Off Concepts

> **Independent engineering feasibility analysis, modeled on SpaceX first-principles methodology. This is not an official SpaceX document.** Based on public information only.

This scorecard records every concept evaluated during the depot boil-off study, the verdict reached, the killed-concept post-mortems, and the analytical corrections made along the way. Figures are taken from the study's proposal documents and from the outputs of the modeling scripts in [\`models/\`](../models/README.md). Where a concept was evaluated only in the model outputs and no separate written verdict was preserved, the entry says so rather than inventing one.

## 1. Baseline

| Parameter | Value |
|---|---|
| Depot | Starship V3 depot: 9.0 m dia x 55 m stretched ship (36 m tank barrel, 1,200 m² surface), 1,500 t LOX/LCH4 (3.6:1 O:F) |
| Orbit | LEO 350 km baseline, 64% sunlit |
| Bare hull | 138.9 kW heat load (138,938 W), 42.31 t/day, 2.821%/day, broadside |
| Attitude | Pitching a bare stainless Starship nose-to-Sun cuts projected solar area 5.1x (324 m² to 63.6 m²), dropping heat load from 138.9 kW (2.82%/day) to 52.8 kW |
| MLI | 50-layer MLI under a Z-93 shroud (outer skin ~200 K) leaks ~0.65 W/m² plus ~620 W through penetrations, for 1.40 kW total (0.028%/day) |
| Cryogens | LOX: 90 K, h_fg = 213 kJ/kg (57.2% area); LCH4: 111 K, h_fg = 510 kJ/kg (42.8% area) |
| Environment | G_s = 1,361 W/m² (64% sunlit), Earth IR = 237 W/m², Albedo = 0.30, F_Earth = 0.32 |
| Cost basis | 10-depot fleet, 5-yr life, 2 fill cycles/yr (15,000 t/depot lifetime), 150 t tanker payload |

## 2. Scorecard Summary

| Concept | Role in study | Key figures | Verdict |
|---|---|---|---|
| **Stage 1: Subcooled Thermal-Battery Depot** (final recommendation) | LEO storage | ~350–690 d zero-vent hold (1–3 bar); 2.8 t dry; ~+$1.08/kg; 1.40 kW MLI leak; 3.13 GJ/K bulk capacity; 0.039 K/day warming | **Selected.** Zero cryocoolers, radiators, eclipse batteries, or solar wings |
| MLI Only (vent at 1 bar) / Block 1 Starfactory Passive Thermal Depot | LEO storage | 1.40 kW (0.028%/day); 2.5 t; +$1.02–$1.81/kg over a 30-day fill; +$2.22/kg at $50/kg, 90 d; 12–18 mo; TRL 8–9 | Retained as the hull and insulation basis of Stage 1; superseded by the thermal battery, which stops venting |
| Permanent Cryocooler ZBO per Depot / Block 2 Starlink-Powered Active ZBO | LEO long dwell | 0.00%/day; 5.5 t; +$3.47–$3.50/kg; 24–36 mo; TRL 7–8; 10.4 kW_e at 7.4 W_e/W_th, ~18.4 kW array with eclipse | **Fallback only**, planned on measured COP 0.067 |
| Stage 2: Fleet-Shared Cryo-Pack Tug | Re-chill beyond ~1–2 years | Claimed $0.32–$0.55/kg; corrected to ~$1.10–$2.10/kg | Optional reserve for storage beyond ~1–2 years |
| Stage 3: HEO / Cislunar Starlink Sunshield & Power Tug / Block 3 | Beyond LEO | ~0.005%/day; 250 W; 3.5 t; ~8.2 kg/yr argon; ~270 kW surplus; 30–42 mo; TRL 6–7 | Optional reserve, gated on HEO/cislunar depot operations |
| Vacuum-jacketed tank hull (1b) | Internal insulation | 158 t external-pressure buckling penalty | **Killed** |
| LEO flat free-flying sunward shield (2B-LEO) | External shield | 31.9 kW nadir leak; 0.65%/day; +$9–$27/kg | **Killed** |
| LEO open-ended rectangular hangar (2C) | External shield | 15.5 t custom 60 m truss; ~10x Stage 1 $/kg; 42–60 mo | **Killed** |
| LEO hybrid: MLI + small nose shield | External shield | 1,400 W to 1,100 W; +$4–$8/kg | **Killed** |
| Slush methalox | Thermal storage | Slush 30% solid: 876.4 d; slush 50% solid: 935.0 d zero-vent hold at 1.4 kW (vs 546.6 d for pad subcool, at 1 bar) | Evaluated in \`models/thermodynamics/model.py\`; not adopted (final design uses pad subcool) |
| Vapor-cooled shield (VCS) | Vent-gas heat recovery | Realistic mix reduction 21.7% (435 to 341 kg/day); ~972 kg Al shield + plumbing, ~300–500 kg total | Evaluated; still vents continuously |
| Elliptical / SSO orbits | Orbit selection | SSO penalty 470 m/s, −22.4% payload per tanker; elliptical 250x2000: +382 m/s, −18.4% | Evaluated in \`models/orbital_and_thermal/\`; LEO 350 km kept as baseline |
| Aerogel / foam insulation | Internal insulation | 10.9x to 298.7x the MLI leak of 1.40 kW | Evaluated; MLI retained |
| Methalox APU-powered cryocooler | Active cooling | APU $2.12–$67.93/kg vs solar-ZBO $1.91/kg | Evaluated; not adopted |
| Laser power beaming | Active cooling power | 5.7% end-to-end vs 30% onboard PV; 5.2x collector area | Evaluated; not adopted |
| Super Heavy depot / stripped SSTO | Larger depot | SH depot 3,650 t: 1.24x fractional boil-off improvement vs V3 | Evaluated; not adopted |
| TPS-pin snap-on MLI tiles | MLI installation | 4.9–7.7 t vs 2.5 t hand-wrapped blanket; ~15,400–22,200 tiles | Evaluated; not adopted |
| Tanker-raft / neighbour shading | Passive shading | Best case −42.3% (neighbour on Earth side, low-e facing depot, 9.5 m) | Evaluated in \`models/orbital_and_thermal/raft*.py\` |
| Low-absorptivity coatings | Passive | Photonic RC film 1.21 kW; nano PVDF-HFP 1.19 kW vs Z-93 1.40 kW (LEO nose-sun) | Candidate improvement to the MLI outer layer |

## 3. Final Roadmap (from the final proposal)

| Stage | Description | Gate |
|---|---|---|
| **Stage 1: Subcooled Thermal-Battery Depot** | MLI-wrapped Starfactory depot hull, low-absorptivity outer coating, nose-to-Sun attitude, mixing jet or recirculation loop and TVS; store pad subcool and let pressure rise instead of venting | Piggyback test on the Q1 2027 ship-to-ship propellant transfer demo |
| **Stage 2: re-chill, only beyond ~1–2 years of storage** | Fleet-shared detachable Cryo-Pack tug, corrected to ~$1.10–$2.10/kg. Permanent per-depot coolers are the fallback, planned on measured COP 0.067. Refreshing cold with subcooled tanker turnover is the no-new-hardware alternative. | Do not build until Stage 1 flight data demands it |
| **Stage 3: HEO / cislunar Starlink-derived sunshield and ~270 kW power tug** | ~0.005%/day boil-off, ~8.2 kg/yr argon, built from Starlink solar wings and argon Hall thrusters | Gated on HEO/cislunar depot operations |

### Q1 2027 flight-test gates

| Gate | Go | No-Go |
|---|---|---|
| Delivered subcool | Receiver within ~5 K of pad temperature | Most subcool lost before or during transfer: revisit tanker insulation and cadence |
| Stratification | Mixing keeps wall-to-bulk spread small | Mixing cannot prevent early saturation: thermal battery shortened; re-evaluate coolers |
| Hold time | Matches 350–690 d prediction within tolerance | Leak far above 1.4 kW: fix MLI installation before anything else |

## 4. Earlier 3-Stage Comparison (pre-thermal-battery iteration)

From the earlier proposal *"Starship Propellant Depot: 3-Stage Boil-Off Minimization Proposal"*, before the thermal-battery breakthrough.

| Stage | Orbit | Net Heat | Boil-Off | Dry Mass | Prop/yr | TRL | Time to Flight |
|---|---|---:|---:|---:|---:|---|---:|
| Baseline: Bare 304L Starship (Broadside) | LEO 350 km | 138,938 W | 2.821%/d | 0 kg | 0 kg | 9 | — |
| Proposal 1 — Block 1: Starfactory Passive Thermal Depot | LEO 350 km | 1,400 W | 0.028%/d | 2,500 kg | 0 kg | 8–9 | 12–18 mo |
| Proposal 2 — Block 2: Starlink-Powered Active ZBO Depot | LEO / long dwell | 0 W | 0.000%/d | 5,500 kg | 0 kg | 7–8 | 24–36 mo |
| Proposal 3 — Block 3: HEO / Cislunar Sunshield & Power Tug | HEO / cislunar / L1 | 250 W | 0.005%/d | 3,500 kg | 8 kg | 6–7 | 30–42 mo |

Heat-load breakdown (kW):

| Case | Direct Solar | Earth Albedo | Earth IR + Shield IR | Total |
|---|---:|---:|---:|---:|
| Bare Broadside | 107.2 | 19.1 | 13.7 | 138.9 kW |
| Bare Nose-to-Sun | 21.1 | 19.1 | 13.7 | 52.8 kW |
| Stage 1 MLI (LEO) | 0.3 | 0.3 | 0.8 | 1.4 kW |
| Stage 3 Shield (HEO) | 0 | 0 | 0.25 | 0.25 kW |

Stage descriptions as written then:

- **Proposal 1 — Block 1: Starfactory Passive Thermal Depot.** Stripped Starship V3 depot hull from the Starfactory line (no flaps, tiles, or legs), COTS 50-layer MLI, Z-93 white coating, nose-to-Sun attitude on existing RCS and reaction wheels. 99.0% heat cut to 1.40 kW (0.028%/day), 2.5 t, +$1.02–$1.81/kg over 30 days, one launch, 12–18 months, TRL 8–9.
- **Proposal 2 — Block 2: Starlink-Powered Active ZBO Depot.** Adds flight-qualified 90 K turbo-Brayton cryocoolers (10.4 kW_e) powered by Starlink V2 Mini solar arrays (~18.4 kW sized for eclipse) to the Stage 1 MLI hull. 0.00%/day, 5.5 t, +$3.47–$3.50/kg, 24–36 months, TRL 7–8. Removes tanker-cadence pressure for Artemis HLS and Mars windows.
- **Proposal 3 — Block 3: HEO / Cislunar Sunshield & Power Tug.** Deployed only beyond LEO (HEO, cislunar, L1, Mars staging), built from Starlink V2 Mini solar wings and Starlink argon Hall thrusters. 0.005%/day passive, 3.5 t, ~8.2 kg/yr argon, ~270 kW surplus for multi-depot hubs, 30–42 months, TRL 6–7. Station-keeping at 60,000 km needs 6.4 mN.

Earlier ROM cost basis: Stage 1 NRE $35M, unit $8M, ops $0.5M/yr; Stage 2 NRE $140M, unit $28M, ops $2.0M/yr; Stage 3 NRE $220M, unit $55M, ops $4.0M/yr. Stage 1 overhead at $50/kg launch, 30 d: +$1.37/kg (0.09 tankers lost). Stage 2 overtakes Stage 1 at 90 days with $100/kg launch (+$3.50 vs. +$3.53/kg) and at 180 days with $50/kg launch (+$3.48 vs. +$3.52/kg).

Earlier execution roadmap:

1. **Flight 1 (months 6–12): Subscale MLI + Cryo Transfer Demo.** Starship tanker with partial MLI/Z-93 panels plus ship-to-ship transfer demo. Measure installed MLI heat flux, seam losses, and ascent survivability against the 0.65 W/m² model.
2. **Flight 2 (months 12–18): Stage 1 LEO Depot.** Starfactory stretched depot, tiles/flaps/legs deleted, full MLI + Z-93 (2.5 t), nose-to-Sun on existing RCS/reaction wheels. Target <0.05%/day across a multi-tanker fill.
3. **Stage 2 (months 24–36): Starlink-Powered 90 K ZBO.** Add modular 90 K turbo-Brayton cryocoolers (10.4 kW_e, ~3 t) fed by Starlink V2 Mini arrays for 0.00%/day. Qualifies Mars-transit storage.
4. **Stage 3 (months 30–42): HEO / Cislunar Shield & Power Tug.** 900 m² shield from Starlink solar wings with Starlink argon Hall thrusters for HEO, NRHO, or L1 depots.

## 5. Killed-Concept Post-Mortems

### 5.1 Recorded in the earlier 3-stage proposal

| Killed Concept | Why It Was Cut |
|---|---|
| Vacuum-jacketed tank hull (1b) | 158 t external-pressure buckling penalty on the pad exceeds Starship payload. |
| LEO flat free-flying sunward shield (2B-LEO) | Earth IR + albedo from nadir still dump 31.9 kW: 0.65%/day, +$9–$27/kg. |
| LEO open-ended rectangular hangar (2C) | 15.5 t custom 60 m truss, ~10x Stage 1 $/kg, 42–60 mo, tanker docking proximity-ops risk. |
| LEO hybrid: MLI + small nose shield | Minimal gain: 1,400 W to 1,100 W, for a second free-flying vehicle and +$4–$8/kg. |

### 5.2 Evaluated in the novel-concept scouting rounds

- **Slush methalox** (\`models/thermodynamics/model.py\`, \`model3.py\`). Zero-vent hold at 1.4 kW: pad subcool LOX 66 K / CH4 96 K gives 66.11 GJ and 546.6 days; slush 30% solid gives 106.00 GJ and 876.4 days; slush 50% solid gives 113.10 GJ and 935.0 days. Slush 50% adds only an extra few % density (LOX solid ~1300+ kg/m3). Not adopted: the final design reaches ~350–690 days on pad subcool that SpaceX already produces, plus pressure rise.
- **Vapor-cooled shield (VCS)** (\`model.py\`, \`scout3_d.py\`). Ideal reduction at 250 K exit: LOX 40.8%, LCH4 36.2%, mix 39.0%. Realistic mix reduction 21.7%, giving 341 kg/day (0.0227%/day) and saving 95 kg/day. Shield mass: 0.3 mm Al over 1,200 m² = 972 kg (+plumbing ~300–500 kg total). A VCS only pays while gas is being vented, so it cannot deliver zero-vent storage.
- **Elliptical / SSO orbits** (\`orbits.py\`, \`thermal.py\`, \`balance.py\`, \`dv.py\`, \`trade.py\`). MLI leak with Z-93, nose-sun: LEO 350 1.40 kW; DD-SSO 550 1.32 kW; Ellip 250x2000 0.98 kW; Ellip 250x5000 0.63 kW; Ellip 250x10000 0.40 kW; Ellip 250x36000 0.17 kW; Circ 2000 0.66 kW. But delivered payload per tanker falls: DD-SSO penalty 470 m/s, 110.8 t (−22.4%); Ellip 250x2000 +382 m/s, 116.5 t (−18.4%); 250x5000 +905 m/s, 84.8 t (−40.6%); 250x10000 +1439 m/s, 56.8 t (−60.2%); 250x36000 +2378 m/s, 16.4 t (−88.5%); Circ 2000 +797 m/s, 90.9 t (−36.3%). Tanker flights to deliver 1,500 t rise from 10.51 (LEO) to 13.53 (DD-SSO) and 91.24 (250x36000).
- **Aerogel / foam** (\`foam.py\`). Conduction-only leak vs MLI 1.40 kW, 2.5 t: SOFI polyurethane foam 50 mm 83.6 kW (59.7x); aerogel blanket in vacuum 50 mm 22.8 kW (16.3x, 13.7 t); advanced aerogel vacuum 50 mm 15.2 kW (10.9x, 9.1 t). Even the best case is an order of magnitude worse than MLI and heavier.
- **Methalox APU-powered cryocooler** (\`scout3_b.py\`, \`scout3_c.py\`). ICE 30% with flight-predicted COP 0.135 consumes 275 kg/d vs 436 kg/d passive boil-off (saves 37%); with the EM-measured COP 0.067 it consumes 557 kg/d, more than passive boil-off. APU vs solar-ZBO: T=30 d APU $2.12 vs $1.91/kg at $200/kg delivered; T=365 d APU $14.40 vs $1.91/kg at $200, and $67.93 vs $1.91/kg at $1000. Exhaust CO2 + H2O can freeze on cold surfaces if the plume impinges. No flown methalox ICE heritage.
- **Laser power beaming** (\`scout3_b.py\`). Solar-to-depot electric via laser 5.7% vs onboard PV 30%; collector area ratio 5.2x. Needs 11.1 kW_e at the depot at 7.4 W/W (22.5 kW_e at 15.0 W/W). Two LEO satellites are mutually visible only up to ~4,281 km apart, so contacts are short passes.
- **Super Heavy depot / wet workshop and stripped SSTO** (\`scout3_c.py\`, \`scout3_d.py\`). Super Heavy depot 3,650 t: Q = 2.76 kW, 859 kg/d = 0.0235%/d, a 1.24x fractional improvement vs the V3 depot (0.0291%/d). 18 m depot of the same tank length: 14,600 t, 0.0137%/d, 2.12x. Super Heavy SSTO at Block 2 empty mass 275 t gives negative payload margin to LEO (−23 to −64 t depending on Isp); removing 27 engines saves 41 t (46 t installed).
- **TPS-pin snap-on MLI tiles** (\`model2.py\`). Hand-wrapped MLI blanket 50L + cover: 2.1 kg/m², 2.5 t. Tiles: 1 mm Al shell 5.2 kg/m² (6.2 t); 0.5 mm steel shell 6.4 kg/m² (7.7 t); carbon-composite shell 4.1 kg/m² (4.9 t). Hex tiles 25–30 cm flat-to-flat mean ~22,170 to ~15,396 tiles on 1,200 m², each attachment point a thermal bridge and seam.
- **Tanker raft / neighbour shading** (\`raft.py\`, \`raft2.py\`). Nose-to-tail train reduces leak only ~7% (1.287–1.305 kW). A neighbour on the Earth side of a nose-sun depot gives 0.84 kW (−39.9%, bare neighbour) to 0.81 kW (−42.3%, low-e facing depot) at 9.5 m spacing, at the cost of formation flying next to the depot.
- **Attached nose sunshade** (\`extra.py\`). Blocks nose solar only: Q = 1.30 kW (−6.9%); photonic coating + nose shade 1.20 kW.

## 6. Key Analytical Corrections

1. **Cryo-Pack energy-balance fix.** The fleet-shared Cryo-Pack tug was first claimed at $0.32–$0.55/kg (\`scout3_c.py\` / \`scout3_d.py\`: N=10 gives $0.32/kg, N=5 gives $0.55/kg, using a duty of 6/7 independent of N). A duty-cycle sizing error was found: a pack serving N depots must remove N depots' worth of heat, so its lift and mass scale with N. Corrected cost: ~$1.10–$2.10/kg. The corrected sizing is not reproduced by any script included in this repository.
2. **Creare 90 K cryocooler COP.** The engineering model measured 112 W at 90 K for 1,683 W compressor input, i.e. 15.03 W/W, COP 0.067. The 7.4 W/W (COP 0.135) flight figure is a prediction that assumes a redesigned recuperator. At the measured value, removing 1.4 kW takes 21.0 kW_e instead of 10.4 kW_e, roughly doubling power, array, and radiator size.
3. **Fill-campaign hold time.** The ~350–690 day range is for a 60-day fill with 75% subcool kept: ~350 d at 1 bar vs ~690 d at 3 bar. The "full and cold" table values (547 d at 1 bar, 890 d at 3 bar) are upper bounds counted from the moment the depot is full and cold.

## 7. Residual Risks Carried Forward

- Tanker chill retention, zero-g stratification (the main physics risk), tank pressure ceiling, and density loss as liquid warms: see [PROPOSAL.md, Section 3](PROPOSAL.md#3-brutal-honesty-what-can-kill-this).
- Pressurant heat input; different warming rates of LOX and LCH4 (mixture-average numbers ±20%); unmeasured installed MLI performance.
