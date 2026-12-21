# Fuel Depot: Subcooled Thermal-Battery Depot

> **This is an independent engineering feasibility analysis modeled on SpaceX first-principles methodology. It is not an official SpaceX document.** It is based on public information only; SpaceX internal depot thermal design is not public.

## Executive Summary

The **Subcooled Thermal-Battery Depot** stores the pad chill that SpaceX already produces as orbital cold. SpaceX already chills LOX to ~66–67 K and LCH4 to ~96 K on the Starbase pad to densify it. Wrapped in MLI, 1,500 t of that propellant holds **3.13 GJ per kelvin**, so the **1.4 kW** MLI leak warms it only **0.039 K/day**. If the liquid absorbs the heat and tank pressure is allowed to rise to the tank limit instead of venting at 1 bar, the depot holds for months with no active cooling.

| Parameter | Value |
|---|---|
| Depot | 1,500 t V3 Starship Depot, LOX/LCH4 at 3.6:1, 1,200 m² surface |
| Baseline orbit | 350 km LEO, nose-to-Sun attitude |
| Zero-vent storage | ~350–690 days (1–3 bar; 60-day fill, 75% of pad subcool delivered) |
| Active cooling | Zero cryocoolers, radiators, eclipse batteries, or solar wings |
| Dry mass added | ~2.8 t (vs 5.5 t+ for cryocooler ZBO) |
| Thermal overhead | ~+$1.08/kg (vs +$3.50/kg for cryocooler ZBO) at $50/kg launch, 90-day dwell |
| New ground equipment / vehicle programs | 0 / 0 |
| First hardware test | Piggyback on the Q1 2027 ship-to-ship propellant transfer demo |

The proposal follows the 5-Step Algorithm: question the 1 bar venting requirement, delete the cryocooler system, simplify to MLI + low-absorptivity coating + one mixing jet (plus TVS), accelerate by testing on a flight that is already booked, and automate last. The decision requested is to add subcool-retention and stratification objectives to the Q1 2027 demo and hold all cryocooler work until that data is in.

## Comparison of Architectures

| | Stage 1: Subcooled Thermal-Battery Depot | Stage 2: Fleet-Shared Cryo-Pack Tug | Stage 3: HEO / Cislunar Starlink Sunshield | Permanent Cryocooler ZBO per Depot |
|---|---|---|---|---|
| Role | Recommended LEO depot | Optional reserve: re-chill only beyond ~1–2 years of storage | Optional reserve beyond LEO | Fallback, planned on measured COP 0.067 |
| Principle | Store pad subcool; let pressure rise instead of venting | Detachable tug re-cools depots in rotation | Starlink-derived sunshield and ~270 kW power tug; Earth IR, albedo, and drag vanish beyond LEO | 90 K turbo-Brayton cryocoolers hold setpoint continuously |
| Performance | ~350–690 d zero-vent hold | Re-cools after sensible warming | ~0.005%/day boil-off; ~8.2 kg/yr argon | 0.00%/day, unlimited while powered |
| Dry mass | 2.8 t | Fleet-shared | 3.5 t (earlier Block 3 figure) | 5.5 t+ |
| Thermal overhead | ~+$1.08/kg | ~$1.10–$2.10/kg (corrected from claimed $0.32–$0.55/kg) | Earlier Block 3 model: ~+$6.5–$7.4/kg | +$3.50/kg |
| Active hardware | Mixing jet / TVS only | Cryocoolers, radiators, solar, batteries on the tug | Starlink solar wings, argon Hall thrusters | Cryocoolers, radiators, batteries, solar wings |

Alternatives: refreshing cold with subcooled tanker turnover is the no-new-hardware alternative to Stage 2.

## Repository Map

| Path | Contents |
|---|---|
| [README.md](README.md) | This summary |
| [docs/PROPOSAL.md](docs/PROPOSAL.md) | Full engineering proposal: 5-Step Algorithm, physics and economics, kill risks, Q1 2027 flight-test gates, Stage 2/3 reserves, precedent mapping |
| [docs/EVALUATION_SCORECARD.md](docs/EVALUATION_SCORECARD.md) | Scorecard of all evaluated concepts, killed-concept post-mortems, and analytical corrections |
| [docs/ARCHITECTURE_EVOLUTION.md](docs/ARCHITECTURE_EVOLUTION.md) | How the study evolved from MLI vs. sunward shield to the thermal-battery breakthrough |
| [models/README.md](models/README.md) | Index of modeling scripts, what each calculates, and how to run them |
| [models/thermodynamics/](models/thermodynamics/) | Subcooling, slush, vapor-cooled shield, station-keeping boil-off, closed-tank hold, TPS-pin tiles, density |
| [models/orbital_and_thermal/](models/orbital_and_thermal/) | Orbit environments, MLI and coating leak, delta-v and payload trades, foam/aerogel, tanker-raft shading, JSON outputs |
| [models/cryo_pack_and_concepts/](models/cryo_pack_and_concepts/) | Cryo-Pack tug, methalox APU, power beaming, super-depots, thermal battery |

## Quickstart

Most scripts use only the Python standard library. \`orbits.py\`, \`thermal.py\`, \`extra.py\`, \`raft.py\`, and \`rest.py\` also need **numpy**.

~~~bash
python3 -m pip install numpy   # only needed for the numpy scripts

python3 models/thermodynamics/model.py
python3 models/cryo_pack_and_concepts/scout3_model.py

cd models/orbital_and_thermal
python3 balance.py
python3 thermal.py     # regenerates thermal_orbits.json
~~~

See [models/README.md](models/README.md) for the full list and run notes.
