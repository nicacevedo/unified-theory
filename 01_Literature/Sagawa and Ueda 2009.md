# Sagawa and Ueda (2009): measurement and erasure

**Source:** Takahiro Sagawa and Masahito Ueda, “Minimal Energy Cost for Thermodynamic Information Processing: Measurement and Information Erasure,” *Physical Review Letters* 102, 250602 (2009). [DOI](https://doi.org/10.1103/PhysRevLett.102.250602); [authors' open PDF](https://cat.phys.s.u-tokyo.ac.jp/~ueda/SagawaPRL102.pdf).

**Reading status:** Abstract and paper's measurement and erasure statements, including Eqs. (2)–(4) and their example. Proof details and later literature have not been independently audited.

The authors analyze measurement and information erasure using a specified memory and thermal environment. They relate work bounds to information and free-energy changes, and show in their model that the division of work between measurement and erasure depends on the memory and protocol. Their combined measurement-and-erasure bound is stated under their framework's assumptions; it is not a generic per-sample price for an arbitrary analog sensor.

**Relevance:** The RC observation comparison needs a physical readout, memory, initialization and reuse protocol before a measurement cost can be derived. The paper motivates accounting for those stages, but its finite-memory model cannot simply be applied to ideal continuous voltage samples without specifying a suitable mapping, finite precision and assumptions.

**Avoid:** assuming that every observation costs k_B T ln 2, that measurement by itself always has a strictly positive work cost, or that a reset cost can be assigned without a state distribution and physical protocol. Exact signs and applicability depend on the defined work and free-energy conventions.

**Publication correction:** The original article has a published [2011 erratum](https://doi.org/10.1103/PhysRevLett.106.189901) and an associated [comment](https://doi.org/10.1103/PhysRevLett.104.198903) and [reply](https://doi.org/10.1103/PhysRevLett.104.198904). Their existence has been verified from the publisher's record, but their full contents have not been independently assessed here. Read them before relying on the article's specific quantitative bounds.
