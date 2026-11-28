# Govern and ten Wolde (2014): cellular sensing resources

Christopher C. Govern and Pieter Rein ten Wolde, “Optimal resource allocation in cellular sensing systems,” *PNAS* 111, 17486–17491 (2014), [doi:10.1073/pnas.1411524111](https://doi.org/10.1073/pnas.1411524111). [Author-hosted article](https://ir.amolf.nl/pub/6320/15816OA.pdf).

**Reading depth:** Main article abstract, model, resource-limit sections and Discussion, including the accessible indexed text. The supplementary derivations and numerical comparison with *E. coli* have not been independently audited. Claims below are the authors' results within their stated sensing model.

## Question and model

What limits the precision with which a cellular network estimates an external concentration? The paper studies a receptor-driven push–pull network that averages receptor binding states over a readout lifetime. Receptor binding and molecular reactions fluctuate; readout molecules carry information about past receptor occupancy, and fuel turnover drives the network away from equilibrium. Its principal analysis concerns sensing a concentration treated as static on the relevant integration timescale, rather than arbitrary time-varying signals.

## Main results and assumptions to retain

In the paper's Results and Discussion, three classes constrain sensing: receptor count combined with integration time, the number of readout molecules, and work from fuel turnover over the integration period. The authors interpret their derived limits as a bottleneck: increasing a different class cannot overcome a limiting class. Their allocation principle balances the classes so that resources are not used in excess of what the other classes can exploit. Trade-offs can still occur within a class, such as between receptor number and integration time.

This conclusion is tied to the paper's receptor–readout model, precision criterion and optimization assumptions. It is not a theorem that every computing system has exactly three resource classes, or that all general multi-objective optima equalize resources. The paper's comparison with the *E. coli* chemotaxis network is a model-based empirical interpretation, not experimental validation of our RC model. Constants and thermodynamic lower bounds in this paper should not be transferred to a different protocol without checking their derivations and boundaries.

## Comparison with the RC example

Both analyses relate a noisy dynamical process, a task, an observation mechanism and resources. In the repository's RC task, the target is a specified earlier random input and the main energy constraint is ideal source work. In this paper, the primary target is a static concentration, and receptor time, molecular copies and chemical fuel all matter. Neither the task distributions nor the resource boundaries are matched. Similar relaxation or a shared error measure alone does not establish equal physical capabilities or an architecture ranking.

**Relevance:** This is substantial existing work on physically grounded capability–resource relationships. It strengthens the case for studying explicit mechanisms while making any broad novelty claim premature. A useful next comparison would specify one shared stochastic input, target, observation horizon and loss, derive each device's admissible input–output law, and enumerate non-equivalent resources without converting molecules into joules by assumption.

## A closely related time-varying model

[Malaguti and ten Wolde (2021), Results: Theory and sensing error](https://doi.org/10.7554/eLife.62574), extend the sampling framework to a time-varying signal in a specified push–pull model. They distinguish sampling error from dynamical error: integration suppresses some receptor noise but older observations can be less informative about the present. Their signal and kinetic assumptions, including a stationary Gaussian Markov input and independent receptors, are explicit in their model. This is closer in spirit to the RC temporal task, but still does not make the two tasks identical. We have read the model and sensing-error discussion, not independently checked all derivations or the biological application.
