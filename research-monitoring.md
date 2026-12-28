---
layout: default
title: AI and earthquake monitoring
parent: /research.html
---
[← All research topics](./research.html)

## AI and earthquake monitoring

### PALM: Finding small earthquakes with matched filtering

[![PALM detects and locates earthquakes, then uses their waveforms as templates to find additional events.](./figures/software/palm.png)](./figures/software/palm.png)

*[Zhou et al. (2021)](https://doi.org/10.1785/0220210111) — PALM detection and matched filtering.*

How many small earthquakes can we find in continuous seismic recordings? I developed [PALM](./software.html#palm) to pick P and S arrivals, group them into earthquakes, and locate each event. We then use the waveforms of those earthquakes as templates to search for weaker events with similar signals.

[PALM paper](https://doi.org/10.1785/0220210111) · [GitHub](https://github.com/YijianZhou/PALM)

### AI-PAL: Training a phase picker on local data

[![The original AI-PAL workflow trains a local phase picker on PAL detections and produces a relocated earthquake catalog.](./figures/software/ai-pal.png)](./figures/software/ai-pal.png)

*[Zhou et al. (2025)](https://doi.org/10.1029/2025JB031294) — Local training and earthquake relocation with AI-PAL.*

How do we train a picker for a new region without labeling thousands of seismograms by hand? In [AI-PAL](./software.html#ai-pal), we use the rule-based PAL algorithm to generate training examples from local recordings. We then run the trained picker on the continuous data and use PAL to associate its picks into earthquakes.

[AI-PAL paper](https://doi.org/10.1029/2025JB031294) · [GitHub](https://github.com/YijianZhou/AI-PAL)

### AI-PAL: An ensemble of phase pickers (ongoing work)

<p><a href="./figures/software/ai-pal-ensemble.png"><img src="./figures/software/ai-pal-ensemble.png" width="1659" height="879" loading="lazy" alt="Four neural network architectures trained on local PAL labels and global CEED data produce eight pickers. The diagrams illustrate how their detections overlap."></a></p>

*AI-PAL picker ensemble (ongoing work). Panels c and d illustrate how the pickers might complement one another.*

What if different pickers recognize different kinds of earthquakes? In our current AI-PAL design, we train each of four neural network architectures twice, once on local examples labeled by PAL and once on the global CEED dataset. That gives us two groups of four pickers.

We keep a pair of P and S arrivals if at least two pickers **within the same group** agree.

### Near-real-time monitoring in Southern California

In Southern California, I'm working on getting these catalogs out in near real time. One question I keep coming back to is how to tell a real cluster of small earthquakes from a pattern of picking errors at a noisy station.

[ANSS seminar recording](https://www.youtube.com/watch?v=ME5cZfKUcLk)

### Future research interests

I plan to use AI agents to build aftershock catalogs and estimate earthquake source properties, then test how much the patterns we see depend on station coverage and the way we detect small earthquakes.

* * *

[All research topics](./research.html) · [Representative papers](./publications.html)
