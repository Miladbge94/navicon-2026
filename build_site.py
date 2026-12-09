"""Builds companion_site_e4/index.html (interactive companion of the E4 poster).
Reuses the style sheet, hero scene and service-error chart of ../companion_site/index.html.
Run: python build_site.py   (after scripts/make_wv_animation.py has produced the map frames)
"""
import os, re, json, shutil
HERE = os.path.dirname(os.path.abspath(__file__))
OLD = open(os.path.join(HERE, '..', 'companion_site', 'index.html'), encoding='utf-8').read()
ANIM = r'E:\Milad\ZWD_Project\navicon\derived\wv_animation'

# ---------- map frames ----------
days = []
for date, label in [('2025-08-31', '31 August 2025, severe weather'), ('2025-01-15', '15 January 2025, dry winter')]:
    src = os.path.join(ANIM, date)
    meta = json.load(open(os.path.join(src, 'meta.json')))
    dst = os.path.join(HERE, 'assets', 'maps', date); os.makedirs(dst, exist_ok=True)
    for f in os.listdir(src):
        if f.endswith('.webp') or f == 'cbar.png':
            shutil.copy(os.path.join(src, f), dst)
    days.append({'date': date, 'label': label, 'hours': [h['h'] for h in meta['hours']],
                 'n': [h['n_stations'] for h in meta['hours']]})

style = re.search(r'(<style>\n/\* Self-hosted fonts.*?</style>\n<style>.*?)</style>', OLD, re.S).group(1)
scene_svg = re.search(r'(  <svg class="scene" id="scene".*?</svg>)', OLD, re.S).group(1)
js_all = re.search(r'<script>\n(\(function\(\)\{.*?)\n</script>', OLD, re.S).group(1)
scene_js = js_all[js_all.index('/* ================= hero scene'):js_all.index('/* ================= interactive')]
chart_js = js_all[js_all.index('/* ================= interactive'):js_all.rindex('})();')]

extra_css = r'''
/* ===== E4 additions ===== */
.steps{display:grid;grid-template-columns:repeat(4,1fr);gap:8px;margin-top:20px}
.steps a{text-decoration:none;color:#fff;background:rgba(255,255,255,.08);border:1px solid rgba(255,255,255,.18);border-radius:12px;padding:9px 8px;text-align:center;font-size:13.5px;line-height:1.2}
.steps a b{display:block;font-family:var(--serif);font-size:22px;color:#f3a46c}
.facts2{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin-top:20px;max-width:460px}
.facts2>div{border-top:2px solid var(--orange);padding-top:8px}
.facts2 .v{font-family:var(--serif);font-size:30px;line-height:1;font-weight:600}
.facts2 .l{font-size:12.5px;color:#c3cfe0;margin-top:5px;letter-spacing:.06em;text-transform:uppercase}
.chain{list-style:none;margin:6px 0 16px;position:relative}
.chain li{position:relative;padding:0 0 10px 30px}
.chain li::before{content:"";position:absolute;left:4px;top:.35em;width:13px;height:13px;border-radius:50%;border:3px solid var(--A);background:#fff}
.chain li.s::before{background:var(--navy);border-color:var(--navy)}
.chain li:not(:last-child)::after{content:"";position:absolute;left:11px;top:1.25em;bottom:-.1em;width:2px;background:#9fb6d6}
.chips{display:flex;flex-wrap:wrap;gap:8px 16px;background:var(--sky);border-radius:10px;padding:10px 14px;font-size:15px}
.chips span{display:inline-flex;align-items:center;gap:7px}.chips i{width:14px;height:14px;border-radius:4px;display:inline-block}
.bars2{display:grid;grid-template-columns:auto 1fr;gap:10px 12px;align-items:center;margin:8px 0 10px}
.bars2 .nm{font-weight:700;color:var(--navy);font-size:15.5px}.bars2 .nm small{display:block;font-weight:400;color:var(--muted);font-size:13px;font-style:italic}
.bars2 .bar{display:flex;align-items:center;gap:8px}.bars2 .bar span{height:20px;border-radius:5px}
.bars2 .bar b{font-family:var(--serif);font-size:19px;color:var(--navy);font-weight:600;white-space:nowrap}
.has{display:flex;gap:14px;align-items:center;background:#fdeee2;border-radius:12px;padding:12px 14px;margin:6px 0 18px}
.has .k{font-family:var(--serif);font-size:30px;font-weight:600;color:var(--navy)}
/* map player */
.player{background:#fff;border:1px solid var(--line);border-radius:14px;padding:12px;margin:10px 0 16px}
.player .tabs{display:flex;gap:8px;flex-wrap:wrap;margin-bottom:10px}
.player .tabs button{font:inherit;font-size:14px;font-weight:700;border:1px solid var(--sky-2);background:var(--sky);color:var(--navy);border-radius:999px;padding:7px 12px;cursor:pointer}
.player .tabs button.on{background:var(--navy);color:#fff;border-color:var(--navy)}
.player .frame{position:relative;border-radius:10px;overflow:hidden;background:#fff}
.player .frame img{width:100%;height:auto;display:block}
.player .clockbadge{position:absolute;right:10px;top:10px;background:rgba(19,41,75,.88);color:#fff;font-family:var(--serif);font-weight:600;font-size:22px;padding:4px 12px;border-radius:10px;font-variant-numeric:tabular-nums}
.player .ctrl{display:flex;align-items:center;gap:12px;margin-top:8px}
.player .ctrl button{flex:none;width:46px;height:46px;border-radius:50%;border:0;background:var(--orange);color:#fff;font-size:18px;cursor:pointer}
.player .cbar{max-width:420px;margin:4px auto 0}
.zoom2{display:grid;grid-template-columns:1fr 1fr;gap:10px}
.zoom2 b{display:block;font-size:14px;color:var(--navy);margin-bottom:4px}
/* tiles */
.tiles{display:grid;grid-template-columns:repeat(3,1fr);gap:8px;margin:8px 0 10px}
.tiles>div{background:var(--sky);border-radius:12px;padding:12px 10px}
.tiles .n{font-family:var(--serif);font-weight:600;font-size:34px;line-height:1;color:var(--navy)}.tiles .n small{font-size:.45em;margin-left:2px}
.tiles .t{font-weight:700;color:var(--navy);font-size:14.5px;margin-top:6px;line-height:1.2}.tiles .s{font-size:13px;color:var(--muted);line-height:1.25;margin-top:2px}
/* correction clock */
.clockwrap{display:grid;grid-template-columns:1fr;gap:6px;justify-items:center}
#cclock{width:100%;max-width:400px;height:auto;touch-action:none;cursor:grab;user-select:none}
#cclock text{font-family:var(--sans)}
.legend4{display:grid;grid-template-columns:1fr 1fr;gap:6px 14px;font-size:14px;width:100%;max-width:420px}
.legend4 span{display:flex;align-items:center;gap:7px}.legend4 i{width:22px;height:8px;border-radius:3px;display:inline-block}
/* flight */
#flight{background:linear-gradient(180deg,#0b1a33 0,#13294B 40%,#2f5b8f 100%);color:#fff;margin-top:34px;padding-bottom:34px}
#flight h2,#flight .tag{color:#fff}#flight .tag{color:#f3a46c}
#flight p{color:#dfe7f3}
.reel{display:flex;justify-content:center;margin:14px 0}
.reel video{width:100%;max-width:340px;max-height:78vh;border-radius:18px;box-shadow:0 18px 40px -16px rgba(0,0,0,.6);background:#000}
.alti{background:rgba(255,255,255,.08);border:1px solid rgba(255,255,255,.18);border-radius:14px;padding:14px;margin-top:14px}
.alti .row2{display:flex;align-items:center;gap:14px}
.alti svg{flex:none;width:90px;height:200px}
.alti .big{font-family:var(--serif);font-size:34px;font-weight:600;line-height:1}
.alti input[type=range]::-webkit-slider-runnable-track{background:linear-gradient(90deg,#f3a46c var(--p,50%),rgba(255,255,255,.3) var(--p,50%))}
.alti .small{color:#c3cfe0}
.qrcard{display:flex;gap:14px;align-items:center}
'''

