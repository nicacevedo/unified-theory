# Physical computation research

A theory-first research project. The current aim and scope are in [the research statement](00_Research_Vision/Research%20statement.md).

- `00_Research_Vision/`: motivation and research direction.
- `01_Literature/`: source-based reading notes.
- `02_Concepts/`: provisional definitions and questions.
- `03_Theory/`: formal models, results and limitations.
- `04_Experiments/`: small reproducible computational checks of the models.
- `05_Research_Journal/`: syntheses, decisions and next steps.
- `06_Manuscripts/`: future manuscripts.

The project remains theory-led. Computational checks test consequences of stated models; they do not validate physical implementations. Reference management software is optional. Sources and specific sections are recorded in the notes.

Start with the [cross-substrate synthesis](05_Research_Journal/Cross-substrate%20synthesis.md) for the current research direction, results and limitations. The [common framework](02_Concepts/Common%20computational%20framework.md), [shared temporal benchmark](03_Theory/Shared%20temporal%20estimation%20baseline.md) and [restricted physical comparison](03_Theory/Restricted%20cross-substrate%20work%20comparison.md) contain the principal models. The [thermodynamic tracking bound](03_Theory/Thermodynamic%20tracking%20bound.md) is the current class-level result; its modules and their evidence status are listed in the [theorem register](03_Theory/Theorem%20register.md). The [research priorities](05_Research_Journal/Research%20priorities.md) note gives the latest status assessment. The [theoretical synthesis](05_Research_Journal/Theoretical%20synthesis.md) connects the bounds to the unified-theory questions (Track II). Its newest test case is [temporal change detection](03_Theory/Temporal%20change%20detection.md), a comparison task with a uniform arrow-of-time work bound (a corollary of Bo et al. 2015). The [passive-versus-driven note](03_Theory/Passive%20versus%20driven%20separation.md) is the latest result: the earlier numerical "fuel substitutes for state count" pattern was a search artefact, and it is replaced by exact statements about when fuel is needed. The earlier [research review](05_Research_Journal/Research%20review%20and%20next%20questions.md) and [finite model](03_Theory/Finite%20model%20and%20limitations.md) remain available.

The [Track I frontier audit](03_Theory/Track%20I%20frontier%20audit.md) reconstructs the general posterior theorem, corrects the multiclass activity threshold and derives the exact passive frontier with bounded physical input-energy modulation. New results await separate review; deterministic checks are in `04_Experiments/track_i_frontier_audit.js`.

**Track II:** [Unified computational theory](03_Theory/Unified%20computational%20theory.md) is the formal core. [Task structure and physical interaction](03_Theory/Task%20structure%20and%20physical%20interaction.md) proves a task-dependent separation for independent-input parity at matched ideal work/activity, and a quotient-task theorem. `04_Experiments/track_ii_unification_check.js` reproduces 162 deterministic checks. New proofs await separate review; no full physical implementation or originality claim.

**Simultaneous-task milestone:** [Simultaneous tasks and architectural optimality](03_Theory/Simultaneous%20tasks%20and%20architectural%20optimality.md), [Posterior frontier proof closure](03_Theory/Posterior%20frontier%20proof%20closure.md), and [Physical interaction and digital baseline](03_Theory/Physical%20interaction%20and%20digital%20baseline.md). Exact ideal multi-task variational frontiers, local sufficiency and strict integrated-vs-specialist-portfolio separation; finite hybrid evaluation; independent rational history-witness enclosure. Run `node 04_Experiments/multitask_architecture_check.js`. Separate referee and physical costs remain open.
