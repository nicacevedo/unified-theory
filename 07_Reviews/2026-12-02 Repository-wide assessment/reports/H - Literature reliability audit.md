# H — Literature-base reliability audit (2 Dec 2026)

Scope: all 50 files in `01_Literature/`, plus the four journal files and the manuscript reference list you named, in the research snapshot (branch `research/interface-continuation-20261130` at a7ce0db, which contains main up to 6c4780d). The repository was not modified. Lookup scripts and outputs are in `checks/H/` in this review folder (downloaded PDFs, extracted paper text and the raw arXiv XML were not committed). The per-note inventory (Task 1: authors, year, title, venue and DOI or arXiv ID as recorded, for all 50 notes) is in `checks/H/inventory.md`; the lookups are in `crossref_ok.txt` and `arxiv_ids.txt`.

Method:
- **arXiv records.** Every arXiv ID cited in those files (58) was queried through the export API.
- **DOIs.** Every DOI (78, after repairing four that contain parentheses) was resolved through the Crossref API, with doi.org or DataCite as fallback.
- **Claims.** For 20 attributed claims I compared the repository's statement with the primary text: arXiv LaTeX source for 13 papers, PDF text for Dobrynin–Stroujkova and Petkov, the Europe PMC full text for Wolpert et al. 2024, and arXiv metadata for Jaeger et al. and Mertens et al.
- **Equation numbers** were counted from LaTeX sources, so they are approximate (±1).

## 1. Verdict

**The bibliographic layer is highly reliable. I found no fabricated citation.**
- All 58 arXiv IDs exist, and 57 point to the paper the repository says they do. The 58th, 2611.00656, is an unrelated arXiv paper; the repository itself flags that the Petkov "2611.00656" is a Hexagon ID, not an arXiv ID.
- 77 of 78 DOIs resolve to the cited work. Titles, authors, years, volumes and article numbers match Crossref, apart from the minor items in §3.
- Every 2024–2026 item you listed exists, with correct authors, title and venue. That includes the post-cutoff ones: Dobrynin–Stroujkova arXiv:2611.20248, Chen–Limmer 2608.23764, Hasegawa 2610.26617, Gorle–Weissman 2610.27737v2, Raux–Maier–Seifert 2608.03619v2, Mertens et al. 2603.29550, Liang et al. PRX 16 041026, Fiderer et al. PRX 16 041004 (10.1103/7nds-tjr8, online 5 Oct 2026), and Petkov on Hexagon.

**Attributed claims are accurate in every case I checked (20 of 20).** That includes the specific equations and the quoted wording.

**Reading-depth labels are honest and conservative.** Notes routinely separate "read in full", "abstract only" and "not checked", and they flag recollection-based metadata. In the cases I could check, that recollection turned out to be correct (Roldán–Parrondo PRE 85 031129; Inubushi–Yoshimura 10199).

**Novelty language is mostly well hedged.** The weak points are breadth of coverage (§4) and a few reading claims that cannot be checked (§3), not fabrication.

## 2. Verification table

E = exists; M = metadata correct; C = attributed claim checked against the primary text (— = not checked).

