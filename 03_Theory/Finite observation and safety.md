# A finite observation of an infinite execution

**Purpose:** Understand the semantic issue raised by [Mertens et al., Appendix E](https://arxiv.org/html/2603.29550) in their discussion of [Kwiatkowska et al. (2013)](https://www.dcs.gla.ac.uk/~gethin/papers/ic-probag.pdf). The example below isolates the key set-theoretic point. It is not a reproduction or independent proof of their full automata counterexample.

Let the observable alphabet be {a,c}. Define an infinite-word safety language L as all infinite words over {a,c} containing at most one a. Now imagine a system that performs an unrelated action b forever. If we erase all b actions to observe only {a,c}, its infinite execution projects to the empty word ε.

- ε is **not an element of L**, because L was defined to contain only infinite words.
- ε is **not a bad prefix** of L: it can be extended to ccccc… which belongs to L.

So “the observed trace is not in L” is not equivalent to “a bad prefix has occurred.” The distinction matters when a model allows an execution to continue forever while producing no further actions visible to the property. It can be avoided or handled only by stating suitable semantics or assumptions; for example, a framework might include finite observations in the safety language or impose an appropriate progress condition. Such alternatives are not automatically interchangeable: their consequences need proof for each rule.

Mertens et al. argue that this issue affects specific statements in the 2013 paper and give a full automata counterexample. They define safety properties to include finite and infinite traces. We have not independently checked every premise of their full counterexample or whether later corrections exist. The lesson for this project is to make trace projection, termination, progress and fairness explicit before using a compositional safety guarantee.
