---
layout: default
---
## SOFTWARE

### PALM
PALM builds earthquake catalogs from continuous seismograms. It picks and associates seismic phases, locates earthquakes, and uses matched filtering to find additional events.  
[GitHub](https://github.com/YijianZhou/PALM) · [Paper](https://doi.org/10.1785/0220210111)

[![PALM uses located earthquakes as templates for matched filtering and relocates the resulting detections.](./figures/software/palm.png)](./figures/software/palm.png)

### AI-PAL
AI-PAL uses the rule-based PAL algorithm to generate training data from local seismograms. It trains AI phase pickers for the region and uses their picks to build earthquake catalogs, including in real time.  
[GitHub](https://github.com/YijianZhou/AI-PAL) · [Paper](https://doi.org/10.1029/2025JB031294)

[![AI-PAL trains a local phase picker on PAL detections and relocates events using differential arrival times.](./figures/software/ai-pal.png)](./figures/software/ai-pal.png)

### Quasi-repeater
Quasi-repeater detects repeating and quasi-repeating earthquakes. We used it to study how ruptures vary within repeater sequences on the Erkenek-Pütürge Fault in southeastern Turkey.  
[GitHub](https://github.com/YijianZhou/Quasi-repeater) · [Paper](https://doi.org/10.1029/2024GL114367)

<p style="text-align: center">
  <a href="./figures/software/quasi-repeater.png"><img src="./figures/software/quasi-repeater.png" width="324" loading="lazy" alt="Waveform correlation and S–P time differences distinguish repeater sequences with and without quasi-repeaters."></a>
</p>

### Cluster-Level Seismicity Characterization
I developed this workflow to study induced earthquakes in the Delaware Basin. It groups earthquakes into clusters, measures how activity occurs in bursts, and tracks how seismicity migrates through each cluster.  
[GitHub](https://github.com/YijianZhou/Cluster-Level-Seismicity-Characterization) · [Zenodo](https://zenodo.org/records/21987467) · [Preprint](https://doi.org/10.22541/essoar.15015017/v1)

<p>
  <a href="./figures/software/clustering.jpeg"><img src="./figures/previews/clustering.webp" width="1100" height="1120" loading="lazy" alt="Delaware Basin earthquake clusters after DBSCAN denoising, HDBSCAN clustering, merging and manual refinement."></a>
</p>

[back](./)