H = []
H.append(f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>From Low-Cost GNSS Networks to Real-Time PPP Tropospheric Corrections | IEEE NAVICON 2026</title>
<meta name="description" content="Interactive companion to the IEEE NAVICON 2026 poster by Milad Bagheri and Paolo Dabove (Politecnico di Torino): a crowd of low-cost GNSS stations that measures water vapour, maps it over France and serves it back to users as a real-time correction.">
<meta name="author" content="Milad Bagheri, Paolo Dabove, Politecnico di Torino">
<meta name="theme-color" content="#13294B">
<link rel="canonical" href="https://miladbge94.github.io/navicon-2026/">
<meta property="og:title" content="From Low-Cost GNSS Networks to Real-Time PPP Tropospheric Corrections">
<meta property="og:description" content="Interactive poster, IEEE NAVICON 2026, Munich: moving water-vapour maps, the correction clock, and a flight through the troposphere.">
<meta property="og:image" content="https://miladbge94.github.io/navicon-2026/assets/france_pwv.webp">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Crect width='64' height='64' rx='14' fill='%2313294B'/%3E%3Cpath d='M14 40c6-5 12-5 18 0s12 5 18 0' stroke='%23E9EFF7' stroke-width='4' fill='none' stroke-linecap='round'/%3E%3Ccircle cx='32' cy='20' r='6' fill='%23E8772E'/%3E%3C/svg%3E">
<link rel="preload" href="assets/fonts/source-sans-3-latin.woff2" as="font" type="font/woff2" crossorigin>
{style}{extra_css}</style>
</head>
<body>

<header class="topbar">
  <div class="wrap">
    <div class="brand"><b>IEEE NAVICON 2026</b><br>Munich, 9 to 11 December 2026</div>
    <a class="pill" href="poster.pdf" download><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 4v11M7 10l5 5 5-5M5 20h14"/></svg>Poster PDF</a>
  </div>
</header>

<div class="hero">
{scene_svg}
  <div class="wrap hero-text">
    <div class="kicker">IEEE NAVICON 2026 · Interactive poster</div>
    <h1>From Low-Cost GNSS Networks to Real-Time PPP Tropospheric Corrections</h1>
    <div class="sub">Estimation Accuracy, Correction Lifetime, and Product Latency</div>
    <div class="who"><b>Milad Bagheri</b>, Paolo Dabove<br>Dept. of Environment, Land and Infrastructure Engineering (DIATI), Politecnico di Torino, Torino, Italy</div>
    <p class="message">Every satellite signal is slowed by the <em>water vapour</em> above us.</p>
    <p style="color:#d6e0ee;margin-top:10px">For positioning, that delay is an error; for weather, it is a measurement. Across France, hundreds of <b style="color:#f3a46c">low-cost GNSS stations</b> already run for everyday positioning. This research turns them into one instrument: it <b style="color:#fff">measures</b> the delay, <b style="color:#fff">maps</b> it over France, and finally aims to <b style="color:#fff">serve it back</b> to users as a real-time correction, to help Precise Point Positioning (PPP).</p>
    <div class="facts2">
      <div><div class="v">~500</div><div class="l">low-cost stations in France</div></div>
      <div><div class="v">~€400</div><div class="l">hardware per station</div></div>
    </div>
    <div class="steps">
      <a href="#measure"><b>1</b>Measure</a><a href="#accelerate"><b>2</b>Accelerate</a><a href="#map"><b>3</b>Map</a><a href="#serve"><b>4</b>Serve</a>
    </div>
  </div>
</div>

<nav class="jump" aria-label="Sections">
  <div class="wrap">
    <a href="#measure"><b>1</b>Measure</a><a href="#accelerate"><b>2</b>Accelerate</a><a class="hot" href="#map"><b>3</b>Moving maps</a><a href="#serve"><b>4</b>Serve</a><a class="hot" href="#clock">Correction clock</a><a class="hot" href="#flight">Flight through the troposphere</a><a href="#limits">Next steps</a><a href="#refs">References</a>
  </div>
</nav>

<main>
''')

H.append('''
<section id="measure">
  <div class="wrap">
    <div class="sec-head"><span class="badge" aria-hidden="true">1</span><span class="tag">Measure</span></div>
    <h2>A crowd of low-cost stations senses water vapour</h2>
    <p class="lead"><b>CentipedeRTK</b> [1] is a citizen-built, open-data RTK network, with about 500 low-cost stations in metropolitan France (mostly u-blox F9P receivers). An automated chain turns each one into a sensor:</p>
    <ul class="chain">
      <li>RINEX, 30&nbsp;s, every station</li><li>RTKLIB PPP [4], GPS + Galileo</li><li>Zenith total delay (ZTD)</li>
      <li>minus hydrostatic delay (Saastamoinen, GPT3 [6])</li><li class="s"><b>Zenith wet delay (ZWD)</b></li><li class="s"><b>Precipitable water vapour (PWV)</b></li>
    </ul>
    <figure class="fig narrow"><a href="assets/station_map.webp"><img src="assets/station_map.webp" alt="Map of the CentipedeRTK stations over France, coloured by height." loading="lazy"></a>
      <figcaption>Stations coloured by height; typically about 17&nbsp;km from the nearest station.</figcaption></figure>
    <div class="chips"><b style="color:var(--navy)">Different weather conditions:</b><span><i style="background:var(--A)"></i>dry</span><span><i style="background:var(--B)"></i>transitional</span><span><i style="background:var(--C)"></i>humid</span><span><i style="background:var(--D)"></i>severe</span></div>
  </div>
</section>

<section id="accelerate">
  <div class="wrap">
    <div class="sec-head"><span class="badge" aria-hidden="true">2</span><span class="tag">Accelerate</span></div>
    <h2>Faster orbits and clocks for real time</h2>
    <p>Precise positioning needs precise satellite orbits and clocks. The most precise arrive late; faster ones are less precise. How much water-vapour accuracy does each keep?</p>
    <div class="bars2">
      <div class="nm">Final<small>about 2 weeks</small></div><div class="bar"><span style="width:34%;background:var(--A)"></span><b>2.0 mm</b></div>
      <div class="nm">Rapid<small>about 1 day</small></div><div class="bar"><span style="width:35%;background:var(--A)"></span><b>2.0 mm</b></div>
      <div class="nm">Ultra-rapid<small>a few hours</small></div><div class="bar"><span style="width:58%;background:#8fb4e6"></span><b>3.4 mm</b></div>
      <div class="nm">Broadcast<small>real time</small></div><div class="bar"><span style="width:calc(100% - 84px);background:#c3cfe0"></span><b>5.8 mm</b></div>
    </div>
    <p class="small">Water-vapour (PWV) RMSE against the ERA5 reanalysis, 12 UTC, 15 January 2025, about 450 to 470 stations each [8]. 5.8&nbsp;mm of PWV is already a few centimetres of wet delay.</p>
    <div class="has"><div class="k">HAS</div><div><b>Galileo HAS [3], free and real time:</b> a first test at a geodetic EUREF station in Torino (not low-cost): PWV steady over about five hours, standard deviation 0.2&nbsp;mm. Stability only, not accuracy against ERA5.</div></div>
  </div>
</section>
''')

H.append(f'''
<section id="map">
  <div class="wrap">
    <div class="sec-head"><span class="badge" aria-hidden="true">3</span><span class="tag">Map</span></div>
    <h2>From stations to a continuous map, hour by hour</h2>
    <p>Press play: the network maps the water vapour over all of France every hour, from its own stations alone. Compare a stormy summer day with a dry winter day.</p>
    <div class="player" id="player">
      <div class="tabs" id="daytabs"></div>
      <div class="frame"><img id="mapimg" alt="Hourly water-vapour map over France" width="960" height="750"><span class="clockbadge" id="mapclock">12:00 UTC</span></div>
      <div class="ctrl"><button type="button" id="mapplay" aria-label="Play">&#9654;</button>
        <input type="range" id="maphour" min="0" max="22" value="11" aria-label="Hour of the day"></div>
      <img class="cbar" id="mapcbar" alt="Colour scale, PWV in millimetres">
      <p class="small" id="mapinfo" style="text-align:center;margin:4px 0 0"></p>
    </div>
    <p class="small">Kriged water vapour (PWV, mm) from the forward (real-time) solution, one-hour mean around each full hour. Dots: low-cost stations. Each day has its own colour scale. The first hour of the day is left out while the filter converges.</p>
    <h3>Next to the ERA5 reanalysis</h3>
    <div class="zoom2"><div><b>(a) Low-cost network, kriged</b><img src="assets/zoom_a.webp" alt="Zoom on south-east France from the low-cost network" loading="lazy"></div>
      <div><b>(b) ERA5 reanalysis (0.25° grid)</b><img src="assets/zoom_b.webp" alt="Zoom on south-east France from ERA5" loading="lazy"></div></div>
    <img src="assets/zoom_cbar.webp" alt="Shared colour scale, PWV and TCWV in millimetres" style="max-width:380px;margin:6px auto 4px" loading="lazy">
    <p class="small">31 August 2025, around 12 UTC (a severe-weather day), same colour scale. Using only its own stations, the network (a) shows the same broad pattern as ERA5 (b), with lower values in the core of the moist band.</p>
    <div class="eq" aria-label="Height-aware regression kriging"><div class="m"><span style="position:relative;display:inline-block"><i>Z</i><span style="position:absolute;left:.38em;top:-.5em;font-size:.85em">ˆ</span></span>(<i>x</i>) = [<i>a</i> + <i>b</i>Δ<i>λ</i> + <i>c</i>Δ<i>φ</i>]&#8202;<i>e</i><sup>−<i>h</i>/<i>H</i><sub>s</sub></sup> + Σ<sub><i>i</i></sub>&#8202;<i>w</i><sub><i>i</i></sub>[<i>Z</i>(<i>x</i><sub><i>i</i></sub>) − <i>m</i>(<i>x</i><sub><i>i</i></sub>)]</div></div>
    <p class="small"><b>Height-aware regression kriging.</b> Z: zenith wet delay. Drift × exponential decay with height (least squares), then ordinary kriging of the station residuals [9].</p>
  </div>
</section>

<section id="serve">
  <div class="wrap">
    <div class="sec-head"><span class="badge" aria-hidden="true">4</span><span class="tag">Serve</span></div>
    <h2>Corrections back to users, in real time</h2>
    <h3>a. What does real time cost?</h3>
    <div class="tiles">
      <div><div class="n">~5<small>mm</small></div><div class="t">within 1 to 2 h</div><div class="s">forward formal uncertainty</div></div>
      <div><div class="n">2.4<small>mm</small></div><div class="t">daily means</div><div class="s">median absolute difference, 4827 station-days</div></div>
      <div><div class="n">11<small>mm</small></div><div class="t">epoch by epoch</div><div class="s">median RMS (8 dry, 14 severe)</div></div>
    </div>
    <p><b>Nearly free in daily means, larger epoch by epoch, and a service sends epoch values.</b> Forward uses past data only, as in real time; backward also uses future data. Same data and models, so this is the effect of filter direction, not accuracy.</p>
    <figure class="fig narrow"><a href="assets/convergence.webp"><img src="assets/convergence.webp" alt="Formal uncertainty of the forward and backward estimates against time since start." loading="lazy"></a>
      <figcaption>How quickly the real-time (forward) estimate settles: formal uncertainty against time since start.</figcaption></figure>
  </div>
</section>

<section id="clock" aria-labelledby="clock-h" style="background:#fff;border-top:1px solid var(--line);border-bottom:1px solid var(--line);padding-bottom:30px">
  <div class="wrap">
    <div class="sec-head"><span class="badge" style="background:var(--orange)" aria-hidden="true"><svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="#fff" stroke-width="2.2" stroke-linecap="round"><circle cx="12" cy="13" r="8"/><path d="M12 9v4l3 2M9 2h6"/></svg></span><span class="tag">4b · Interactive</span></div>
    <h2 id="clock-h">The correction clock: how long does a correction last?</h2>
    <p>A correction is sent and then ages. <b>Drag the orange hand</b> (or use the slider). Each ring is one weather regime: coloured while the correction still beats the no-correction fallback (GPT3 climatology), hatched once it has expired and must be refreshed.</p>
    <div class="tool">
      <div class="clockwrap">
        <svg id="cclock" viewBox="0 0 320 320" role="img" aria-label="Correction clock with one ring per weather regime"></svg>
        <div class="legend4"><span><i style="background:var(--A)"></i>A dry (outer ring)</span><span><i style="background:var(--B)"></i>B transitional</span><span><i style="background:var(--C)"></i>C humid</span><span><i style="background:var(--D)"></i>D severe (inner ring)</span></div>
      </div>
      <div class="readout" style="margin-top:12px">
        <span class="lab" id="age-lab">Correction age</span>
        <output class="age" id="age" for="tau">6 h</output>
      </div>
      <input type="range" id="tau" min="0" max="7" step="1" value="6" aria-labelledby="age-lab" aria-valuetext="6 hours">
      <div class="ticks" id="ticks" aria-label="Computed ages"></div>
      <svg class="chart" id="chart" viewBox="0 0 340 270" role="img" aria-label="Service error against correction age for the four weather regimes, with the GPT3 climatology levels."></svg>
      <ul class="rows" id="rows"></ul>
      <p class="summary" id="summary" aria-live="polite"></p>
    </div>
    <div class="eq" aria-label="Equation 1"><div class="m"><i>S</i>(<i>τ</i>) = √<span class="rad">⟨[<i>ZWD</i>(<i>t</i> + <i>τ</i>) − <i>ZWD</i>(<i>t</i>)]<sup>2</sup>⟩</span></div><span class="no">(1)</span></div>
    <div class="eq" aria-label="Equation 2"><div class="m"><i>ε</i><span class="ss"><span>2</span><i>service</i></span>(<i>τ</i>) = <i>σ</i><span class="ss"><span>2</span><i>est</i></span> + <i>S</i><sup>2</sup>(<i>τ</i>) + <i>ε</i><span class="ss"><span>2</span><i>spatial</i></span></div><span class="no">(2)</span></div>
    <div class="concl">
      <div class="tag">What the paper concludes</div>
      <ul class="regimes">
        <li><span class="bars" aria-hidden="true"><span style="background:var(--C)"></span><span style="background:var(--D)"></span></span><span><b>Humid (C) and severe (D):</b> refresh about every 5 to 6 hours.</span></li>
        <li><span class="bars" aria-hidden="true"><span style="background:var(--A);height:9px"></span></span><span><b>Dry (A):</b> below the climatology for at least the 12 hours analysed.</span></li>
        <li><span class="bars" aria-hidden="true"><span style="background:var(--B);height:9px"></span></span><span><b>Transitional (B):</b> no crossing within 12&nbsp;h; about seven hours once the climatology’s seasonal bias is removed.</span></li>
      </ul>
      <p class="tagline">Let the refresh rate follow the weather.</p>
    </div>
    <ul class="notes">
      <li>Ages computed from 30 minutes to 12 hours; the clock and the chart snap to them. The analysis stops at 12 hours, so the clock covers one turn of 12 hours.</li>
      <li>Equation 2 adds the estimate uncertainty (about 5 to 6&nbsp;mm), the ageing from Equation 1 and an assumed 7&nbsp;mm interpolation error as if independent. Filter smoothing and noise make the intervals approximate.</li>
      <li>Each regime is judged against its own GPT3 climatology level (26 to 28&nbsp;mm). Real time is simulated on archived observations with final orbits and clocks.</li>
    </ul>
  </div>
</section>

<section id="products">
  <div class="wrap">
    <div class="sec-head"><span class="tag">4c</span></div>
    <h2>What does real time need from orbits and clocks?</h2>
    <div class="tscroll"><table>
      <thead><tr><th>Product</th><th>Latency</th><th>ZWD vs final (mm)</th><th>Height (cm)</th></tr></thead>
      <tbody><tr><td><b>Rapid</b></td><td>about 1 day</td><td>0.8</td><td>0.2</td></tr><tr><td><b>Ultra-rapid</b></td><td>about 2 h</td><td>6.1</td><td>1.8</td></tr>
      <tr style="background:#fdeee2"><td><b>Broadcast</b></td><td>real time</td><td>never converges (σ 58)</td><td>n/a</td></tr></tbody></table></div>
    <p class="small">Median absolute difference from final products, 478 stations. Height: the wet-delay error goes almost entirely into the vertical, about 2.9 times larger (our GPS + Galileo geometry, consistent with [5]; not an end-to-end test).</p>
    <p class="caveat" style="font-style:normal">A day-old rapid product loses almost nothing and ultra-rapid costs about 6&nbsp;mm, but broadcast alone never converges. So the network cannot run on its own: it needs a real-time orbit and clock stream, such as the free Galileo HAS [3], and the tropospheric correction adds to that service.</p>
  </div>
</section>

<section id="flight">
  <div class="wrap">
    <div class="sec-head"><span class="badge" style="background:var(--orange)" aria-hidden="true">✈</span><span class="tag">Bonus · just for fun</span></div>
    <h2>A flight through the wet delay</h2>
    <p>On the way to Munich, the plane came down through the troposphere. Every metre of descent puts more water vapour above you: the bar on the left of the video is the wet delay a GNSS signal would pick up above the window. By the runway, almost the whole column is overhead: the delay I estimate every day.</p>
    <div class="reel"><video id="reel" src="assets/zwd_flight.mp4" poster="assets/zwd_flight_poster.jpg" muted loop playsinline controls preload="metadata"></video></div>
    <div class="alti">
      <b>Try it: how much wet delay is above you?</b>
      <div class="row2" style="margin-top:8px">
        <svg id="altisvg" viewBox="0 0 90 200" aria-hidden="true"></svg>
        <div style="flex:1;min-width:0">
          <div class="small">Altitude</div><div class="big" id="altv">1.0 km</div>
          <div class="small" style="margin-top:8px">Wet delay still above you</div><div class="big" id="zwdv">90 mm</div>
          <div class="small" id="pctv"></div>
        </div>
      </div>
      <input type="range" id="alt" min="0" max="11000" step="100" value="1000" aria-label="Altitude in metres">
      <p class="small" style="margin-top:6px">From the height decay fitted to the whole French network on 31 August 2025 at 12 UTC (wet delay about 161&nbsp;mm at sea level, scale height about 1.7&nbsp;km). The stations reach only about 2.3&nbsp;km, so higher up this is an illustration, not a measurement.</p>
    </div>
  </div>
</section>

<section id="limits">
  <div class="wrap">
    <div class="sec-head"><span class="tag">Limitations and next steps</span></div>
    <h2>What comes next</h2>
    <ul class="dots">
      <li>Real time simulated on archived data, with final orbits and clocks.</li>
      <li>Next benchmark: numerical weather model forecasts, not climatology.</li>
      <li>Height factor from geometry; end-to-end positioning test next.</li>
      <li>The 7&nbsp;mm interpolation error is assumed; correction maps of the wet delay will measure it.</li>
      <li>Beyond positioning: the same real-time wet-delay field is a dense, fast water-vapour sensor that could complement numerical weather models.</li>
    </ul>
  </div>
</section>

<section id="refs">
  <div class="wrap">
    <div class="sec-head"><span class="tag">References</span></div>
    <ol class="refs">
      <li>P. Bosser et al., “Evaluation of tropospheric estimates from CentipedeRTK, a collaborative network of low-cost GNSS stations,” <i>GPS Solut.</i>, vol.&nbsp;28, art.&nbsp;158, 2024.</li>
      <li>P. Dabove and M. Bagheri, “Assessing low-cost GNSS network performance for atmospheric and positioning applications: A preliminary multi-station analysis of a low-cost network,” in <i>Proc. IEEE/ION PLANS</i>, 2025, pp.&nbsp;505-510.</li>
      <li>I. Fernández-Hernández et al., “Galileo high accuracy service: Initial definition and performance,” <i>GPS Solut.</i>, vol.&nbsp;26, no.&nbsp;3, art.&nbsp;65, 2022.</li>
      <li>T. Takasu and A. Yasuda, “Development of the low-cost RTK-GPS receiver with an open source program package RTKLIB,” in <i>Proc. Int. Symp. GPS/GNSS</i>, Jeju, Korea, 2009.</li>
      <li>R. Santerre, “Impact of GPS satellite sky distribution,” <i>Manuscripta Geodaetica</i>, vol.&nbsp;16, pp.&nbsp;28-53, 1991.</li>
      <li>D. Landskron and J. Böhm, “VMF3/GPT3: Refined discrete and empirical troposphere mapping functions,” <i>J. Geod.</i>, vol.&nbsp;92, no.&nbsp;4, pp.&nbsp;349-360, 2018.</li>
      <li>P. Dabove and M. Bagheri, “Enhancing atmospheric monitoring capabilities: A comparison of low- and high-cost GNSS networks for tropospheric estimations,” <i>Remote Sens.</i>, vol.&nbsp;16, no.&nbsp;12, art.&nbsp;2223, 2024.</li>
      <li>M. Bagheri and P. Dabove, “Assessing real-time PPP performance for PWV estimation using low-cost GNSS stations and multi-source correction products,” <i>Int. Arch. Photogramm. Remote Sens. Spatial Inf. Sci.</i>, vol.&nbsp;XLIX-B3-2026, pp.&nbsp;745-752, 2026.</li>
      <li>M. Bagheri and P. Dabove, “Kriging-based interpolation of zenith wet delay from dense low-cost GNSS observation,” presented at the European Navigation Conf. (ENC), 2026.</li>
    </ol>
    <div class="download">
      <div><b>The poster</b><p>IEEE NAVICON 2026, Munich, 9 to 11 December 2026</p></div>
      <a class="btn orange" href="poster.pdf" download><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 4v11M7 10l5 5 5-5M5 20h14"/></svg>Download the poster (PDF)</a>
    </div>
  </div>
</section>
</main>

<footer>
  <div class="wrap">
    <h3>Contact</h3>
    <p class="contact"><b>Milad Bagheri</b>, <a href="mailto:milad.bagheri@polito.it">milad.bagheri@polito.it</a><br>Paolo Dabove, <a href="mailto:paolo.dabove@polito.it">paolo.dabove@polito.it</a><br>Dept. of Environment, Land and Infrastructure Engineering (DIATI), Politecnico di Torino, Torino, Italy</p>
    <p><b>Acknowledgment.</b> Carried out within the SPACE IT UP! project funded by the Italian Space Agency (ASI), CUP E53C24000300006, and the Earth Observation Fund of the Presidency of the Council of Ministers.</p>
    <div class="logos">
      <img class="wide" src="assets/logo_polito_diati.webp" width="586" height="120" alt="Politecnico di Torino, DIATI" loading="lazy">
      <img src="assets/logo_asi.webp" width="256" height="120" alt="Agenzia Spaziale Italiana" loading="lazy">
      <img src="assets/logo_spaceitup.webp" width="96" height="120" alt="SPACE IT UP!" loading="lazy">
    </div>
  </div>
</footer>

<script src="assets/service_curves.js"></script>
<script>
window.MAPDAYS = {json.dumps(days)};
</script>
<script>
(function(){{
'use strict';
var NS='http://www.w3.org/2000/svg';
var reduce=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches;
function el(tag,attrs,parent){{var e=document.createElementNS(NS,tag);for(var k in attrs)e.setAttribute(k,attrs[k]);if(parent)parent.appendChild(e);return e}}
''')

clock_js = r'''
/* ================= map player ================= */
(function(){
  var days=window.MAPDAYS||[];if(!days.length)return;
  var img=document.getElementById('mapimg'),clk=document.getElementById('mapclock'),sl=document.getElementById('maphour'),
      btn=document.getElementById('mapplay'),cbar=document.getElementById('mapcbar'),info=document.getElementById('mapinfo'),tabs=document.getElementById('daytabs');
  var di=0,k=0,timer=null;
  function pad(n){return (n<10?'0':'')+n}
  function show(){var d=days[di];k=Math.max(0,Math.min(d.hours.length-1,k));var h=d.hours[k];
    img.src='assets/maps/'+d.date+'/h'+pad(h)+'.webp';clk.textContent=pad(h)+':00 UTC';sl.max=d.hours.length-1;sl.value=k;
    sl.style.setProperty('--p',(k/(d.hours.length-1)*100)+'%');cbar.src='assets/maps/'+d.date+'/cbar.png';
    info.textContent=d.label+' · '+d.n[k]+' stations';}
  days.forEach(function(d,i){var b=document.createElement('button');b.type='button';b.textContent=d.label;b.addEventListener('click',function(){di=i;
    tabs.querySelectorAll('button').forEach(function(x,j){x.classList.toggle('on',j===i)});show()});if(!i)b.classList.add('on');tabs.appendChild(b);
    d.hours.forEach(function(h){var p=new Image();p.src='assets/maps/'+d.date+'/h'+pad(h)+'.webp'})});
  function stop(){clearInterval(timer);timer=null;btn.innerHTML='&#9654;';btn.setAttribute('aria-label','Play')}
  btn.addEventListener('click',function(){if(timer){stop();return}btn.innerHTML='&#10074;&#10074;';btn.setAttribute('aria-label','Pause');
    timer=setInterval(function(){k=(k+1)%days[di].hours.length;show()},650)});
  sl.addEventListener('input',function(){stop();k=+sl.value;show()});
  k=days[0].hours.indexOf(12);if(k<0)k=0;show();
})();

/* ================= flight: wet delay above an altitude ================= */
(function(){
  var A=161.5,HS=1689;               /* France-wide fit, 31 Aug 2025 12 UTC (scripts/make_cevenol_maps.py) */
  var s=document.getElementById('alt');if(!s)return;
  var svg=document.getElementById('altisvg');
  var col=el('rect',{x:30,y:10,width:30,height:180,rx:8,fill:'rgba(255,255,255,.15)'},svg);
  var fill=el('rect',{x:30,width:30,rx:8,fill:'#5ec8d8'},svg);
  var plane=el('text',{x:66,'font-size':16,fill:'#fff'},svg);plane.textContent='✈';
  function upd(){var h=+s.value,z=A*Math.exp(-h/HS),f=z/A;
    document.getElementById('altv').textContent=(h/1000).toFixed(1)+' km';
    document.getElementById('zwdv').textContent=(z<10?z.toFixed(1):z.toFixed(0))+' mm';
    document.getElementById('pctv').textContent=(f*100<1?(f*100).toFixed(2):(f*100).toFixed(0))+' % of the column at sea level';
    fill.setAttribute('height',(180*f).toFixed(1));fill.setAttribute('y',(190-180*f).toFixed(1));
    plane.setAttribute('y',(190-180*h/11000+5).toFixed(1));s.style.setProperty('--p',(h/11000*100)+'%')}
  s.addEventListener('input',upd);upd();
  var v=document.getElementById('reel');
  if(v&&'IntersectionObserver' in window&&!reduce){new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){var p=v.play();if(p&&p.catch)p.catch(function(){})}else v.pause()})},{threshold:.5}).observe(v)}
})();
'''

clock_hook = r'''
/* ================= correction clock (driven by the same data as the chart) ================= */
var CK=document.getElementById('cclock');
var CX=160,CY=160,RR=[128,108,88,68],SW=16;
function ang(t){return t/12*2*Math.PI-Math.PI/2}
function arc(r,t0,t1){var a0=ang(t0),a1=ang(Math.min(t1,11.999));var large=(t1-t0)>6?1:0;
  return 'M'+(CX+r*Math.cos(a0)).toFixed(2)+' '+(CY+r*Math.sin(a0)).toFixed(2)+' A'+r+' '+r+' 0 '+large+' 1 '+(CX+r*Math.cos(a1)).toFixed(2)+' '+(CY+r*Math.sin(a1)).toFixed(2)}
