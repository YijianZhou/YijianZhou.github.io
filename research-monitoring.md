---
layout: default
title: AI and earthquake monitoring
parent: /research.html
---
[← All research topics](./research.html)

## AI and earthquake monitoring

### Building local earthquake catalogs with PALM and AI-PAL

[![AI-PAL uses local detections to train a phase picker and build a relocated catalog.](./figures/software/ai-pal.png)](./figures/software/ai-pal.png)

How do we know if a fault really became more active, or if we just got better at detecting earthquakes?

I developed [PALM](./software.html#palm) to detect and locate earthquakes and then use their waveforms to search for similar events. With [AI-PAL](./software.html#ai-pal), we use the initial detections to train a phase picker on local recordings. This lets us adapt the picker to a new region without labeling thousands of seismograms by hand.

[PALM paper](https://doi.org/10.1785/0220210111) · [AI-PAL paper](https://doi.org/10.1029/2025JB031294)

### Near-real-time monitoring in Southern California

In Southern California, I'm working on getting these catalogs out in near real time. One question I keep coming back to is how to tell a real cluster of small earthquakes from a pattern of picking errors at a noisy station.

[ANSS seminar recording](https://www.youtube.com/watch?v=ME5cZfKUcLk)

### Future research interests

I plan to use AI agents to build aftershock catalogs and estimate earthquake source properties, then test how much the patterns we see depend on station coverage and the way we detect small earthquakes.

* * *

[All research topics](./research.html) · [Representative papers](./publications.html)
