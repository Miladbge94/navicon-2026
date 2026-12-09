# IEEE NAVICON 2026: Interactive Poster

Interactive, mobile-first companion to the IEEE NAVICON 2026 poster (Munich, 9 to 11 December 2026):

**From Low-Cost GNSS Networks to Real-Time PPP Tropospheric Corrections: Estimation Accuracy, Correction Lifetime, and Product Latency**
Milad Bagheri, Paolo Dabove · DIATI, Politecnico di Torino

Live page (after deployment): https://miladbge94.github.io/navicon-2026/ (the QR code on the poster points here)

- The PhD story in four steps: Measure, Accelerate, Map, Serve
- Moving water-vapour maps: hourly kriged PWV over France for a severe day (31 Aug 2025) and a dry day (15 Jan 2025), from the forward (real-time) solution
- The correction clock: drag the hand to age a correction; one ring per weather regime, linked to the service-error chart
- Product latency table and the main condition (real-time orbits and clocks)
- Bonus: a flight through the troposphere (video) and an altitude slider for the wet delay above you
- Poster PDF (`poster.pdf`)

Static site (`index.html` + `assets/`), no build step needed to serve it. `build_site.py` regenerates `index.html`
(it reuses the style, scene and chart of `../companion_site/` and copies the map frames made by
`navicon/scripts/make_wv_animation.py`). Maps: `navicon/scripts/make_cevenol_maps.py` and `make_wv_animation.py`.

Deploy: copy the contents of this folder to the root of the `navicon-2026` repository (`build_site.py` and this README
can stay), push to `main`, make the repository public and enable GitHub Pages from the `main` branch root.

Carried out within the SPACE IT UP! project funded by the Italian Space Agency (ASI), CUP E53C24000300006, and the Earth Observation Fund of the Presidency of the Council of Ministers.