var defs=el('defs',{},CK);
R.forEach(function(r,i){var p=el('pattern',{id:'hatch'+i,width:6,height:6,patternUnits:'userSpaceOnUse',patternTransform:'rotate(45)'},defs);
  el('rect',{width:6,height:6,fill:'#f3f5f9'},p);el('line',{x1:0,y1:0,x2:0,y2:6,stroke:r.colour,'stroke-width':2.2,opacity:.55},p)});
el('circle',{cx:CX,cy:CY,r:152,fill:'#13294B'},CK);
el('circle',{cx:CX,cy:CY,r:142,fill:'#fff'},CK);
/* crossing age per regime: log-interpolated between computed ages; null if it never crosses within 12 h */
var CROSS=R.map(function(r){for(var i=1;i<LAGS.length;i++){var a=r.service_mm[i-1]-r.clim_rms_mm,b=r.service_mm[i]-r.clim_rms_mm;
  if(a<0&&b>=0){var f=-a/(b-a);return Math.exp(Math.log(LAGS[i-1])+f*(Math.log(LAGS[i])-Math.log(LAGS[i-1])))}}return null});
R.forEach(function(r,i){var c=CROSS[i];
  el('circle',{cx:CX,cy:CY,r:RR[i],fill:'none',stroke:'#eef2f7','stroke-width':SW},CK);
  el('path',{d:arc(RR[i],0,c||12),fill:'none',stroke:r.colour,'stroke-width':SW,'stroke-linecap':'butt'},CK);
  if(c)el('path',{d:arc(RR[i],c,12),fill:'none',stroke:'url(#hatch'+i+')','stroke-width':SW},CK);
});
for(var hh=0;hh<12;hh++){var a=ang(hh),r1=142,r2=hh%3===0?132:136;
  el('line',{x1:CX+r1*Math.cos(a),y1:CY+r1*Math.sin(a),x2:CX+r2*Math.cos(a),y2:CY+r2*Math.sin(a),stroke:'#13294B','stroke-width':hh%3===0?2.4:1.2},CK);
  var tx=el('text',{x:CX+147*Math.cos(a)*0+CX*0+(CX+158*Math.cos(a)),y:CY+158*Math.sin(a)+4,'text-anchor':'middle','font-size':11,'font-weight':700,fill:'#fff'},CK);
  tx.setAttribute('x',(CX+147*Math.cos(a)).toFixed(1));tx.setAttribute('y',(CY+147*Math.sin(a)+4).toFixed(1));tx.textContent=hh===0?'0/12':hh;tx.setAttribute('font-size',hh===0?9:11)}
