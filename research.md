---
layout: default
title: Research
---
## RESEARCH

I use small earthquakes to study how faults slip. A single seismogram tells us when waves reach a station. Put recordings from hundreds of stations together, and we can start to see which parts of a fault are active and how that activity changes with time.

### AI-driven high-resolution seismology

How do we know if a fault really became more active, or if we just got better at detecting earthquakes?

I developed [PALM](./software.html#palm) to detect and locate earthquakes and then use their waveforms to search for similar events. With [AI-PAL](./software.html#ai-pal), we use the initial detections to train a phase picker on local recordings. This lets us adapt the picker to a new region without labeling thousands of seismograms by hand.

[![AI-PAL uses local detections to train a phase picker and build a relocated catalog.](./figures/software/ai-pal.png)](./figures/software/ai-pal.png)

In Southern California, I'm working on getting these catalogs out in near real time. One question I keep coming back to is how to tell a real cluster of small earthquakes from a pattern of picking errors at a noisy station.

[PALM paper](https://doi.org/10.1785/0220210111) · [AI-PAL paper](https://doi.org/10.1029/2025JB031294) · [ANSS seminar recording](https://www.youtube.com/watch?v=ME5cZfKUcLk)

* * *

### Fault slip and earthquake rupture

What does it mean for an earthquake to repeat? On the Erkenek-Pütürge Fault in Türkiye, we compared waveform similarity and the time between P and S arrivals across stations. In 30 of 43 repeater sequences, we found events consistent with only part of the same fault patch rupturing.

[![How we distinguish simple repeater sequences from sequences with partial ruptures.](./figures/highlights/rupture-patches.png)](./figures/highlights/rupture-patches.png)

The 2023 earthquake doublet gave us another way to look at fault slip. By comparing satellite radar observations with seismic records, we found two silent slip events with stress drops of about 4–6 MPa. How often do faults release that much stress without producing clear high-frequency seismic waves?

[Quasi-repeater paper](https://doi.org/10.1029/2024GL114367) · [Silent slip paper](https://doi.org/10.1029/2024AV001457) · [Detection code](./software.html#quasi-repeater)

* * *

### Induced seismicity and earthquake triggering

In the Delaware Basin, oil and gas production, hydraulic fracturing, and wastewater injection often take place close together. How can we tell which operations might be triggering earthquakes?

I study one cluster at a time. I measure how tightly earthquakes group into short bursts and track how the front and back of each active zone move. A short burst near a well and a sequence that spreads slowly over several years tell us different things about how a fault responds.

<p><a href="./figures/software/clustering.jpeg"><img src="./figures/previews/clustering.webp" width="1100" height="1110" loading="lazy" alt="Maps showing how we identify and refine earthquake clusters in the Delaware Basin."></a></p>

In the Culberson area, we observed persistent migration along deep faults. I'm interested in how pressure from injection travels through the subsurface and why some faults respond long after injection begins.

[Cluster analysis code](https://github.com/YijianZhou/Cluster-Level-Seismicity-Characterization) · [Archived software](https://zenodo.org/records/21987467)

* * *

[See representative papers by research field](./publications.html)
