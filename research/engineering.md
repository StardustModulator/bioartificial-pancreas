# Engineering review and risk register

Blood supply → tissue → device interface → living tissue → secretion → return transport → systemic action. Glucose must arrive, oxygen must sustain metabolism, insulin must leave and secretion must fall when glucose falls. Slow recovery deserves as much attention as slow onset. A single downstream value conflates multiple delays.

| Architecture | Intended benefit | Key cost | Discriminating evidence |
|---|---|---|---|
| Free intraportal islets | Vascular exchange | Inflammation, immune drugs, poor retrieval | Clinical endpoints and organ toxicity |
| Closed planar chamber | Recovery and containment | Footprint, seal failure, tissue reaction | Aged transfer curves, integrity and retrieval accounting |
| Microcapsules | Distributed surface | Aggregation, migration, difficult removal | Worst local supply and fraction recovered |
| Open scaffold | Vessel ingrowth | Immune access and explant injury | Perfusion and functional mass with drug burden |
| Oxygen-assisted chamber | Control of local supply | Maintenance and power dependency | Interrupted supply and other solutes |
| Blood-perfused device | High exchange | Clotting, bleeding, occlusion | Hemocompatibility and long-term patency |
| Immune-modified cells | Less reliance on isolation | Surveillance and growth risks | Independent long-term containment and safety evidence |

Cell exclusion does not guarantee exclusion of soluble mediators. Fibrosis can occur without antigen-specific rejection. Alloimmunity, recurrent type 1 autoimmunity and foreign-body response require separate evidence. Retrieval must include escaped material and tissue injury.

## Paired measurement concept

Proposed instrument for a **cell-free** tabletop test. Use a shared input, reference bypass, interchangeable passive test section, independent flow measurement and time-synchronized optical readouts of inert tracer. Record raw time, temperature, flow, instrument identity, commanded changes and measured input separately. An automated switch can randomize the order of repeated transitions. No patient connection, drug delivery or therapeutic controller.

| Challenge | Expected signal | Control |
|---|---|---|
| Added transport resistance | Slower test response with stable bypass | Hold flow and fixture volume constant |
| Instrument offset | Shift follows instrument | Swap sensors, check stable reference |
| Extra volume | Slower arrival varying with flow | Blank fixture, independent flow meter |
| Frozen signal or dropout | Flat or missing samples | Distinct invalid state and timestamps |
| Preferential leak | Early arrival and distorted tail | Check mixing and routing |

Compare downstream-only, paired and flow-aware estimates. Measure rise and fall times to 50% and 90%, integrated recovery, missed faults, false alarms and indeterminate rate. Split data by assembly and day before fitting. Hold out combined faults and unseen geometry. Size validation from independent pilot variability and a prespecified worthwhile effect. Repeated readings on one fixture are correlated. If gains disappear on held-out fixtures or cannot exceed uncertainty, simplify or add a measurement. A tracer cannot establish living tissue performance.

## Safety work for a future regulated collaboration

| Hazard | Failure of an apparently reassuring measurement | Evidence required |
|---|---|---|
| Cell loss | Bulk signal misses depleted regions | Spatial and independent functional assessment |
| Delayed secretion | Average glucose conceals severe lows | Recovery kinetics and adjudicated events |
| Immune injury or scarring | Intact shell acquires a hostile exterior | Functional history paired to independent pathology |
| Growth or escape | Unsafe tissue may still secrete | Identity, containment, surveillance, retrieval |
| Infection or damage | Normal output can precede a complication | Biocompatibility, integrity, sterility and clinical rescue planning |
| Power or sensor failure | Stale readings look normal | Invalid state and independent reference |
| Burden | A working device demands frequent intervention | Time, cost, replacements and reported experience |

Engage clinical, engineering, biomaterials, transplant immunology, statistical, regulatory and patient expertise. Obtain jurisdiction-specific combination product classification. ISO 14971 and ISO 10993 inform risk and biological evaluation. Assess software, electrical and usability standards for the intended use. Device compliance alone cannot establish cell product safety.