var hand=el('line',{x1:CX,y1:CY,stroke:'#E8772E','stroke-width':4,'stroke-linecap':'round'},CK);
var knob=el('circle',{r:9,fill:'#E8772E',stroke:'#fff','stroke-width':3},CK);
el('circle',{cx:CX,cy:CY,r:40,fill:'#fff',stroke:'#dbe3ee'},CK);
var cAge=el('text',{x:CX,y:CY+2,'text-anchor':'middle','font-size':22,'font-weight':700,fill:'#13294B'},CK);
var cSub=el('text',{x:CX,y:CY+20,'text-anchor':'middle','font-size':9.5,fill:'#465163'},CK);
function clockSet(k){var t=LAGS[k],a=ang(t),L=148;
  hand.setAttribute('x2',(CX+L*Math.cos(a)).toFixed(1));hand.setAttribute('y2',(CY+L*Math.sin(a)).toFixed(1));
  knob.setAttribute('cx',(CX+L*Math.cos(a)).toFixed(1));knob.setAttribute('cy',(CY+L*Math.sin(a)).toFixed(1));
  cAge.textContent=fmtAge(t);var n=R.filter(function(r){return r.service_mm[k]<r.clim_rms_mm}).length;cSub.textContent=n+' of 4 still useful'}
function fromClock(e){var r=CK.getBoundingClientRect();var x=(e.clientX-r.left)/r.width*320-CX,y=(e.clientY-r.top)/r.height*320-CY;
  var a=Math.atan2(y,x)+Math.PI/2;if(a<0)a+=2*Math.PI;var t=a/(2*Math.PI)*12;if(t<0.3)t=t<0.15&&lastK===LAGS.length-1?12:0.5;set(nearest(Math.max(0.5,t)),true)}
