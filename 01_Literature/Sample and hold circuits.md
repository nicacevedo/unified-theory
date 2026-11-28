# Sample-and-hold: source note

**Sources:** [Mohammed et al. (2014), “Methodology for designing and verifying switched-capacitor sample and hold circuits used in data converters”](https://doi.org/10.1049/iet-cds.2013.0272); [C. Enz et al., switched-capacitor thermal noise analysis, arXiv:1908.08099](https://arxiv.org/abs/1908.08099).

**Reading status:** Selected source descriptions and noise/settling discussions; the complete design methodology and quantitative claims have not been independently checked. The arXiv version lists Christian Enz, Antonino Caizzone, Assim Boukhayma and François Krummenacher; verify the final version before formal bibliographic reuse.

The first paper treats sample-stage settling and distinguishes sampling, holding, amplifier and quantization noise. The second studies thermal-noise estimation in switched-capacitor circuits, including track-and-hold settings. Neither source implies that the simple [two-resistor model](../03_Theory/RC%20physical%20observation%20model.md) is a complete practical sampler. Circuit topology, finite acquisition, initial conditions, stage correlations and amplifier/switch effects matter.

**Next:** Match the precise chosen topology to a source's assumptions before adopting any engineering noise or energy formula. Determine the cost of providing a held input value rather than silently assuming it is free.
