# CITATIONS.md: the works the worksheet cites

This file lists each published work once, in full. `verification_sheet.py`
reads it: a page names a work by its authors and year, and prints the entry
below in its references part. The two headings are the ones it looks for, and
the list ends at the rule under it.

The sources of the model's own inputs (the catalog, prices, vehicles and
taxonomy) are in
[economicspace's `CITATIONS.md`](https://github.com/loggger101/economicspace/blob/main/CITATIONS.md),
which also says what each one obliges. The works behind the constants in the
model itself are in
[spacemission's](https://github.com/loggger101/spacemission/blob/main/CITATIONS.md).

### Textbook relations the verification worksheet cites

`verification_sheet.py` prints the source of a step whose relation
is a published one beside the equation, in its backing part and in full in
its references part, which it reads from this list (its `RELATIONS` register
names each work by surnames and year, derived from the entry here; a name
this list does not give is refused). Where a relation has an originating
paper it is listed with the textbook a reader would check the form against.
Every other step is the model's own arithmetic on cited inputs, and nothing
here covers it.

> Tsiolkovsky, K. E. (1903). Issledovanie mirovykh prostranstv reaktivnymi
> priborami [The exploration of cosmic space by means of reaction devices].
> *Nauchnoe Obozrenie* (Scientific Review), no. 5. The rocket equation,
> first published.

> Hohmann, W. (1925). *Die Erreichbarkeit der Himmelskörper*. Munich: R.
> Oldenbourg. English translation, *The Attainability of Heavenly Bodies*,
> NASA TT F-44 (1960). The transfer ellipse tangent to both orbits.

> Kepler, J. (1619). *Harmonices Mundi*, book V, chapter 3. Linz: Johann
> Planck. The third law: the square of a period is as the cube of the mean
> distance.

> Goebel, D. M. and Katz, I. (2008). *Fundamentals of Electric Propulsion:
> Ion and Hall Thrusters*. JPL Space Science and Technology Series. Wiley.
> The jet power of an electric thruster, the mass flow times the square of
> the exhaust velocity over twice the efficiency.

> Wertz, J. R., Everett, D. F. and Puschell, J. J. (eds.) (2011). *Space
> Mission Engineering: The New SMAD*. Space Technology Library 28. Hawthorne,
> CA: Microcosm Press. A solar array's output falling as the inverse square
> of its distance from the Sun.

> Sutton, G. P. and Biblarz, O. (2017). *Rocket Propulsion Elements*, 9th
> ed. Wiley. The rocket equation, exhaust velocity, thrust and jet power.

> Vallado, D. A. (2013). *Fundamentals of Astrodynamics and Applications*,
> 4th ed. Microcosm Press. Vis-viva, the apsides of an ellipse, circular and
> escape speed, the combined plane change, Kepler's third law and the
> synodic period.

> Fowler, J. W. and Chillemi, J. R. (1992). IRAS asteroid data processing.
> In Tedesco, E. F. et al., *The IRAS Minor Planet Survey*, Phillips
> Laboratory technical report PL-TR-92-2049. Diameter from absolute
> magnitude and albedo.

> Wright, T. P. (1936). Factors affecting the cost of airplanes. *Journal of
> the Aeronautical Sciences* 3(4), 122-128. The learning curve: each doubling
> of units built costs a fixed fraction of the last.

> Delionback 1975, *Guidelines for Application of Learning/Cost Improvement
> Curves*, NASA TM X-64968, NTRS 19760006882, pp. 6-7. The unit-cost
> (Crawford) and cumulative-average (Wright) forms of the learning curve,
> told apart.

Three of the derivation's own constants (`worked_calculation.py`)
are cited on the worksheet to the documents below; each agrees with the
constant to the figures it publishes.

> Petit, G. and Luzum, B. (eds.) (2010). *IERS Conventions (2010)*, IERS
> Technical Note 36, Table 1.1. Earth's gravitational parameter, `MU_EARTH`.

> NASA NSSDCA, *Earth Fact Sheet* and *Moon Fact Sheet*,
> <https://nssdc.gsfc.nasa.gov/planetary/factsheet/>. Earth's mean orbital
> velocity, `V_EARTH`; Earth's semi-major axis, the 1 au every Earth-system
> destination's launch windows are phased against (`window_phasing_au` in
> calc's `DELIVERY_ARCHITECTURES`); and the Moon's semi-major axis, `R_MOON`.

`DV_NRHO` is not cited here: it restates spacecost's delta-v row
`TLI → NRHO insertion`, whose notes carry its source, and the worksheet quotes
that row.

### Published figures the worksheet sets beside a value

`published.csv` holds, for each input no citation backs, the nearest
published figure: the work below, the page or table, the figure, its unit and
what it measured. The worksheet prints it on the input's own row and works
out how far apart the two are. A line marked `states` measures the same
quantity; one marked `near` measures another product or boundary, and the
value stays a judgement. Each work is named by the text before its first
comma.

On 2026-12-21 these works were opened and each cited figure found on the page
named: every NASA, NTRS and Inspector General report below except Parcero et
al. 2022, Shaw et al. 1969, Antreasian et al. 2021, Bollman et al. 1966, the
SLS Reference Guide, Drake 2009, the NASA History Office tables,
NASA-STD-8719.14C, the Discovery Program answers, the small-spacecraft
survey, Surampudi et al. 2002 and the two press kits (of Cross and Vesely
2018, the 0.134 and not the 0.0898, which is in a figure); Carry 2012, Popescu
et al. 2018, Mainzer et al. 2011, Siltala and Granvik 2021, Rubin et al. 2019,
Calla et al. 2019, McDowell 2026, Terzi and Nicoli 2026, Bryan et al. 2023,
the U.S. Department of Energy study, the USGS summaries, Kulkarni et al.
2024, Kabemba et al. 2025, the IEA, SETS, NIST ammonia and carbon dioxide,
JPL, NSSDCA, WaterSense and EIA pages, GAO-12-899, Valentian 2014, Olovsson
and Templeton 1959 and China Daily 2025. The rest carry the page and figure
recorded when each was read earlier, and were not reopened: most are behind a
publisher's page this project cannot fetch. Two web pages have since gone
(SatBase 2026, Krejci et al. 2018).

> Vogl et al. 2018, *Assessment of hydrogen direct reduction for fossil-free
> steelmaking*, Journal of Cleaner Production 203, 736-745,
> <https://doi.org/10.1016/j.jclepro.2018.08.279>. Electricity per tonne of
> steel.

> Liu et al. 2025, *Sintering of lunar regolith simulants using a domestic
> microwave*, Journal of the European Ceramic Society 45(3), 117047,
> <https://doi.org/10.1016/j.jeurceramsoc.2024.117047>. Energy to sinter
> regolith.

> Matos et al. 2021, *Material System Analysis of Nine Raw Materials*,
> European Commission Joint Research Centre EUR 30704 EN,
> <https://doi.org/10.2760/677981>. Energy to make elemental phosphorus.

> McMillan et al. 2016, *Generation and Use of Thermal Energy in the U.S.
> Industrial Sector*, NREL/TP-6A50-66763,
> <https://www.nrel.gov/docs/fy17osti/66763.pdf>. The least energy that
> calcines limestone.

> Li et al. 2014, *Recovery of elemental sulfur from zinc concentrate direct
> leaching residue using atmospheric distillation*, Journal of the Air &
> Waste Management Association 64(1), 95-103,
> <https://doi.org/10.1080/10962247.2013.827605>. Energy to distil sulfur.

> Bleiwas 2011, *Estimates of Electricity Requirements for the Recovery of
> Mineral Commodities*, USGS Open-File Report 2011-1253,
> <https://pubs.usgs.gov/of/2011/1253/>. Electricity to win chromium metal.

> NIST Chemistry WebBook, *NIST Standard Reference Database 69*,
> <https://webbook.nist.gov/chemistry/>. Sublimation and formation
> enthalpies.

> Paz 2023, *Technology Assessment for Producing Propellant From Lunar
> Water*, NASA Exploration Science Forum abstract, NTRS 20230005189. The
> steps that purify mined water.

> Gull et al. 2022, *Results of an Eight-Year Extraction of Phosphorus
> Minerals within the Seymchan Meteorite*, Life 12(10), 1591,
> <https://doi.org/10.3390/life12101591>. Phosphorus leached from
> schreibersite.

> Handbook of Mineralogy, edited by J. W. Anthony, R. A. Bideaux, K. W.
> Bladh and M. C. Nichols, *Handbook of Mineralogy*, Mineral Data
> Publishing, one page per mineral, <https://www.handbookofmineralogy.org>.
> Measured and calculated mineral densities.

> Lee 2003, *Compositional variation of density and seismic velocities in
> natural peridotites at STP conditions*, Journal of Geophysical Research
> 108(B9), 2441, <https://doi.org/10.1029/2003JB002413>. The densities of
> forsterite and fayalite.

> de Groot et al. 1997, *Electrolysis Propulsion for Spacecraft
> Applications*, NASA TM-113157, AIAA 97-2948, NTRS 19970041522. Water
> stored and split for propulsion.

> U.S. Geological Survey, *Mineral Commodity Summaries 2026*,
> <https://doi.org/10.3133/mcs2026>. Average unit values of rock and mineral
> products.

> Shaw et al. 1969, *Ammonia Resistojet Station Keeping Subsystem Aboard
> Applications Technology Satellite (ATS) IV*, AIAA 69-296, NTRS
> 19690043223. Ammonia used as propellant in orbit.

> Lewis 2016, *In-Space Production of Storable Propellants*, NASA NIAC Phase
> I final report, NTRS 20190001542. Propellant from asteroid carbon dioxide
> and water.

> Moses and Bushnell 2016, *Frontier In-Situ Resource Utilization for
> Enabling Sustained Human Presence on Mars*, NASA/TM-2016-219182, NTRS
> 20160005963. Plastics from carbon and hydrogen off Earth.

> Townsend et al. 1990, *Estimates of galactic cosmic ray shielding
> requirements during solar minimum*, NASA TM-4167, NTRS 19900008219. Shield
> mass by material.

> Lewis 1992, *Asteroid resources*, in Space Resources vol. 3, Materials,
> NASA SP-509, 59-78, NTRS 19930007691. Uses of asteroid metal in orbit.

> Carry 2012, *Density of asteroids*, Planetary and Space Science 73,
> 98-118, <https://doi.org/10.1016/j.pss.2012.03.009>. Measured densities by
> spectral class.

> Siltala and Granvik 2021, *Mass and Density of Asteroid (16) Psyche*,
> Astrophysical Journal Letters 913, L7,
> <https://doi.org/10.3847/2041-8213/abe948>. The density of the
> best-measured M-type.

> Mueller et al. 2010, *Eclipsing Binary Trojan Asteroid Patroclus: Thermal
> Inertia from Spitzer Observations*, Icarus 205, 505-515,
> <https://doi.org/10.1016/j.icarus.2009.07.043>. The density of a dark
> primitive Trojan.

> Popescu et al. 2018, *Taxonomic classification of asteroids based on MOVIS
> near-infrared colors*, Astronomy & Astrophysics 617, A12,
> <https://doi.org/10.1051/0004-6361/201833023>. Albedo by class.

> Mainzer et al. 2011, *NEOWISE Studies of Spectrophotometrically Classified
> Asteroids: Preliminary Results*, The Astrophysical Journal 741(2), 90,
> <https://doi.org/10.1088/0004-637X/741/2/90>. Albedo of Tholen M-types.

> Mainzer et al. 2019, *NEOWISE Diameters and Albedos V2.0*, NASA Planetary
> Data System, <https://doi.org/10.26033/18S3-2Z54>. The measured albedos
> behind the class medians.

> Borowski et al. 2019, *Commercialization and Human Settlement of the Moon
> and Cislunar Space*, NTRS 20200002036. The RL10B-2's specific impulse.

> NASA Marshall Space Flight Center, *Space Launch System Reference Guide*,
> 2022,
> <https://www.nasa.gov/wp-content/uploads/2022/03/sls-reference-guide-2022-v2-508-0.pdf>.
> Empty and fuelled mass of the ICPS upper stage.

> NASA Manned Spacecraft Center, *Apollo 10 Press Kit*, 6 May 1969,
> <https://www.nasa.gov/wp-content/uploads/static/apollo50th/pdf/A10_PressKit.pdf>.
> Mass breakdown of the lunar module descent stage.

> Parcero et al. 2022, *Planetary Mission Entry Vehicles Quick Reference
> Guide Version 4.0*, NTRS 20220010761. Entry capsule and heat-shield
> masses.

> Dec and Braun 2006, *An Approximate Ablative Thermal Protection System
> Sizing Tool for Entry System Design*, AIAA 2006-780, NTRS 20080013535,
> <https://doi.org/10.2514/6.2006-780>. Heat-shield thickness against entry
> speed.

> Kornuta et al. 2019, *Commercial Lunar Propellant Architecture: A
> Collaborative Study of Lunar Propellant Production*, REACH Reviews in
> Human Space Exploration 13, 100026,
> <https://doi.org/10.1016/j.reach.2019.100026>. Forecast demand for
> propellant in space.

> NASA Office of Inspector General, *NASA's Management of Space Launch
> System Program Costs and Contracts*, IG-20-012, 2020,
> <https://oig.nasa.gov/wp-content/uploads/2024/02/IG-20-012.pdf>. The price
> of a second ICPS upper stage.

> Stubbs and Wang 2012, *Illumination conditions at the Asteroid 4 Vesta:
> Implications for the presence of water ice*, Icarus 217, 272-276,
> <https://doi.org/10.1016/j.icarus.2011.11.007>. How much of the time a
> real asteroid's surface is lit.

> Kascak et al. 2001, *International Space Station Bus Regulation with NASA
> Glenn Flywheel Energy Storage System Development Unit*,
> NASA/TM-2001-211138, NTRS 20020018026. The length of the space station's
> eclipse.

> Warner et al. 2009, *The asteroid lightcurve database*, Icarus 202,
> 134-146, <https://doi.org/10.1016/j.icarus.2009.02.003>. Measured rotation
> periods.

> JPL NHATS, *Near-Earth Object Human Space Flight Accessible Targets
> Study*, NASA/JPL Solar System Dynamics,
> <https://ssd-api.jpl.nasa.gov/doc/nhats.html>. Optimised round trips to
> near-Earth asteroids.

> Olovsson and Templeton 1959, *The Crystal Structure of Ammonia
> Monohydrate*, University of California Radiation Laboratory report
> UCRL-8699, <https://escholarship.org/uc/item/4zm9q57c>. The density of
> solid ammonia.

> Drake 2009, *Human Exploration of Mars Design Reference Architecture 5.0*,
> NASA/SP-2009-566,
> <https://www.nasa.gov/pdf/373665main_NASA-SP-2009-566.pdf>. Burns to, at
> and from Mars.

> International Academy of Astronautics, *Position Paper on Space Debris
> Mitigation: Implementing Zero Debris Creation Zones*, ESA SP-1301, 2006,
> <https://www.esa.int/esapub/sp/sp1301/sp1301.pdf>. The burn that brings an
> orbiting object down.

> Benson et al. 2025, *Enhancing Fast Transfer Launch Availability to the
> NRHO Using a Phasing Loop Approach*, NTRS 20250000718. The burn into the
> Gateway's orbit.

> NASA History Office, *Apollo by the Numbers: A Statistical Reference*,
> NASA SP-4029. Descents and ascents as flown.

> Lewis et al. 2020, *A Parametric Assessment of Lunar and Mars Ascent
> Vehicle Synergy*, ASCEND 2020, NTRS 20205007701. The climb from the
> surface of Mars.

> Leucht et al. 2024, *Overview and Results from NASA's Break The Ice Lunar
> Challenge*, NTRS 20240015957. The life asked of lunar digging systems.

> NASA OIG IG-18-016, *Audit of Commercial Resupply Services to the
> International Space Station*, NASA Office of Inspector General, 2018,
> <https://oig.nasa.gov/docs/IG-18-016.pdf>. The cargo a Dragon capsule
> brings home.

> Chen and Ewert 2023, *Benefits of Trash-to-Gas versus Jettison of Waste
> via Trash-Lock*, ICES-2023-047, NTRS 20230000658. Power of reactors that
> turn organic waste into gas.

> International Energy Agency, *Putting CO2 to Use: Creating Value from
> Emissions*, 2019, <https://www.iea.org/reports/putting-co2-to-use>. What
> buyers pay for carbon dioxide.

> U.S. Energy Information Administration, *Cushing, OK WTI Spot Price FOB*,
> annual series,
> <https://www.eia.gov/dnav/pet/hist/LeafHandler.ashx?n=pet&s=rwtc&f=a>. The
> price of crude oil.

> Defense Logistics Agency Energy, *Aerospace Energy Standard Prices for DoD
> Customers, FY2025*, effective 1 October 2024,
> <https://www.dla.mil/energy/business/standard-prices/>. Government prices
> of liquid hydrogen and oxygen.

> Krejci et al. 2018, *Demonstration of the IFM Nano FEEP Thruster in Low
> Earth Orbit*, 4S Symposium,
> <https://www.enpulsion.com/wp-content/uploads/4-4S_2018.pdf>. Paired
> thrust, exhaust speed and power of an indium thruster.

> Bryan et al. 2023, *Cost-Benefit Assessment of Krypton and Xenon Recovery
> from Aqueous Reprocessing*, INL/RPT-23-75203,
> <https://www.osti.gov/biblio/2377416>. The bulk price of krypton.

> Valentian 2014, *Cryogenic Liquid Storage System for a Spacecraft*, U.S.
> Patent 8,893,514 B2, <https://patents.google.com/patent/US8893514B2/en>.
> Xenon tank masses as flown.

> Bogmans et al. 2024, *The Power of Prices: How Fast Do Commodity Markets
> Adjust to Shocks?*, IMF Working Paper 2024/077,
> <https://doi.org/10.5089/9798400271953.001>. How little metal and fuel
> demand responds to price.

> Johnson et al. 2026, *The value of lunar-derived oxygen and water for an
> early habitation customer*, Space and Planetary Resources 2, 12,
> <https://doi.org/10.1007/s44461-026-00017-8>. Development and production
> cost per kilogram of a lunar plant.

> U.S. Environmental Protection Agency, *Data and Information Used by
> WaterSense*,
> <https://www.epa.gov/watersense/data-and-information-used-watersense>. The
> average price of tap water.

> Hopkins et al. 2009, *Xenia Mission: Spacecraft Design Concept*,
> NASA/TM-2009-216270, NTRS 20100019148. The altitude at which an entry is
> counted as begun.

> Tiesinga et al. 2021, *CODATA recommended values of the fundamental
> physical constants: 2018*, Reviews of Modern Physics 93, 025010,
> <https://doi.org/10.1103/RevModPhys.93.025010>. Standard gravity and the
> constant of gravitation.

> NASA-STD-8719.14C, *Process for Limiting Orbital Debris*, 2021,
> <https://www.nasa.gov/wp-content/uploads/2023/02/nasa-std-871914c.pdf>.
> The altitude of a geostationary orbit.

> JPL Solar System Dynamics, *Planetary Satellite Physical Parameters*,
> <https://ssd.jpl.nasa.gov/sats/phys_par/>. The gravitational constant of
> Mars.

> Bollman et al. 1966, *Design Parameters for Ballistic Interplanetary
> Trajectories, Part II*, JPL Technical Report 32-77, NTRS 19660007302. The
> mean distance of Mars from the Sun.

> Edquist et al. 2022, *Mars 2020 Reconstructed Aerothermal Environments and
> Design Margins*, AIAA SciTech, NTRS 20210024709. Entry masses of the two
> largest rovers landed on Mars.

> Dwyer Cianciolo et al. 2020, *Human Mars Entry, Descent, and Landing
> Architecture Study: Phase 3 Summary*, AIAA SciTech, NTRS 20200002905. What
> an entry system is made of.

> McDowell 2026, *Space Activities in 2025*, Rev. 1.3,
> <https://planet4589.com/space/papers/space25.pdf>. Satellites in, and
> launches to, geostationary orbit. With it: Toson et al. 2016,
> IAC-16-C4.6.9, for the mass of such a satellite, and Byers 1989, NASA
> TM-103174, for its propellant.

> Sanders and Kleinhenz 2024, *In Situ Resource Utilization (ISRU)/Space
> Mining: From Concept to Reality - Taking the First Steps*, NTRS
> 20240002713. The scale of commodities a Mars presence and a first lunar
> mine would use.

> Kabemba et al. 2025, *A Predictive Geometallurgical Framework for
> Flotation Kinetics in Complex Platinum Group Metal Orebodies*, Minerals
> 15(7), 701, <https://doi.org/10.3390/min15070701>. Recovery of
> platinum-group metals by flotation.

> National Research Council 2010, *Controlling Cost Growth of NASA Earth and
> Space Science Missions*, National Academies Press,
> <https://doi.org/10.17226/12946>. How far missions overrun.

> Sjauw et al. 2016, *Mission Design Considerations for Mars Cargo of the
> Human Spaceflight Architecture Team's Evolvable Mars Campaign*, AIAA Space
> Flight Mechanics Meeting, NTRS 20160010261. Trip times of a solar-electric
> cargo stage.

> Terzi and Nicoli 2026, *From Sputnik to Starship: Estimating the
> experience curve of space launch technology*, PNAS Nexus 5(7), pgag217,
> <https://doi.org/10.1093/pnasnexus/pgag217>. How launch prices fall with
> experience.

> Sibanye-Stillwater 2026, *Technical Report Summary on the Rustenburg
> Operation*, Form 20-F, Exhibit 96.3,
> <https://www.sec.gov/Archives/edgar/data/1786909/000162828026026991/ssw_rustenburgxoperation.htm>.
> Feed-to-concentrate ratios.

> Fincannon 2007, *Lunar South Pole Illumination: Review, Reassessment, and
> Power System Implications*, NASA/TM-2007-215025, NTRS 20070034951. Energy
> storage sized for a long night.

> Cohen et al. 2013, *Robotic Asteroid Prospector (RAP) Phase I Final
> Report*, NASA Innovative Advanced Concepts, NTRS 20190001162. How long an
> asteroid mission may last.

> Keszthelyi et al. 2017, *Feasibility study for the quantitative assessment
> of mineral resources in asteroids*, USGS Open-File Report 2017-1041,
> <https://doi.org/10.3133/ofr20171041>. What a mineral resource means on an
> asteroid.

> Mueller et al. 2016, *Design of an Excavation Robot: Regolith Advanced
> Surface Systems Operations Robot (RASSOR) 2.0*, ASCE Earth and Space
> Conference, NTRS 20210011366. The mass of a lunar excavator.

> Sowers 2020, *Thermal Mining of Ices on Cold Solar System Bodies: NIAC
> Phase I Final Report*, Colorado School of Mines,
> <https://space.mines.edu/wp-content/uploads/sites/134/2020/03/Thermal-Mining-NIAC-Phase-I-final-report.pdf>.
> Output per kilogram of lunar plant.

> Culbertson 2014, *Commercial Cargo Operations for the ISS*, Orbital
> Sciences Corporation,
> <https://www.astronautical.org/sites/default/files/attachment/Panel%20Presentation%20for%20ISS%20Conference%20-%20Rev%202.pdf>.
> Mass of the Cygnus cargo module and of its cargo.

> Bierhaus et al. 2018, *The OSIRIS-REx Spacecraft and the Touch-and-Go
> Sample Acquisition Mechanism (TAGSAM)*, Space Science Reviews 214, 107,
> <https://doi.org/10.1007/s11214-018-0521-6>. The dry mass of a
> sample-return spacecraft.

> Antreasian et al. 2021, *OSIRIS-REx Proximity Operations and Navigation
> Performance at (101955) Bennu*, NTRS 20210025471. How long a spacecraft
> worked beside its asteroid.

> The Planetary Society, *Planetary Exploration Budget Dataset*, compiled by
> Casey Dreier,
> <https://www.planetary.org/space-policy/planetary-exploration-budget-dataset>.
> What NASA's planetary missions cost, by phase and year.

> Kulkarni et al. 2024, *Optimizing lunar regolith beneficiation for
> ilmenite enrichment*, Frontiers in Space Technologies 4, 1328341,
> <https://doi.org/10.3389/frspt.2023.1328341>. Energy to concentrate a
> mineral from simulated lunar soil.

> NASA OIG IG-16-025, *NASA's Response to SpaceX's June 2015 Launch
> Failure*, NASA Office of Inspector General, 2016,
> <https://oig.nasa.gov/docs/IG-16-025.pdf>. The cost of the space station's
> docking adapters.

> McKeown et al. 2024, *What is an appropriate investment hurdle rate for
> commercial space resource development projects?*, Space Policy 70, 101630,
> <https://doi.org/10.1016/j.spacepol.2024.101630>. The cost of capital for
> space mining.

> U.S. Department of Energy 2007, *Mining Industry Energy Bandwidth Study*,
> prepared by BCS, Incorporated,
> <https://www.energy.gov/sites/prod/files/2013/11/f4/mining_bandwidth.pdf>.
> Energy to dig and to haul ore.

> NASA OIG IG-24-003, *NASA's Management of the Artemis Supply Chain*, NASA
> Office of Inspector General, 2023,
> <https://oig.nasa.gov/wp-content/uploads/2023/10/ig-24-003.pdf>. The price
> of a 60 kW solar-electric spacecraft.

> Schmitz et al. 2023, *A Comparison of Radioisotope and Solar Array/Battery
> Power Systems in the Solar System*, IEEE Aerospace Conference, NTRS
> 20230001487. Spacecraft batteries and solar arrays.

> Federal Aviation Administration 2019, *Streamlined Launch and Reentry
> Licensing Requirements*, Paperwork Reduction Act notice 2019-09588,
> Federal Register. Hours of paperwork behind a launch licence.

> NASA Discovery Program Office 2015, *Discovery 2014 Announcement of
> Opportunity Q&A*, <https://discovery.larc.nasa.gov/pdf_files/QA-v09.pdf>.
> The cost of a heat shield by its size.

> Kleinhenz and Paz 2021, *A Lunar Water ISRU System Study for Human-Scale
> Propellant Production*, NTRS 20210016820. Output of a propellant plant per
> kilogram of plant. With it: the same authors' *An ISRU Propellant
> Production System to Fully Fuel a Mars Ascent Vehicle*, AIAA 2017-0423.

> Whitley and Martinez 2016, *Options for Staging Orbits in Cis-Lunar
> Space*, IEEE Aerospace Conference, NTRS 20150019648. The burn from the
> Gateway's orbit to low lunar orbit.

> Cerimele et al. 2017, *A Rigid Mid-Lift-to-Drag Ratio Approach to Human
> Mars Entry, Descent, and Landing*, AIAA SciTech, NTRS 20160014035. What a
> spacecraft burns to tidy its orbit after aerocapture.

> Gallagher 2024, *Plane Talking: Space Market Update, Q1 2024*,
> <https://specialty.ajg.com/plane-talking/space-market-update-q1-2024>. The
> state of the launch insurance market.

> Cross and Vesely 2018, *Synthesizing a New Launch Vehicle Failure
> Probability Based on Historical Flight Data*, NTRS 20180006947. How often
> a new rocket fails.

> MIL-HDBK-189C, *Reliability Growth Management*, U.S. Department of
> Defense, 2011. How fast reliability has grown in past programmes.

> Sandvik 2019, *Return to Peak Performance: Rebuild Your Machine*, brochure
> B15-1183ENG,
> <https://www.mining.sandvik/globalassets/parts-services/rebuild-solutions/pdf/rebuild-solutions-umbrella-brochure-eng.pdf>.
> Hours between rebuilds of mining machines.

> Evans et al. 2012, *A Bayesian Framework for Reliability Analysis of
> Spacecraft Deployments*, NTRS 20120013705. How often a deployed mechanism
> has failed.

> Shapiro et al. 1995, *Space Mechanisms Lessons Learned Study, Volume I*,
> NASA TM-107046, NTRS 19960000954. The record of mechanisms on almost 400
> satellites.

> Bontempo et al. 2020, *The NEXT-C Power Processing Unit: Lessons Learned
> from the Design, Build, and Test of the NEXT-C PPU for APL's DART
> Mission*, NTRS 20205004248. Mass and power of an ion thruster's
> electronics.

> Surampudi et al. 2002, *Solar Cell and Array Technology for Future Space
> Science Missions*, JPL D-24454. What solar arrays for space have cost.

> JPL Stardust Press Kit, *Stardust Sample Return*, January 2006,
> <https://www.jpl.nasa.gov/news/press_kits/stardust-return.pdf>. The mass
> of a capsule that came home.

> NASA CR-3349, *Satellite Power System Salvage and Disposal Alternatives*,
> 1980,
> <https://nss.org/wp-content/uploads/NASA-CR3349-Salvage-And-Disposal.pdf>.
> What a used space asset may be worth.

> Grile and Bettinger 2024, *Reliability analysis of deep space satellites
> launched 1991-2020: Bulk population and deployable satellite performance
> analysis*, Quality and Reliability Engineering International 40(7),
> 3809-3830, <https://doi.org/10.1002/qre.3600>. How long deep-space craft
> last.

> NASA OIG IG-24-013, *NASA's Commercial Lunar Payload Services Initiative*,
> NASA Office of Inspector General, 2024,
> <https://oig.nasa.gov/wp-content/uploads/2024/06/final-report-ig-24-013-nasas-commercial-lunar-payload-services-initiative.pdf>.
> The price of a lunar delivery.

> U.S. Government Accountability Office, *Commercial Space Launches: FAA
> Should Update How It Assesses Federal Liability Risk*, GAO-12-899, 2012,
> and *Commercial Space Launch Insurance*, GAO-17-366, 2017,
> <https://www.gao.gov/products/gao-12-899>. Liability cover a launch must
> carry and what it costs.

> Jones 2017, *Much Lower Launch Costs Make Resupply Cheaper than Recycling
> for Space Life Support*, ICES-2017-87, NTRS 20170010337. The mass of a
> water tank in space.

> Calla et al. 2019, *Asteroid mining with small spacecraft and its economic
> feasibility*, <https://arxiv.org/abs/1808.05099>. Energy to drive water
> out of rock.

> Zapata 2017, *The State of Play US Space Systems Competitiveness*, NASA
> Kennedy Space Center, NTRS 20170009967. What Falcon Heavy lifts.

> NASA OIG IG-22-003, *NASA's Management of the Artemis Missions*, NASA
> Office of Inspector General, 2021,
> <https://oig.nasa.gov/docs/IG-22-003.pdf>. What New Glenn is to lift.

> NASA OIG IG-24-001, *NASA's Transition of the Space Launch System to a
> Commercial Services Contract*, NASA Office of Inspector General, 2023,
> <https://oig.nasa.gov/wp-content/uploads/2023/10/ig-24-001.pdf>. What NASA
> paid for a Falcon Heavy.

> State Council Information Office 2018, article on Long March-5,
> <http://english.scio.gov.cn/chinaprojects/2018-03/05/content_50659980.htm>.
> What Long March 5 lifts.

> China Daily 2025, report on the Tianzhou 9 launch, 12 July 2025,
> <https://global.chinadaily.com.cn/a/202507/12/WS6871d11aa31000e9a573ba70.html>.
> What Long March 7 lifts, from its maker.

> Wikipedia H3 article, *H3 (rocket)*,
> <https://en.wikipedia.org/wiki/H3_(rocket)>, read December 2026. What H3
> lifts to the space station.

> Wikipedia New Glenn article, *New Glenn*,
> <https://en.wikipedia.org/wiki/New_Glenn>, read December 2026. The
> reported price of a New Glenn launch.

> SatBase 2026, *SpaceX raises Falcon 9 launch price to $74M*,
> <https://satbase.com/articles/spacex-falcon-9-price-increase-2026>. The
> list price of a Falcon 9.

> JAXA 2026, *President's press briefing*, June 2026,
> <https://global.jaxa.jp/about/president/presslec/202606.html>. How the
> versions of H3 compare in cost.

> FAA AST 2018, *The Annual Compendium of Commercial Space Transportation:
> 2018*,
> <https://www.faa.gov/sites/faa.gov/files/space/additional_information/2018_AST_Compendium.pdf>.
> What is known of a Chinese rocket's price.

> University of Maryland X-Hab 2025, *Rack to the Future: Design of Payload
> Racks to Support Future Habitation Platform and Exploration Missions*,
> NTRS 20250005924. SpaceX's price for a Falcon Heavy that recovers its
> boosters.

> SpaceX Falcon User's Guide, *Falcon Payload User's Guide*, September 2021
> edition,
> <https://www.spacex.com/assets/media/falcon-users-guide-2025-05-09.pdf>
> for the current one. The dimensions of the fairing.

> Blue Origin New Glenn Payload User's Guide, *New Glenn Payload User's
> Guide*, Rev C, October 2018. The payload volume of the fairing.

> Sohu 2024, news report of 6 May 2024 quoting the design office of the
> China Academy of Launch Vehicle Technology, <https://www.sohu.com/>. The
> dimensions of Long March 5's standard fairing.

> Kawasaki Heavy Industries, *H3 Payload Fairings for Launch Vehicle*,
> <https://global.kawasaki.com/en/mobility/air/space/h_3.html>. The
> dimensions of the fairing.

> SETS Space 2024, *Xenon, Krypton, or Argon Propellants for Hall Thruster*,
> <https://sets.space/xenon-krypton-or-argon-propellants-for-hall-thruster-efficiency-properties-applications-and-cost/>.
> The price of thruster propellants.

> U.S. Geological Survey 2025, *Mineral Commodity Summaries 2025*,
> <https://doi.org/10.3133/mcs2025>. The price of ammonia.

> Woodcock 2000, *In-Space Transportation Propulsion Architecture
> Assessment*, NTRS 20000085870. What a slow departure from the Earth costs
> in delta-v.

> Monheiser et al. 2021, *A Summary of the NEXT-C Flight Thruster
> Proto-Flight Testing*, NTRS 20210018563. Exhaust speed, thrust and power
> of a xenon ion thruster.

> Jue 2003, *Space Shuttle Main Engine: Thirty Years of Innovation*, NTRS
> 20020046693. The specific impulse of a hydrogen engine in vacuum.

> Jacobson and Manzella 2003, *50 kW Class Krypton Hall Thruster
> Performance*, NASA/TM-2003-212700, NTRS 20040008600. A Hall thruster on
> krypton.

> Nguyen and Steele 2015, *An Overview of SBIR Phase 2 In-Space Propulsion
> and Cryogenic Fluids Management*, NASA/TM-2015-218829, NTRS 20150015569.
> What an iodine thruster is aimed at.

> NASA Small Spacecraft Systems Virtual Institute, *State-of-the-Art of
> Small Spacecraft Technology, chapter 4: In-Space Propulsion*, 2026,
> <https://www.nasa.gov/smallsat-institute/sst-soa/in-space_propulsion/>.
> Thrusters on the market.

> Nakagawa et al. 2019, *Performance characterization of a miniature
> microwave discharge ion thruster operated with water*, Acta Astronautica
> 157, 294-299, <https://doi.org/10.1016/j.actaastro.2018.12.031>. A
> thruster that runs on water.

> Rafalskyi et al. 2021, *In-orbit demonstration of an iodine electric
> propulsion system*, Nature 599, 411-415,
> <https://doi.org/10.1038/s41586-021-04015-y>. The first iodine thruster in
> orbit.

> Oleson and McGuire 2011, *COMPASS Final Report: Enceladus Solar Electric
> Propulsion Stage*, NASA/TM-2011-216973, NTRS 20110007141. The mass of an
> ion thruster.

> World Health Organization 2020, *Iodine in drinking-water*,
> WHO/HEP/ECH/WSH/2020.5, <https://iris.who.int/handle/10665/338064>. The
> density of solid iodine.

> Prohaska et al. 2022, *Standard atomic weights of the elements 2021*, Pure
> and Applied Chemistry 94(5), 573-600,
> <https://doi.org/10.1515/pac-2019-0603>. The weights of hydrogen and
> oxygen.

> Elkins-Tanton et al. 2020, *Observations, Meteorites, and Models: A
> Preflight Assessment of the Composition and Formation of (16) Psyche*,
> Journal of Geophysical Research: Planets 125, e2019JE006296,
> <https://doi.org/10.1029/2019JE006296>. How much metal a metal-rich
> asteroid holds.

> King et al. 2015, *Modal mineralogy of CI and CI-like chondrites by X-ray
> diffraction*, Geochimica et Cosmochimica Acta 165, 148-160,
> <https://doi.org/10.1016/j.gca.2015.05.038>. What a CI meteorite is made
> of.

> Howard et al. 2015, *Classification of hydrous meteorites (CR, CM and C2
> ungrouped) by phyllosilicate fraction: PSD-XRD modal mineralogy and
> planetesimal environments*, Geochimica et Cosmochimica Acta 149, 206-222,
> <https://doi.org/10.1016/j.gca.2014.10.025>. What a CM meteorite is made
> of.

> Jarosewich 1990, *Chemical analyses of meteorites: A compilation of stony
> and iron meteorite analyses*, Meteoritics 25, 323-337,
> <https://doi.org/10.1111/j.1945-5100.1990.tb00717.x>. The metal in
> ordinary chondrites.

> Izawa et al. 2010, *Mineralogical and spectroscopic investigation of the
> Tagish Lake carbonaceous chondrite by X-ray diffraction and infrared
> reflectance spectroscopy*, Meteoritics and Planetary Science 45(4),
> 675-698, <https://doi.org/10.1111/j.1945-5100.2010.01043.x>. What the
> match for the darkest, reddest asteroids is made of.

> Hiroi et al. 2001, *The Tagish Lake Meteorite: A Possible Sample from a
> D-Type Asteroid*, Science 293, 2234-2236,
> <https://doi.org/10.1126/science.1063734>. Its carbon, and its match to an
> asteroid's colour.

> Alexander et al. 2007, *The origin and evolution of chondrites recorded in
> the elemental and isotopic compositions of their macromolecular organic
> matter*, Geochimica et Cosmochimica Acta 71, 4380-4403,
> <https://doi.org/10.1016/j.gca.2007.06.052>. The two forms of organic
> carbon.

> Yokoyama et al. 2023, *Samples returned from the asteroid Ryugu are
> similar to Ivuna-type carbonaceous meteorites*, Science 379, eabn7850,
> <https://doi.org/10.1126/science.abn7850>. The water in an asteroid
> sample.

> Lauretta et al. 2024, *Asteroid (101955) Bennu in the laboratory:
> Properties of the sample collected by OSIRIS-REx*, Meteoritics and
> Planetary Science 59, 2453. The hydrogen in an asteroid sample.

> Jones et al. 1990, *The composition and origin of the C, P, and D
> asteroids: Water as a tracer of thermal evolution in the outer belt*,
> Icarus 88(1), 172-192, <https://doi.org/10.1016/0019-1035(90)90184-B>. Ice
> in dark asteroids.

> Rivkin et al. 2000, *The nature of M-class asteroids from 3-µm
> observations*, Icarus 145(2), 351-368,
> <https://doi.org/10.1006/icar.2000.6354>. Water on metal-rich asteroids.

> Rubin et al. 2019, *Elemental and molecular abundances in comet
> 67P/Churyumov-Gerasimenko*, Monthly Notices of the Royal Astronomical
> Society 489, 594-607, <https://doi.org/10.1093/mnras/stz2086>. The ices of
> a comet.

> Dunn et al. 2010, *Analysis of ordinary chondrites using powder X-ray
> diffraction: 1. Modal mineral abundances*, Meteoritics and Planetary
> Science 45(1), 123-134,
> <https://doi.org/10.1111/j.1945-5100.2009.01011.x>. What an ordinary
> chondrite is made of.

> Jones et al. 2014, *Phosphate minerals in LL chondrites: A record of the
> action of fluids during metamorphism on ordinary chondrite parent bodies*,
> Geochimica et Cosmochimica Acta 132, 120-140,
> <https://doi.org/10.1016/j.gca.2014.01.027>. The phosphate minerals of
> ordinary chondrites.

> Mittlefehldt 2015, *Asteroid (4) Vesta: I. The howardite-eucrite-diogenite
> (HED) clan of meteorites*, Chemie der Erde - Geochemistry 75(2), 155-183,
> <https://doi.org/10.1016/j.chemer.2014.08.002>. The meteorites from Vesta.

> Grady et al. 2013, *Aubrites*, chapter 11 of the Atlas of Meteorites,
> Cambridge University Press, 261-271,
> <https://doi.org/10.1017/9781139016308.012>. The enstatite in aubrites.

> Keil 1968, *Mineralogical and chemical relationships among enstatite
> chondrites*, Journal of Geophysical Research 73(22), 6945-6976,
> <https://doi.org/10.1029/jb073i022p06945>. What an enstatite chondrite is
> made of.

> Sunshine et al. 2008, *Ancient Asteroids Enriched in Refractory
> Inclusions*, Science 320, 514-517,
> <https://doi.org/10.1126/science.1154340>. The calcium-rich grains of some
> asteroids.

> Cannon et al. 2023, *Precious and structural metals on asteroids*,
> Planetary and Space Science 225, 105608,
> <https://doi.org/10.1016/j.pss.2022.105608>. Platinum-group metals in iron
> meteorites.

---

The entries were moved here from economicspace's `CITATIONS.md`, section 4, on
2026-12-23, word for word.
