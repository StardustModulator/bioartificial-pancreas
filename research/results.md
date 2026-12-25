# Dimensionless transport model

Can resistance outside a thinner slab erase the advantage of a shorter diffusion path? These illustrative calculations use arbitrary ratios. They predict neither viable cell numbers nor a safe implant geometry.

## Derivation

Consider half a symmetric slab, center x = 0 and surface x = L. With steady uniform consumption q, constant diffusivity D, no flow and zero central flux, D C″ = q. Integration gives a surface-to-center drop qL²/(2D). Each surface supplies flux qL. External passive resistance R adds qLR from bulk to surface. R has units of time per length.

Use reference half-thickness L₀, demand q₀ and diffusivity D₀. Define h = L/L₀, d = D/D₀, m = q/q₀ and r = RD₀/L₀. Divide by q₀L₀²/(2D₀). The total drop is **m(h²/d + 2rh)**. Face area at fixed volume scales as 1/h. Internal diffusion time scales as h²/d. It excludes the boundary, secretion kinetics and circulation. Different solutes need separate parameters.

| h | r | Area | Internal drop | External drop | Total drop | Internal time |
|---:|---:|---:|---:|---:|---:|---:|
| 0.5 | 0 | 2 | 0.25 | 0 | 0.25 | 0.25 |
| 0.5 | 0.5 | 2 | 0.25 | 0.5 | 0.75 | 0.25 |
| 0.5 | 2 | 2 | 0.25 | 2 | 2.25 | 0.25 |
| 1 | 0 | 1 | 1 | 0 | 1 | 1 |
| 1 | 0.5 | 1 | 1 | 1 | 2 | 1 |
| 1 | 2 | 1 | 1 | 4 | 5 | 1 |
| 2 | 0 | 0.5 | 4 | 0 | 4 | 4 |
| 2 | 0.5 | 0.5 | 4 | 2 | 6 | 4 |
| 2 | 2 | 0.5 | 4 | 8 | 12 | 4 |

For m = d = 1 the reference h = 1, r = 0.5 has total 2. A half-thickness design breaks even at r = 1.75. At r = 2 its drop is 12.5% higher despite twice the area. Thinning always helps at equal resistance. The calculation does not imply that thinning increases resistance.

Doubling demand doubles both drops. Halving internal diffusivity doubles the internal term alone. At h = 0.5 and r = 2 the external layer causes 89% of the drop. At h = 2 and r = 0.5 the internal term accounts for 67%. The regimes call for different interventions.

At h = d = 1 both (m = 1, r = 0.5) and (m = 2, r = 0) give a drop of 2. Independent flux could discriminate these cases. Lower consumption due to cell loss could improve central oxygen and mislead a monitoring system.

Real tissue has nonuniform consumption, aggregates, evolving vascular supply and fibrosis. A predicted drop greater than available bulk concentration indicates model breakdown. Never interpret it as negative oxygen. Reproduce with `python3 tools/model.py`.