| Citation | E | M | C | Notes |
|---|---|---|---|---|
| Dobrynin & Stroujkova, arXiv:2611.20248v1 (15 Nov 2026) | Y | Y | Y | S11 ("Limitations") says: at η=1 "whether [the cap] can be removed… and whether the two-state quadratic bound survives without it, remain open questions". It also says the η<1 power bound holds without a cap, and that timestamps or reset pulses are excluded. A passage after S9.7 says multistage chains "can distribute the affinity over several smaller steps". All of this matches the repository's account. |
| Chen & Limmer, arXiv:2608.23764v1 | Y | Y | partial | Title, authors and date are correct. Pinsker and modified log-Sobolev appear in Supplement §I, as the note says. |
| Hasegawa, arXiv:2610.26617v1 (19 Oct 2026) | Y | Y | Y | Minimax risk via Le Cam's two-point method, with dynamical-activity lower bounds for classification. |
| Gorle & Weissman, arXiv:2610.27737v2 | Y | Y | Y | Closed form c(λ)=ν/(λ+2ν)[ψ(1+λ/4ν)+γ_E+2 log 2] confirmed. With r=2ν and f=λ, the repository's expansion ln2−c = (f/r)(ln2−π²/24)+O(f²) is correct (checked by hand). |
| Raux, Maier & Seifert, arXiv:2608.03619v2 | Y | Y | — | |
| Mertens, Quatmann & Katoen, arXiv:2603.29550v1 | Y | Y | Y | "Extended version of [49], which appeared at CONCUR 2025" is confirmed (arXiv:2506.08525). |
| Liang, De Los Rios & Busiello, PRX 16 041026 (DOI 10.1103/g875-ldn5) | Y | Y | partial | The conformal EFM decomposition used to bound affinities is present. The Sec. IV.1 equation numbers were not confirmed. |
| Fiderer, Barth, Smith & Briegel, PRX 16 041004 | Y | Y | — | The repository claims only an abstract-level reading. |
| Petkov, Hexagon 2611.00656v1 (19 Nov 2026) | Y | Y | Y | Theorem 1 limit m/log(1/r) → 2/log((1−η)/η) confirmed. Hexagon labels the paper "a mix of human-written and AI-generated text". Not refereed. |
| Dehghani & Caterina 2024, J. Phys. Complexity 5 035005 | Y | Y | — | The note gives no volume or article number. |
| Liu & Gu, Commun. Phys. 8 62 (2025) | Y | Y | — | |
| Van Vu, Vo & Saito, PRR 6 013273 (2024) | Y | Y | — | |
| Wolpert et al. 2024, PNAS 121 e2321112121 | Y | partial | Y | Listed as "Wolpert and collaborators". The full text does call energy-versus-CS-resource scaling a "future research program" and communication costs "another important open issue". |
| Pietzonka & Coghi, PRE 109 064128 | Y | Y | — | |
| Hülser et al., Nanophotonics 12(5) 937 | Y | Y | — | Online 2022, volume 2023. Correct. |
| Jaeger, Noheda & van der Wiel, Nat. Commun. 14 4911 | Y | Y | Y | The "fluent computing", bottom-up formalization claim matches the abstract. |
| Ohga, Ito & Kolchinsky, PRL 131 077101 | Y | Y | — | The companion paper Kolchinsky, Ohga & Ito, PRR 6 013082, also verified. |
| Yadav & Wolpert, PRR 7 043324 (2025); Tasnim, Freitas & Wolpert, PRE 110 034101 | Y | Y | — | The research map gives no authors for the second. |
| **Dechant 2022**, JPA 55 094001; arXiv:2110.01141 | Y | Y | Y | Section "Minimum entropy production at fixed activity" (Sec. V): q=χ*/χ, then σ*=2χ* artanh(χ*/χ) (≈Eqs. 41–42 by my count). The optimal forces A* = φ(j)−φ(i)+2artanh(χ*/χ)(ψ(j)−ψ(i)) are potential-derived, i.e. a detailed-balance realization, as claimed. |
| **Bo, Del Giudice & Celani 2015**, JSTAT P01014 | Y | Y | Y | Eq. 6, ⟨S_n⟩−⟨S^Y_n⟩ ≥ ⟨I_n⟩ ≥ 0, matches. So do the definitions in Eqs. 1–5 and the verbatim quote "extend obviously to continuous-time". |
| **Mancini, Marsili & Walczak 2015**, JSP 162 1088 | Y | Y | Y | σ̂=(1−s)u log(1/s)/[λ(1+s+2u)]; τ_c=(1+√5)/4 and (1+√3)/2; "optimal solution always is in the γ*≥1 limit". All verbatim. |
| **Horowitz & Esposito 2014**, PRX 4 031015 | Y | Y | Y | §II Eqs. 4–7 (resolved entropy balance) and §III Eq. 11 (split second law, Ṡ^Y_i = d_tS^Y + Ṡ^Y_r − İ^Y ≥ 0) are as cited. |
| **Barato, Hartich & Seifert 2014**, NJP 16 103024 (arXiv:1405.7241) | Y | Y | Y | Eq. 7 is l_y ≤ σ_y ≤ σ. Eqs. 22–23 have the Jeffreys form Σ(P^{c2}−P^{c1})ln(P^{c2}/P^{c1}). Both as cited. |
| **Becker, Mugler & ten Wolde 2015**, PRL 115 258103 | Y | Y | Y | SI no-feedback Markov step, Eq. S6 r_xs, and μ_ti=(2λ/ϑ²+λ²)^{1/2}. All verbatim. |
| **Strasberg et al. 2017**, PRX 7 021003 | Y | Y | Y | Poisson section: effective generator L0+γ(J_S−1), and Σ̇/γ ≥ D[J_Sρ‖ρ] + I_{S:U} ≥ 0, as claimed. The label "Eq. 107" was not confirmed. |
| About 30 older notes and journal items (Still 2012, Lang, Sartori, Lan, Govern, Tjalma, Hartich, Barato–Seifert, Kawai, Sagawa–Ueda, Ganguli, Dambre, Horsman, Freitas, Wolpert–Kolchinsky, Monte–Said, Chatterjee, Wilson, Leighton–Rivest, Hellman–Cover 1970, Tsetlin, …) | Y | Y | — | All confirmed against Crossref or arXiv. |
| Historical-audit sample of 18 (Conant–Ashby, Shannon 1941, Willems, Schnakenberg, Blackwell, Heller, Gilbert, DeGroot, Carlyle–Paz, Kesidis–Walrand, Keyes–Landauer, Landauer 1987, …) | Y | Y | — | 18 of 18 match: volumes, pages and years correct. |
| Benvenuti & Farina 2004, IEEE TAC 49 651–664 | Y | **N (DOI)** | — | The cited DOI 10.1109/TAC.2004.827753 returns 404. The correct DOI is 10.1109/TAC.2004.826715. |
| Haramaty, Lee & Viola, CCC 2017 | Y | Y | — | The DOI is registered with DataCite, not Crossref, and resolves. |