var lastK=6,cdrag=false;
CK.addEventListener('pointerdown',function(e){cdrag=true;CK.setPointerCapture&&CK.setPointerCapture(e.pointerId);fromClock(e)});
CK.addEventListener('pointermove',function(e){if(cdrag)fromClock(e)});
CK.addEventListener('pointerup',function(){cdrag=false});
'''

# hook clockSet into set(): add a call at the end of set()
chart_js2 = chart_js.replace("  if(push&&history.replaceState){history.replaceState(null,'','#tau='+t)}",
                             "  if(typeof clockSet==='function'){clockSet(k);lastK=k}\n  if(push&&history.replaceState){history.replaceState(null,'','#tau='+t)}")
assert chart_js2 != chart_js
# insert the clock code before the slider wiring (after rows are built)
mark = "/* slider: one step per computed age"
chart_js2 = chart_js2.replace(mark, clock_hook + mark)
chart_js2 = chart_js2.replace("var tgt=document.getElementById('try')", "var tgt=document.getElementById('clock')")
H.append(scene_js + clock_js + chart_js2 + '})();\n</script>\n</body>\n</html>\n')
html = ''.join(H)
for ch in ('\u2014', '\u2013'):
    assert ch not in html, 'dash in page'
open(os.path.join(HERE, 'index.html'), 'w', encoding='utf-8').write(html)
print('index.html', len(html), 'bytes; map days', [d['date'] for d in days])
