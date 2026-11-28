# Device example: TLV3691 comparator

**Source:** Texas Instruments, [TLV3691 datasheet, revision A](https://www.ti.com/lit/ds/symlink/tlv3691.pdf), dated November 2015, §§6.5–6.6 and 7.4.2. This source is used only to examine assumptions in an illustrative theoretical readout; it is not a device recommendation or evidence of the performance of a built circuit.

At 25 °C, the datasheet lists quiescent current per channel of 75 nA typical and 150 nA maximum. It lists input offset of ±3 mV typical and ±15 mV maximum, internal hysteresis of 17 mV typical, and input-bias current of 30 pA typical under the table's conditions. The supply range is 0.9–6.5 V. For example, the listed typical high-to-low and low-to-high propagation delays are 24 μs at 6.5 V supply, 100 mV input overdrive and 15 pF load; other supplies and overdrives differ. Consult §§6.5–6.6 for complete test conditions, temperature ranges and limits.

These numbers do not specify a continuously powered comparator's complete energy under arbitrary input and output loading. Typical values are not guaranteed minima; output switching, reference generation, sensor loading and actual threshold behavior require additional modeling. The hysteresis makes the real output history-dependent, so it cannot in general be replaced by a memoryless ideal zero-threshold sign operation.