## 3. Errors, unverifiable items and caveats

**Verified wrong (all minor):**
1. **Benvenuti & Farina DOI is wrong** (Historical audit §3). It returns 404; the correct DOI is 10.1109/TAC.2004.826715.
2. **Das, Iyengar & Rao 2017, PRE 95 062410.** The published version lists the authors as Das, **Rao, Iyengar**, with the title "*Universal* lower bound on the free-energy cost…". The note uses the arXiv author order and title. It does say the journal reference was taken from arXiv.
3. **Censi is dated inconsistently**: 2015 in the research map and originality audit, 2016 in the manuscript and the note. The note explains this as v7 (2016) of a 2015 preprint. The paper has no journal version.
4. **Incomplete entries.** The manuscript cites "Energy consumption and cooperation for optimal sensing (2020)" with no authors (Ngampruetikorn, Schwab & Stephens, Nat. Commun. 11 975). The Wolpert et al. 2024 note says "and collaborators". The "2024 channel EP" link has no authors.
5. **Horsman et al. 2014.** Crossref now lists the first author as Dominic Horsman, while the note has Clare Horsman (the published byline). This is a later name change, not an error, but a final bibliography should follow current practice.

**No fabricated or mis-attributed items were found.**

**Could not verify:**
- **The Hellman & Cover 1970 "Comments on Automata in Random Media" record.** Both Math-Net.ru URL forms the repository cites return "page does not exist". It may be a site or bot problem rather than a bad ID; I did not establish which.
  - The Stanford "paper17.pdf" exists and has 8 pages, consistent with pp. 107–114.
  - That PDF, and the Hellman–Cover *Learning with Finite Memory* PDF, are image-only scans with no text layer. The repository's claims to have read specific scan pages (pp. 769–770, 773; pp. 107, 113–114; "§5 expressly leaves… open") therefore cannot be checked from text. The earlier originality audit admits the theorem numbering was "cross-checked against Petkov Appendix A".
- **Tsuji et al. 1973.** Crossref lists only "H Tsuji", so the four-author list is unconfirmed.
- **Equation labels.** Strasberg "Eq. 107" and Liang "Eqs. 14–20" were not confirmed, although the content was.
- **Claims not checked at all:** the 2026 items marked "—" in the table, and most claims in the 30 older notes.

**Structural caveat: one discovery path dominates the finite-memory search.**
- The ten-paper follow-up's antecedent set is exactly Petkov's 10-item bibliography: Hellman–Cover 1970 and 1971, Cover 1969, Hellman 1972, Berg–Ordentlich–Shayevitz, Khasminskii–Zeitouni, Nair–Ordentlich–Weissman, Monte–Said, Chatterjee–Guryev–Hu and Wilson.
- So the finite-memory prior-art search came mainly from citation-chasing one unrefereed, partly AI-written preprint on a new platform. Citation-chasing is legitimate, but it means the coverage of that literature is narrower than the prose suggests.
- Petkov's own wording closely resembles the repository's style. Whether the two share an origin could not be established and should be checked.

**Mild overstatements:**
- **The originality audit calls RO1–RO3 proofs of "two open questions explicitly identified".** The open questions do exist, verbatim. But the proofs are unreviewed author results, and the paper raises the questions only as limitations of a v1 preprint posted 17 days ago. The repository does say to "verify against the latest version and request expert review"; that caveat should stay attached wherever the claim is repeated.
- **"Search included … theses, author repositories, mathematical and information-theory literature, economic … models"** reads as broader than the documented evidence supports. The economics and automata items trace to one bibliography (above).

## 4. Coverage gaps

The notes are deep but narrow. They concentrate on biochemical sensing and information thermodynamics (ten Wolde, Seifert, Walczak, Mora groups), plus recent correlation-asymmetry and activity bounds. Literature bearing directly on a "unified theory of physical computation" or on the project's predictive tasks is absent or present only as a one-line lead:

