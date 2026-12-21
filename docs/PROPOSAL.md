# Engineering Proposal: Subcooled Thermal-Battery Depot (Delete the Cryocoolers)

> **Independent engineering feasibility analysis, modeled on SpaceX first-principles methodology. This is not an official SpaceX document.** Based on public information only; SpaceX internal depot thermal design is not public.

*An independent proposal, written in the format of the SpaceX internal engineering changes that won approval: question the requirement, delete the part, show the physics, name the failure modes, and prove it on a flight that is already scheduled. The depot stores the pad chill SpaceX already produces as orbital cold, holding propellant for ~350–690 days with zero venting and no cryocoolers.*

## Memo Contents

- [Header](#header)
- [1. The 5-Step Algorithm Applied to Depot Boil-Off](#1-the-5-step-algorithm-applied-to-depot-boil-off)
- [2. First-Principles Physics & Economics](#2-first-principles-physics--economics)
- [3. Brutal Honesty: What Can Kill This](#3-brutal-honesty-what-can-kill-this)
- [4. Immediate Hardware-Rich Flight Test (Q1 2027 Ship-to-Ship Demo)](#4-immediate-hardware-rich-flight-test-q1-2027-ship-to-ship-demo)
- [5. Scaling Beyond LEO (Optional Future Blocks Only)](#5-scaling-beyond-leo-optional-future-blocks-only)
- [6. Appendix: Precedent Mapping](#6-appendix-precedent-mapping)
- [Appendix A: Interactive Economics Model (All Launch-Cost and Dwell Combinations)](#appendix-a-interactive-economics-model-all-launch-cost-and-dwell-combinations)
- [Sources](#sources)

## Header

| | |
|---|---|
| **Proposal** | Subcooled Thermal-Battery Depot: store pad chill as orbital cold; let tank pressure rise instead of venting |
| **Objective** | Zero-vent cryogenic storage in LEO for the full tanker aggregation and departure window, at minimum mass, cost, and schedule |
| **What gets deleted** | 90 K cryocoolers, cryocooler radiators, eclipse batteries, deployable depot solar wings, and the continuous-vent control mode |
| **Net delta** | −2.7 t dry mass vs cryocooler ZBO (2.8 t vs 5.5 t); +$1.08/kg vs +$3.50/kg; 0 new ground equipment; 0 new vehicle programs |
| **First hardware test** | Piggyback on the Q1 2027 ship-to-ship propellant transfer demo: instrument temperatures, pressures, and delivered subcool |
| **Decision requested** | Approve adding the subcool-retention and stratification objectives to the Q1 2027 demo; hold all cryocooler work until that data is in |
| **Status** | Independent proposal modeled on SpaceX engineering practice; not a SpaceX document |

The ask in one line: stop throwing away cold. SpaceX already chills LOX to ~66–67 K and LCH4 to ~96 K on the Starbase pad to densify it. Wrapped in MLI, 1,500 t of that propellant holds 3.13 GJ per kelvin, so a 1.4 kW leak warms it only 0.039 K/day. Let the liquid absorb the heat and let pressure rise to the tank limit, and the depot holds for many months with no active cooling at all. The best part is no part.

## 1. The 5-Step Algorithm Applied to Depot Boil-Off

1. **Question every requirement: who says a LEO depot vents at 1 bar and needs cryocoolers?**
   Venting at 1 bar and holding saturation temperature are launch-vehicle habits, not physics requirements for a depot. A depot does not need to keep propellant at boiling point; it needs to deliver it. Name the owner of any requirement that forces a 1 bar setpoint or a zero-boil-off cooler suite, and ask why.

2. **Delete any part you can: delete the cryocooler system**
   Remove the 90 K turbo-Brayton cryocoolers, their radiators, eclipse batteries, and deployable solar wings from LEO and lunar depots. Replace them with what already exists: pad subcooling (the same densification SpaceX flew on Falcon 9 Full Thrust in 2015) plus controlled pressure rise. 1,500 t of subcooled methalox is a 3.13 GJ/K thermal battery.

3. **Simplify and optimize: MLI, low-absorptivity coating, one mixing jet**
   Keep the MLI-wrapped Starfactory depot hull with a low-absorptivity outer coating and nose-to-Sun attitude. Add a mixing jet or recirculation loop and a thermodynamic vent system. No new parts beyond that.

4. **Accelerate cycle time: test on a flight that is already booked**
   The Q1 2027 ship-to-ship transfer demo can measure delivered subcool, mixing, and installed MLI leak with sensors only. No dedicated test article.

5. **Automate: last, and only if needed**
   Closed-loop pressure and mixing control comes after the flight data. Nothing here is automated before it is proven.

> **Result:** ~350–690 days of zero-vent hold at ~+$1.08/kg, with zero new ground equipment and zero new vehicle programs. If the algorithm is followed and nothing needs to be added back, we probably did not delete enough. The first candidate to revisit is whether the TVS itself can be deleted in favor of passive pressure management.

## 2. First-Principles Physics & Economics

*Thermal overhead per kg stored. 10-depot fleet, 5-year life, 2 fills per year, 150 t tanker payload.*

Heat leak does not have to become boil-off. In a closed, mixed tank, leak becomes sensible heat in the bulk liquid: Q = m·cp·ΔT. Boiling starts only when the bulk reaches saturation at the tank pressure. Starting cold and allowing pressure to rise therefore buys time that a saturated, 1 bar tank does not have.

| Metric | Bare Depot | Cryocooler ZBO | Subcooled Thermal Battery |
|---|---:|---:|---:|
| Heat leak | 139 kW | 1.40 kW before cooling | 1.40 kW (MLI + low-αs coating) |
| Bulk warming | n/a (boils) | Held at setpoint | 0.039 K/day |
| Boil-off | 42.3 t/day | 0.00%/day | Zero until hold ends |
| Zero-vent hold | 0 d | Unlimited while powered | 350–690 d (1–3 bar) |
| Dry mass added | 0 | 5.5 t+ | 2.8 t |
| Active hardware | None | Cryocoolers, radiators, batteries, solar wings | Mixing jet / TVS only |
| Overhead at $50/kg, 90 d | see chart | +$3.50/kg | +$1.08/kg |
| Cryocooler COP basis | n/a | Measured 0.067 vs predicted 0.135 | Not applicable |

Creare's engineering model measured 112 W of cooling at 90 K for 1,683 W of compressor input (COP 0.067). The 0.135 flight figure assumes a redesigned recuperator that the paper has not yet shown. Planning cryocoolers on the measured number roughly doubles their power, array, and radiator size. The thermal battery has no COP to miss.

### Thermal overhead vs. launch cost and dwell (interactive chart in the source Canvas)

The source Canvas lets the reader toggle launch cost ($10/kg, $50/kg, $100/kg) and dwell (30-Day, 90-Day, 180-Day) and shows a bar chart of thermal overhead per kg, with vented tonnes and tankers lost as the bar labels. The default view is $50/kg and 90-Day Dwell:

| Option | Overhead ($50/kg, 90 d) | Vented / tankers lost |
|---|---:|---|
| Bare Depot | +$49.50/kg | 1485.0 t vented (9.90 tankers) |
| MLI Only (vent at 1 bar) | +$2.22/kg | 38.4 t vented (0.26 tankers) |
| **Subcooled Thermal Battery** | **+$1.08/kg** | 0.0 t vented (0.00 tankers) |
| Cryocooler ZBO per Depot | +$3.48/kg | 0.0 t vented (0.00 tankers) |

| Option | Vented (90 d) | Tankers Lost | Overhead ($50/kg) |
|---|---:|---:|---:|
| Bare Depot | 1485.0 t | 9.90 | +$49.50/kg |
| MLI Only (vent at 1 bar) | 38.4 t | 0.26 | +$2.22/kg |
| Subcooled Thermal Battery | 0.0 t | 0.00 | +$1.08/kg |
| Cryocooler ZBO per Depot | 0.0 t | 0.00 | +$3.48/kg |

All nine launch-cost/dwell combinations are tabulated in [Appendix A](#appendix-a-interactive-economics-model-all-launch-cost-and-dwell-combinations).

### Zero-vent hold vs subcool delivered and pressure limit

*Days, at 1.4 kW depot leak, from the moment the depot is full and cold.*

| Subcool in Depot When Full | 1 bar | 3 bar | 6 bar |
|---|---:|---:|---:|
| Full pad subcool (LOX 66 K / LCH4 96 K) | 547 d | 890 d | 1,153 d |
| Half kept (LOX ~78 K / LCH4 ~104 K) | 273 d | 617 d | 879 d |
| Quarter kept (LOX ~84 K / LCH4 ~108 K) | 136 d | 480 d | 743 d |
| Only 2 K kept | 52 d | 395 d | 658 d |

The pressure limit does most of the work. Even saturated tankers leave a closed depot ~283 days of hold at 3 bar. The 6 bar column is an upper bound, usable only if the tank's qualified maximum operating pressure allows it.

## 3. Brutal Honesty: What Can Kill This

*Tanker stress test and the four kill risks.*

| Failure Mode | Why It Can Kill It | How We Test or Bound It |
|---|---|---|
| 1. Tanker chill retention | A 20 kW tanker loses 26% of its pad subcool in 1 day and 78% in 3 days. Tankers that loiter for days deliver warm propellant. | Require launch-to-transfer under ~24 h: even a poorly insulated tanker keeps 74–98% in 1 day. Measure on the demo. |
| 2. Zero-g stratification | Heat enters at the wall. A warm boundary layer or ullage surface can saturate and raise pressure while the bulk is still cold. This is the main physics risk. | Spray-bar or jet mixing is mandatory. Compare pressure rise and wall-to-bulk spread with mixing on and off. |
| 3. Tank pressure ceiling | Hold time depends strongly on allowed pressure: ~350 d at 1 bar vs ~690 d at 3 bar for a 60-day fill with 75% subcool kept. | Plan on 3 bar. Qualify depot MEOP before claiming more. |
| 4. Density loss as liquid warms | A depot warmed to saturation delivers ~8% less LOX and ~5% less LCH4 mass per unit volume. | Fresh subcooled top-off before departure, or volume margin in receivers sized for densified propellant. |

- Pressurant is a heat source: warm autogenous gas condensing on the liquid adds heat. Keep pressurant mass small or use helium.
- LOX and LCH4 warm at different rates; the first tank to saturate sets the limit. Treat mixture-average numbers as ±20%.
- Installed MLI performance is unmeasured; seams and penetrations dominate leak, and hold time scales inversely with it.

## 4. Immediate Hardware-Rich Flight Test (Q1 2027 Ship-to-Ship Demo)

The Q1 2027 demo already flies two V3 Starships and transfers propellant. Adding this test costs sensors and a test profile, not a new vehicle. Each step is written so it can prove the concept wrong.

1. **Instrument.** Liquid temperature sensors distributed along the wall and bulk of both tanks, tank pressure transducers, and transfer-line inlet and receiver temperature and pressure sensors. Time-stamp launch, docking, and transfer start.
2. **Subcooled transfer profile.** Launch the tanker with pad-subcooled LOX and LCH4 and transfer within ~24 h. Pass: receiver bulk within ~5 K of pad temperature after transfer.
3. **Mixing check.** Hold the closed receiver for days to weeks. Compare pressure-rise rate and wall-to-bulk temperature spread with mixing on and off. Fail: pressure rises as if the surface were saturated while the bulk is cold, and mixing does not fix it.
4. **Measure installed leak and coast hold.** Derive heat leak from the bulk warming rate (3.13 GJ/K scaled to loaded mass). Extrapolate zero-vent hold at 1, 3, and 6 bar. Pass: extrapolated hold consistent with the ~350–690 day prediction.

### Pass/fail gates

| Gate | Go | No-Go |
|---|---|---|
| Delivered subcool | Receiver within ~5 K of pad temperature | Most subcool lost before or during transfer: revisit tanker insulation and cadence |
| Stratification | Mixing keeps wall-to-bulk spread small | Mixing cannot prevent early saturation: thermal battery shortened; re-evaluate coolers |
| Hold time | Matches 350–690 d prediction within tolerance | Leak far above 1.4 kW: fix MLI installation before anything else |

## 5. Scaling Beyond LEO (Optional Future Blocks Only)

Do not build either block until Stage 1 flight data demands it.

1. **Stage 2: re-chill, only beyond ~1–2 years of storage.** Fleet-shared detachable Cryo-Pack tug, corrected to ~$1.10–$2.10/kg after a duty-cycle sizing error was found (claimed $0.32–$0.55/kg). Permanent per-depot coolers are the fallback, planned on measured COP 0.067. Refreshing cold with subcooled tanker turnover is the no-new-hardware alternative.
2. **Stage 3: HEO / cislunar Starlink-derived sunshield and ~270 kW power tug.** Beyond LEO, Earth IR, albedo, and drag vanish: ~0.005%/day boil-off, ~8.2 kg/yr argon, built from Starlink solar wings and argon Hall thrusters. Gated on HEO/cislunar depot operations.

## 6. Appendix: Precedent Mapping

| SpaceX Precedent | What Won | How This Memo Mirrors It |
|---|---|---|
| Falcon 9 Full Thrust densified propellants (2015) | Used deeper subcooling of existing propellants to load more mass and raise Merlin thrust with minimal tank stretch. | Reuses pad subcooling SpaceX already pays for, now as an orbital heat sink. |
| Starship: carbon fiber to stainless steel (announced Dec 2018) | Counterintuitive material choice argued on cost ($3/kg vs ~$135/kg), cryogenic strength (+50%), heat tolerance, and schedule speed. | Leads with cost per kg, raw physics, and time to flight rather than heritage. |
| Super Heavy: landing legs deleted, tower catch | Moved the landing hardware off the vehicle ('the best part is no part'); booster catches on Flights 5, 7, 8. | Deletes the cryocooler suite and uses capability the system already has. |
| Raptor 2 to Raptor 3 simplification | Removed external plumbing, wiring, and heat shield by integrating them; higher thrust at lower mass. | Follows the 5-Step Algorithm in order: question, delete, simplify, accelerate, automate last. |

| Baseline assumption | Value |
|---|---|
| **Depot** | 1,500 t LOX/LCH4 at 3.6:1, 1,200 m² surface, MLI leak 1.4 kW |
| **Fluid properties** | cp LOX 1,700 J/kg·K, LCH4 3,480 J/kg·K |
| **Pad subcool** | LOX ~66–67 K, LCH4 ~96 K (LCH4 pad temperature is an assumption) |
| **Cost basis** | ROM: Stage 1 ~$45M NRE, ~$9M unit, 2.8 t dry; cryocooler ZBO ~$140M NRE, ~$28M unit, 5.5 t |
| **Novelty caveat** | Based on public information only; SpaceX internal depot thermal design is not public |

## Appendix A: Interactive Economics Model (All Launch-Cost and Dwell Combinations)

*Added for this repository edition. The source Canvas computes these tables live from the model below; every value here was reproduced by running that model unchanged.*

Model constants: propellant stored per fill M_PROP = 1,500,000 kg; tanker payload 150,000 kg; amortization over a 10-depot fleet.

| Option | NRE ($M) | Unit ($M) | Ops ($M/yr) | Dry mass (kg) | Boil-off (t/day) | Zero-vent days |
|---|---:|---:|---:|---:|---:|---:|
| Bare Depot | 0 | 0 | 0 | 0 | 42.31 | 0 |
| MLI Only (vent at 1 bar) | 35 | 8 | 0.5 | 2,500 | 0.4265 | 0 |
| Subcooled Thermal Battery | 45 | 9 | 0.5 | 2,800 | 0.4265 | 690 |
| Cryocooler ZBO per Depot | 140 | 28 | 2.0 | 5,500 | 0 | unlimited while powered |

Economics, per option, for launch cost \`lc\` ($/kg) and dwell \`dwell\` (days):

- ventDays = 0 if zero-vent days is unlimited, otherwise max(0, dwell − zero-vent days)
- boilKg = min(M_PROP × 0.99, boilTonPerDay × 1000 × ventDays)
- hw = ((NRE/10 + Unit + Ops × 5) × 1e6 + dryMassKg × lc) / 10
- tankersLost = boilKg / 150,000
- overhead ($/kg) = (hw + boilKg × lc) / M_PROP

| Launch cost | Dwell | Option | Vented | Tankers Lost | Overhead |
|---|---|---|---:|---:|---:|
| $10/kg | 30 d | Bare Depot | 1269.3 t | 8.46 | +$8.46/kg |
| $10/kg | 30 d | MLI Only (vent at 1 bar) | 12.8 t | 0.09 | +$1.02/kg |
| $10/kg | 30 d | Subcooled Thermal Battery | 0.0 t | 0.00 | +$1.07/kg |
| $10/kg | 30 d | Cryocooler ZBO per Depot | 0.0 t | 0.00 | +$3.47/kg |
| $10/kg | 90 d | Bare Depot | 1485.0 t | 9.90 | +$9.90/kg |
| $10/kg | 90 d | MLI Only (vent at 1 bar) | 38.4 t | 0.26 | +$1.19/kg |
| $10/kg | 90 d | Subcooled Thermal Battery | 0.0 t | 0.00 | +$1.07/kg |
| $10/kg | 90 d | Cryocooler ZBO per Depot | 0.0 t | 0.00 | +$3.47/kg |
| $10/kg | 180 d | Bare Depot | 1485.0 t | 9.90 | +$9.90/kg |
| $10/kg | 180 d | MLI Only (vent at 1 bar) | 76.8 t | 0.51 | +$1.45/kg |
| $10/kg | 180 d | Subcooled Thermal Battery | 0.0 t | 0.00 | +$1.07/kg |
| $10/kg | 180 d | Cryocooler ZBO per Depot | 0.0 t | 0.00 | +$3.47/kg |
| $50/kg | 30 d | Bare Depot | 1269.3 t | 8.46 | +$42.31/kg |
| $50/kg | 30 d | MLI Only (vent at 1 bar) | 12.8 t | 0.09 | +$1.37/kg |
| $50/kg | 30 d | Subcooled Thermal Battery | 0.0 t | 0.00 | +$1.08/kg |
| $50/kg | 30 d | Cryocooler ZBO per Depot | 0.0 t | 0.00 | +$3.48/kg |
| $50/kg | 90 d | Bare Depot | 1485.0 t | 9.90 | +$49.50/kg |
| $50/kg | 90 d | MLI Only (vent at 1 bar) | 38.4 t | 0.26 | +$2.22/kg |
| $50/kg | 90 d | Subcooled Thermal Battery | 0.0 t | 0.00 | +$1.08/kg |
| $50/kg | 90 d | Cryocooler ZBO per Depot | 0.0 t | 0.00 | +$3.48/kg |
| $50/kg | 180 d | Bare Depot | 1485.0 t | 9.90 | +$49.50/kg |
| $50/kg | 180 d | MLI Only (vent at 1 bar) | 76.8 t | 0.51 | +$3.50/kg |
| $50/kg | 180 d | Subcooled Thermal Battery | 0.0 t | 0.00 | +$1.08/kg |
| $50/kg | 180 d | Cryocooler ZBO per Depot | 0.0 t | 0.00 | +$3.48/kg |
| $100/kg | 30 d | Bare Depot | 1269.3 t | 8.46 | +$84.62/kg |
| $100/kg | 30 d | MLI Only (vent at 1 bar) | 12.8 t | 0.09 | +$1.80/kg |
| $100/kg | 30 d | Subcooled Thermal Battery | 0.0 t | 0.00 | +$1.09/kg |
| $100/kg | 30 d | Cryocooler ZBO per Depot | 0.0 t | 0.00 | +$3.50/kg |
| $100/kg | 90 d | Bare Depot | 1485.0 t | 9.90 | +$99.00/kg |
| $100/kg | 90 d | MLI Only (vent at 1 bar) | 38.4 t | 0.26 | +$3.51/kg |
| $100/kg | 90 d | Subcooled Thermal Battery | 0.0 t | 0.00 | +$1.09/kg |
| $100/kg | 90 d | Cryocooler ZBO per Depot | 0.0 t | 0.00 | +$3.50/kg |
| $100/kg | 180 d | Bare Depot | 1485.0 t | 9.90 | +$99.00/kg |
| $100/kg | 180 d | MLI Only (vent at 1 bar) | 76.8 t | 0.51 | +$6.07/kg |
| $100/kg | 180 d | Subcooled Thermal Battery | 0.0 t | 0.00 | +$1.09/kg |
| $100/kg | 180 d | Cryocooler ZBO per Depot | 0.0 t | 0.00 | +$3.50/kg |

Note: the static comparison table in Section 2 quotes the cryocooler ZBO overhead as +$3.50/kg at $50/kg, 90 d; the interactive model evaluates it as +$3.48/kg at $50/kg (and +$3.50/kg at $100/kg). Both figures are reproduced as they appear in the source.

## Sources

- Starship V3 depot baseline: 9 m dia, 36 m tank barrel, 1,200 m² surface, 1,500 t LOX/LCH4 (3.6:1)
- Creare, High-Capacity 90 K Turbo-Brayton Cryocooler (Cryocoolers 23, paper 297): engineering model measured 112 W at 90 K for 1,683 W compressor input (COP 0.067); 7.4 W/W (COP 0.135) flight figure is a prediction
- Musk interview on stainless steel vs carbon fiber, Popular Mechanics, 22 Jan 2019
- The Algorithm, five steps, as quoted from Walter Isaacson, Elon Musk (2023); Tim Berry (ex-SpaceX) on The Algorithm, Aviation Week, 23 Aug 2024 (Raptor 3 simplification)
- Falcon 9 Full Thrust densified propellants, first flown Dec 2015 (SpaceX statements; Space Exploration Stack Exchange discussion)
- Super Heavy tower catch: three booster catches on Flights 5, 7, 8; first ship catch on Flight 15, 14 Nov 2026 (The Space Road)
- Ship-to-ship propellant transfer demo planned for Q1 2027 (Ars Technica, 20 Nov 2026, via Starship Desk)
- Independent proposal based on public information only; SpaceX internal depot thermal design is not public
