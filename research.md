---
layout: default
title: Research
---
## RESEARCH

I use small earthquakes to study how faults slip. A single seismogram tells us when waves reach a station. Put recordings from hundreds of stations together, and we can start to see which parts of a fault are active and how that activity changes with time.

[Monitoring](#monitoring) · [Fault structure](#structure) · [Repeater scaling](#source) · [Quasi-repeaters](#quasi-repeaters) · [Silent slip](#silent-slip) · [Yangbi](#triggering) · [Delaware Basin](#delaware-basin) · [Future interests](#future)

### AI and earthquake monitoring
{:#monitoring}

[![AI-PAL uses local detections to train a phase picker and build a relocated catalog.](./figures/software/ai-pal.png)](./figures/software/ai-pal.png)

How do we know if a fault really became more active, or if we just got better at detecting earthquakes?

I developed [PALM](./software.html#palm) to detect and locate earthquakes and then use their waveforms to search for similar events. With [AI-PAL](./software.html#ai-pal), we use the initial detections to train a phase picker on local recordings. This lets us adapt the picker to a new region without labeling thousands of seismograms by hand.

In Southern California, I'm working on getting these catalogs out in near real time. One question I keep coming back to is how to tell a real cluster of small earthquakes from a pattern of picking errors at a noisy station.

[PALM paper](https://doi.org/10.1785/0220210111) · [AI-PAL paper](https://doi.org/10.1029/2025JB031294) · [ANSS seminar recording](https://www.youtube.com/watch?v=ME5cZfKUcLk)

* * *

### Fault zone structure and seismic hazard
{:#structure}

<p><a href="./figures/highlights/xiaojiang.png"><img src="./figures/previews/xiaojiang.webp" width="1100" height="731" loading="lazy" alt="Shallow and deep earthquakes along the Xiaojiang Fault, with a comparison of locked and creeping sections."></a></p>

*[Zhou et al. (2022), Fig. 4](https://doi.org/10.1016/j.tecto.2022.229364)*

How much can we learn about a fault between large earthquakes? Along the Xiaojiang Fault in southeastern Tibet, we used small earthquakes to map where the fault was active between major ruptures.

Seismic waves also tell us about the rocks on either side of a fault. Along the Xianshuihe–Anninghe fault zone, we used waves that travel along the fault interface to trace its geometry. At Ridgecrest, we studied how quickly high-frequency waves lose energy as they travel through damaged rock. These observations help us investigate how fault structure affects the shaking we feel at the surface.

[Xiaojiang microseismicity](https://doi.org/10.1016/j.tecto.2022.229364) · [Fault zone head waves](https://doi.org/10.1093/gji/ggad131) · [Ridgecrest damage zones](https://doi.org/10.1785/0220250403)

* * *

### Seismic source and scaling relationship
{:#source}

#### Repeater scaling
{:#repeater-scaling}

<p><a href="./figures/highlights/repeater-scaling.png"><img src="./figures/previews/repeater-scaling.webp" width="1100" height="1273" loading="lazy" alt="Recurrence time versus seismic moment for repeating earthquakes worldwide and in four regions. The lower bound has a slope of one third on logarithmic axes."></a></p>

*[Wang et al. (2026), Fig. 8](https://doi.org/10.1029/2025JB033433)*

How often does an earthquake repeat? In our global study of repeating earthquakes, we found that earthquakes of similar size can take very different amounts of time to repeat. The scatter was too large to fit a single scaling law worldwide.

The shortest recurrence times told us a different story. When we selected sequences that repeat fairly regularly over long periods and accounted for differences in fault creep rates, we found a clear lower bound. The shortest recurrence time scaled with the cube root of seismic moment, just as the classic crack model predicts. We first saw this on the creeping San Andreas Fault and then found a similar pattern worldwide.

#### Quasi-repeating earthquakes in Türkiye
{:#quasi-repeaters}

[![How we distinguish simple repeater sequences from sequences with partial ruptures.](./figures/highlights/rupture-patches.png)](./figures/highlights/rupture-patches.png)

How much of the same patch ruptures each time? On the Erkenek-Pütürge Fault in Türkiye, we found [quasi-repeaters](https://doi.org/10.1029/2024GL114367) in 30 of 43 repeating earthquake sequences. Their waveforms and the time differences between P and S arrivals suggest that some events ruptured only part of the patch.

[Quasi-repeater detection code](./software.html#quasi-repeater)

#### Silent slip in Türkiye
{:#silent-slip}

<p><a href="./figures/highlights/turkiye-slip.png"><img src="./figures/previews/turkiye-slip.webp" width="1100" height="885" loading="lazy" alt="Satellite radar images and timing of eight slip events in Türkiye, including the two high-stress-drop silent events A1 and A2."></a></p>

*[Luo et al. (2025), Fig. 1](https://doi.org/10.1029/2024AV001457)*

How much stress can a fault release quietly? After the 2023 earthquake doublet in Türkiye, we compared satellite radar images with seismic records. Two silent slip events stood out. We saw no clear high-frequency seismic waves or local aftershocks, yet their estimated stress drops were about 4–6 MPa, comparable to those of ordinary earthquakes.

* * *

### Earthquake triggering mechanism
{:#triggering}

#### Foreshock triggering at Yangbi
{:#yangbi}

<p><a href="./figures/highlights/yangbi.png"><img src="./figures/previews/yangbi.webp" width="1100" height="695" loading="lazy" alt="Migration of the Yangbi foreshocks and a model of how stress transfer and aseismic slip contributed to triggering."></a></p>

*[Zhou et al. (2022), Fig. 10](https://doi.org/10.1029/2022JB024534)*

Did one earthquake trigger the next at Yangbi? Three major foreshocks preceded the 2021 magnitude 6.1 Yangbi earthquake in southwestern China. We reconstructed their ruptures and calculated how each changed the stress on nearby faults. The stress changes could explain a cascade of earthquakes. But we also found three repeating earthquake sequences during the foreshock period and saw aftershock zones expand with time. These observations suggest that aseismic slip helped trigger the sequence too.

#### Induced seismicity in the Delaware Basin
{:#delaware-basin}

<p><a href="./figures/highlights/delaware-basin.png"><img src="./figures/previews/delaware-basin.webp" width="1100" height="792" loading="lazy" alt="Maps and cross sections of the Delaware Basin showing declining shallow seismicity near Reeves and expanding deep seismicity near Culberson."></a></p>

*Zhou et al., under review*

What triggered earthquakes in the Delaware Basin? In West Texas and southeastern New Mexico, we measured how earthquakes clustered in short bursts and tracked how each cluster spread over time.

We identified 48 clusters with persistent migration, accounting for about two thirds of the earthquakes in our catalog. Most were in the Culberson area, where seismicity spread slowly along deep faults, often downward. This pattern suggests that pressure from deep wastewater injection traveled into faults in the crystalline basement.

[Cluster analysis code](https://github.com/YijianZhou/Cluster-Level-Seismicity-Characterization) · [Archived software](https://zenodo.org/records/21987467)

* * *

### Future research interests
{:#future}

How common are silent slip events with large stress drops? What determines whether a fault patch ruptures in part or in full? I want to compare observations across many faults to find out. I plan to use AI agents to build aftershock catalogs and estimate earthquake source properties, then test how much the patterns we see depend on station coverage and the way we detect small earthquakes.

[See representative papers by research field](./publications.html)