- **Stochastic thermodynamics of computation proper.**
  - Wolpert's 2019 review (J. Phys. A 52 193001) appears only in the original ChatGPT plan.
  - Kolchinsky–Wolpert mismatch cost (2017 onward) appears only second-hand, inside the Wolpert & Kolchinsky 2020 note.
  - Parrondo–Horowitz–Sagawa, *Thermodynamics of information*, Nat. Phys. 11 131 (2015): **0 mentions**.
  - Kempes et al. 2017 (Phil. Trans. A 375 20160343): 0 mentions.
  - Ito–Sagawa 2015 (Nat. Commun. 6 7498): 0 mentions.
  - Boyd–Mandal–Crutchfield appear for modularity and requisite variety, but the information-ratchet papers (NJP 18 023049, 2016 and sequels) are not engaged.
  - Seifert's 2012 review and Bennett appear only as historical "L/R" bibliography rows.
- **Predictive information under resource constraints**, the closest conceptual neighbour of candidates B and C:
  - Bialek–Nemenman–Tishby 2001, Creutzig–Globerson–Tishby 2009 (past–future information bottleneck), Palmer et al. 2015 PNAS and Sachdeva–Mora–Walczak–Palmer (information bottleneck under resource constraints): **0 mentions each**.
  - Marzen–Crutchfield: listed only as "abstract/record leads".
  - **Still 2020, "Thermodynamic cost and benefit of memory", PRL 124 050601: 0 mentions.** This is a direct antecedent of the dissipation–prediction–memory trade-off.
  - Tishby's information bottleneck and rate–distortion appear only as "L" rows.
- **Thermodynamic-uncertainty and speed-limit core.** Barato–Seifert's TUR (2015) and Gingrich et al. (2016) are mentioned only in passing, and Sivak–Crooks thermodynamic length once, although activity and precision bounds are central to several theorems.
- **Physical computing practice.**
  - Neuromorphic computing: 0 literature notes.
  - Physical reservoir computing review (Tanaka et al. 2019): 1 passing mention.
  - Thermodynamic computing hardware (Conte et al. 2019; Coles, Aifer et al. 2023–25): none.
  - Neural energy efficiency (Laughlin; Levy–Baxter; Attwell–Laughlin): none.
  - Unconventional computing (Stepney, Adamatzky): one mention.
  - The AGENTS.md mandate to account for encoding, readout and interface costs has no hardware-energetics literature behind it beyond one TI datasheet and one sample-and-hold paper.
- **Depth.** Most of the roughly 45 paper notes record partial reading (supplements and proofs unread), and several are abstract-level. The notes say so openly, so this is a scope limit, not a reliability problem. Even so, "prior art cleared" rests on targeted searches of about 8–15 queries per question.

**Are the novelty dispositions justified?** Mostly yes. The originality audit declines first-in-literature claims and concedes Dechant, Hellman–Cover, Leighton–Rivest, Strasberg and Dobrynin–Stroujkova as prior art. It also limits each candidate to a narrow coefficient or regime. That is appropriately cautious. The risk is in the gaps above: the information-bottleneck, predictive-rate–distortion and Still-2020 lines could already cover parts of candidates C and B (the task-dependent predictive frontier and the memory–prediction cost) and have not been checked at all.

## 5. Recommendations

1. **Fix the small metadata errors:** the Benvenuti–Farina DOI, the Das et al. author order and title, Censi's year, and the missing authors (Ngampruetikorn et al.; Tasnim et al.; the full Wolpert et al. 2024 list).
2. **Do a targeted gap read before any submission.** Priority order:
   - Still 2020 PRL;
   - Creutzig et al. 2009 and Sachdeva et al. (information bottleneck);
   - Marzen–Crutchfield predictive rate–distortion;
   - Parrondo–Horowitz–Sagawa 2015;
   - Wolpert 2019 review and Kolchinsky–Wolpert mismatch cost;
   - Boyd–Mandal–Crutchfield ratchets;
   - Ito–Sagawa 2015.
   For each, compare at theorem level with candidates B and C.
3. **Broaden the finite-memory search beyond Petkov's bibliography.** Examples: forward citations of Hellman–Cover, Leighton–Rivest and Monte–Said; finite-state filtering and quantization (Yüksel); learning-automata surveys. Have a human confirm the scanned-page readings of Hellman–Cover 1970 and the "Comments" paper.
4. **Treat Petkov (Hexagon, partly AI-written, unrefereed) and Dobrynin–Stroujkova v1 as volatile.** Recheck them for new versions before claiming to have "solved their open questions", and do not let either anchor a novelty claim.
5. **Expand the manuscript reference list.** It is currently ten "selected" items and omits the load-bearing sources the notes depend on: Still et al. 2012, Barato–Hartich–Seifert 2014, Bo et al. 2015, Mancini et al. 2015, Becker et al. 2015, Strasberg et al. 2017, Dobrynin–Stroujkova and Gorle–Weissman. It should match the claim-to-source map in the originality audit.
6. **For a broader-scope paper, add the missing hardware literature:** physical computing, neuromorphic and thermodynamic computing, with interface energetics. It is needed for any statement that compares substrates.
