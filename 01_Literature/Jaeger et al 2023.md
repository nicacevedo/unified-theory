# Jaeger, Noheda and van der Wiel (2023): Toward a formal theory for computing machines made out of whatever physics offers

**Source:** Herbert Jaeger, Beatriz Noheda and Wilfred G. van der Wiel, *Nature Communications* 14, 4911. [DOI](https://doi.org/10.1038/s41467-023-40533-1); [open article](https://pmc.ncbi.nlm.nih.gov/articles/PMC10432384/); [extended preprint](https://arxiv.org/abs/2307.15408).

**Reading status:** Initial analytical reading of the journal perspective, particularly the abstract, introduction, “The algorithmic and cybernetic modes of computing,” “Aligning and contrasting algorithmic and cybernetic computing,” and “The core challenge for a theory of physical computing.” The extended preprint and full formal details require separate study.

## Problem and approach

The authors argue that systematic engineering of unconventional physical computing needs a theory that can describe diverse physical processes while remaining useful across design levels (Introduction; “The core challenge”). They propose a bottom-up strategy called *fluent computing*, rather than simply assuming a symbolic, stepwise model (Abstract). This is a research proposal, not an already completed universal theory.

## Concepts and formalization

- **Algorithmic and cybernetic modes:** The article contrasts models of stepwise symbolic transformations with models of ongoing, coupled signal processing. It also states that the distinction is not a strict either–or: analog and interactive models can combine aspects of both (“Aligning and contrasting algorithmic and cybernetic computing”).
- **Hierarchical modeling:** Task descriptions, intermediate models and physical machine interfaces occur at different levels. The article illustrates this with a calculator and a steam-engine governor (Fig. 1 and accompanying discussion).
- **Chronicles and couplings:** The paper calls suitably modeled, potentially multimodal temporal signals *chronicles*, and represents their relationships through dynamical couplings. Their exact mathematical treatment and limits need further study, including the extended version.
- **Design tension:** A framework must accommodate diverse physical phenomena while providing understandable engineering guidance across abstraction levels (“The core challenge”).

## Contribution and scope

The article offers a perspective, examples and a proposed direction for formalization, motivated by unconventional physical systems. It does not establish that every physical system is a computer or prove a general advantage over digital systems. The introduction explicitly does not further address quantum computing. Its broad statements about simulation universality need careful interpretation under assumptions about computability and approximation; they should not be adopted as an unrestricted theorem.

**Relevance to this project:** It directly precedes the ambition to relate physical dynamics and computational design. Its treatment of temporal interaction and abstraction is especially important before selecting a finite-state model.

**Questions for further reading:** What are the exact definitions and formal results of fluent computing in the extended work? How are resource costs, error, interfaces and composition represented? How do its abstraction relationships compare with Horsman et al.? Do not assume these are absent until the relevant material has been checked.

## Extended version: a point for follow-up

The separately identified [extended preprint](https://arxiv.org/html/2307.15408) develops fluent computing in §7. Sections 7.2–7.3 distinguish binding and coupling and use modeled observers to describe relationships within and across abstraction levels. This initial examination is not a verification of its complete formalism or theorems; check those sections in detail before comparing its abstraction guarantees with a proposed finite-state model.

The extended preprint §7.3 explicitly calls its cross-level update schema incomplete with respect to synchronizing temporal progressions, leaving additional specifications to the modeler. It is a limitation acknowledged in that source, not a demonstrated gap in the subsequent literature. The formal observer is a modeling construct and should not automatically be identified with Horsman et al.'s computational entity.
