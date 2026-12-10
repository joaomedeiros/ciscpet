---
title: "FWI - Optimization in time and in frequency domains"
weight: 13
---

<!-- Note: the original text cites "one of our recent papers [1]" but the page has no reference list. -->

For practical 3D models of the earth subsurface FWI methods demand considerable computational resources in terms of memory and processing time. This issue is well known and was also illustrated in one of our recent papers [1] through a complexity analysis of a time-domain FWI algorithm. Reductions of these computational costs are, therefore, desirable as they may save hours or even days of processing time and allow to deal with larger earth models. We investigate different algorithmic approaches, combined with hardware-oriented programming techniques, for speeding up FWI methods. The focus is on reducing the time and the memory space complexities of the adjoint operators, but all stages of the FWI process will be studied and optimized whenever possible.

The details of how a FWI method is implemented determine its execution time and memory usage. Different techniques can be applied to improve the performance of FWI algorithms, for instance, using more compact and efficient data structures and exploiting the specific characteristics of existing hardware architectures, such as cache memory and multicore CPUs/GPUs. A study on these aspects should naturally try to optimize the adjoint operators, as their calculation is the major bottleneck in the FWI methods. Nevertheless, other parts of a FWI algorithm may be optimized in general. Another point to note is that a change of perspective between time-domain and frequency-domain FWI as well as a shift from the gradient-based FWI to derivative-free methods bring new opportunities for improving the steps of a seismic inversion process.

<figure><img src="/images/seismic/shot2.resized.png" alt="Seismic shot gather" width="600" height="165"></figure>
<figure><img src="/images/seismic/shot3.resized.png" alt="Seismic shot gather" width="600" height="164"></figure>
<figure><img src="/images/seismic/shot5.resized.png" alt="Seismic shot gather" width="600" height="164"></figure>
