---
layout: default
title: AI and comprehensive earthquake catalogs
parent: /research.html
---
[← All research topics](./research.html)

## AI and comprehensive earthquake catalogs

When and where did an earthquake occur? How large was the rupture, and how did the fault slip? I want to build earthquake catalogs that answer all of these questions by combining precise locations with source parameters such as seismic moment and stress drop, as well as focal mechanisms.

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

### POSE: From P-wave first motions to focal mechanisms

<p><a href="./figures/highlights/pose-workflow.png"><img src="./figures/previews/pose-workflow.webp" width="1100" height="947" loading="lazy" alt="Four steps in the POSE workflow, from a vertical seismogram to estimated probabilities of upward and downward P-wave first motion."></a></p>

*[Wang et al. (2025), Fig. 1](https://doi.org/10.1029/2025JB032118) — How POSE estimates the probability that the first P-wave motion is up or down.*

When the P wave arrives, does the ground first move up or down? Combining these first motions across stations helps us determine how the fault slipped, even for small earthquakes.

We developed POSE, a rule-based picker that uses order statistics and entropy to determine P-wave polarities.

<p><a href="./figures/highlights/pose.png"><img src="./figures/previews/pose.webp" width="1100" height="529" loading="lazy" alt="Maps and triangular diagrams comparing focal mechanisms from POSE with previously published solutions in the southeastern Tibetan Plateau."></a></p>

*[Wang et al. (2025), Fig. 9](https://doi.org/10.1029/2025JB032118) — Focal mechanisms from POSE (2013–2019) and earlier studies (2000–2021).*

In the southeastern Tibetan Plateau, we obtained about twice as many focal mechanisms with POSE as with the deep learning picker APP. In Southern California, the two methods yielded similar numbers of solutions.

[POSE paper](https://doi.org/10.1029/2025JB032118) · [BibTeX](./citations/2025JB032118.bib)

### Near-real-time monitoring in Southern California

In Southern California, I'm working on getting these catalogs out in near real time. One question I keep coming back to is how to tell a real cluster of small earthquakes from a pattern of picking errors at a noisy station.

[ANSS seminar recording](https://www.youtube.com/watch?v=ME5cZfKUcLk)

### Future research interests

I plan to use AI agents to build aftershock catalogs and estimate earthquake source properties, then test how much the patterns we see depend on station coverage and the way we detect small earthquakes.

* * *

[All research topics](./research.html) · [Representative papers](./publications.html)
