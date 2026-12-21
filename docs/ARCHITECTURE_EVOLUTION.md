# Architecture Evolution: How the Depot Study Reached the Subcooled Thermal-Battery Depot

> **Independent engineering feasibility analysis, modeled on SpaceX first-principles methodology. This is not an official SpaceX document.**

This note traces the study across its iterations. Each step kept what survived analysis and dropped what did not.

## 1. Starting point: MLI vs. sunward solar shield

The study began with a simple question: for a 1,500 t Starship V3 depot (9 m diameter, 36 m tank barrel, 1,200 m² surface) in 350 km LEO, is it better to insulate the tank internally with MLI or to shade it externally with a sunward solar-array shield? The bare broadside hull leaks 138.9 kW (2.821%/day, 42.31 t/day). Pointing the nose at the Sun is free insulation: it cuts the bare heat load to 52.8 kW.

## 2. External shields in LEO: the nadir hangar

A sunward shield blocks the Sun but not the Earth. In LEO the flat free-flying sunward shield still takes 31.9 kW of Earth IR and albedo from the nadir side (0.65%/day, +$9–$27/kg). Enclosing the depot in an open-ended rectangular hangar to block the nadir side as well needed a 15.5 t custom 60 m truss, cost ~10x the Stage 1 $/kg, took 42–60 months, and added tanker docking proximity-ops risk. Both were cut, as was the hybrid of MLI plus a small nose shield (1,400 W to 1,100 W for a second free-flying vehicle and +$4–$8/kg). The vacuum-jacketed hull was cut for its 158 t pad buckling penalty.

## 3. Starfactory / Starlink production-line pivot

The surviving path used only hardware SpaceX already produces:

- **Block 1:** stripped Starfactory depot hull (no flaps, tiles, or legs), COTS 50-layer MLI, Z-93 white coating, nose-to-Sun. Heat leak falls 99.0% to 1.40 kW (0.028%/day) for 2.5 t.
- **Block 2:** 90 K turbo-Brayton cryocoolers powered by Starlink V2 Mini solar arrays for 0.00%/day, 5.5 t, +$3.47–$3.50/kg.
- **Block 3:** HEO / cislunar sunshield and power tug from Starlink solar wings and argon Hall thrusters, 0.005%/day, ~8.2 kg/yr argon, ~270 kW surplus.

This became the *"Starship Propellant Depot: 3-Stage Boil-Off Minimization Proposal"*.

## 4. Dead-end pruning

The killed-concept list recorded the vacuum jacket, the LEO flat shield, the LEO hangar, and the MLI + nose-shield hybrid (see [EVALUATION_SCORECARD.md](EVALUATION_SCORECARD.md#5-killed-concept-post-mortems)).

## 5. Parallel novel-concept scouting

Three scouting rounds looked for something better than MLI plus cryocoolers. Their scripts are preserved in [\`models/\`](../models/README.md):

- **Round 1** (\`models/thermodynamics/\`): vapor-cooled shields, subcooling and slush methalox, boil-off for station keeping, closed-tank sensible hold with pressure rise, TPS-pin MLI tiles, density gains from subcooling, and tanker subcool survival.
- **Round 2** (\`models/orbital_and_thermal/\`): dawn-dusk SSO and elliptical orbits and their delta-v and payload penalties, low-absorptivity and photonic coatings, foam and aerogel, tanker-raft shading, selective IR reflectors, and attached nose shades.
- **Round 3** (\`models/cryo_pack_and_concepts/\`): the fleet-shared Cryo-Pack tug, methalox APU-powered cryocoolers, laser power beaming, and Super Heavy / 18 m super-depots.

None of the orbital, coating, insulation, or external-power alternatives beat MLI in LEO on cost, mass, or tanker payload. The Cryo-Pack tug's claimed $0.32–$0.55/kg was later corrected to ~$1.10–$2.10/kg after a duty-cycle sizing error was found. The cryocooler case itself weakened when the Creare 90 K engineering model's measured COP of 0.067 (112 W at 1,683 W input) was set against the predicted flight COP of 0.135.

## 6. Breakthrough: the Subcooled Thermal-Battery Depot

Round 1 showed that pad-subcooled propellant in a closed tank can absorb heat as sensible warming instead of boiling, and Round 3 noted the synergy between subcooling and a rotating Cryo-Pack. Taken to its conclusion, this removes the cooler entirely. 1,500 t of pad-subcooled methalox holds 3.13 GJ per kelvin, so the 1.4 kW MLI leak warms it only 0.039 K/day. Letting tank pressure rise to the limit gives ~350–690 days of zero-vent hold (1–3 bar) for a 60-day fill with 75% subcool kept.

The final proposal, [*Engineering Proposal: Subcooled Thermal-Battery Depot (Delete the Cryocoolers)*](PROPOSAL.md), frames this with the 5-Step Algorithm: question the 1 bar venting requirement, delete the cryocooler suite, keep MLI with a low-absorptivity coating and one mixing jet, and test on the Q1 2027 ship-to-ship transfer demo. Result: 2.8 t dry mass (vs 5.5 t for cryocooler ZBO) and ~+$1.08/kg (vs +$3.50/kg). The Cryo-Pack tug becomes an optional Stage 2 reserve for storage beyond ~1–2 years, and the Starlink sunshield remains the Stage 3 option beyond LEO.
