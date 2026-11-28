# A finite task–resource example in Censi's framework

**Status:** Pedagogical translation, not a new result. See [Censi, §III and Definition 10](https://arxiv.org/html/1512.08055). The numerical values are stipulated and do not describe measured devices.

## Model

Consider a single binary-output task. For a fixed input distribution and a fixed decision rule, two implementations have these stipulated expected success probabilities and exact per-use costs:

- Implementation A: success probability 0.9; cost 3.
- Implementation B: success probability 0.8; cost 1.

The cost includes all operations within the declared boundary; we assume no other implementations or protocols. The values are abstract units. The success probability is an average under the fixed distribution, not a worst-case guarantee.

Following Censi's design-problem-with-implementation structure, take:

- Functionality poset F = {0, 0.8, 0.9}, ordered by the usual ≤. An element is a minimum required success probability.
- Resource poset R = {0, 1, 3}, ordered by the usual ≤. An element is an available budget in the same units as cost.
- Implementation set I = {A, B}.
- exec(A) = 0.9, exec(B) = 0.8; eval(A) = 3, eval(B) = 1.

A requirement f and budget r are feasible exactly when an implementation i satisfies f ≤ exec(i) and eval(i) ≤ r. Thus the least feasible cost is 1 for f = 0 or 0.8, and 3 for f = 0.9. For instance, f = 0.9 with r = 1 is infeasible, while f = 0.8 with r = 1 is feasible.

## What this demonstrates

This simple mapping places task performance, resource budget and a finite implementation choice inside an existing formal structure. Merely writing a feasibility relation for them does not, by itself, constitute a new framework. Censi's formalism can accommodate a performance measure as functionality; it does not automatically tell us how to derive that measure from the physical dynamics or whether its value remains valid after a particular physical interaction.

The mapping summarizes each implementation by a scalar average success probability. It does not preserve individual input behavior, correlations with other outputs, timing or the details of how those costs arise. These properties can matter for a different context or task. The information loss is a consequence of **this choice of functionality**, not a proof that Censi's formalism cannot represent richer properties. A richer construction must specify its functionality order and valid interconnections, and then establish which guarantees actually follow.

## Check before extension

Censi's general model and composition results impose specific mathematical conditions beyond merely writing the tuple above. This example does not establish that any proposed richer behavioral functionality satisfies those conditions or that a least fixed-point construction applies to it. The next comparison is to select a concrete joint-behavior specification, define its order, and check it against the original definitions and relevant probabilistic refinement work.
