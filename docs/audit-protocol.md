# Audit protocol (draft, to be frozen before data collection)

1. **Sampling:** fix GitHub and Hugging Face search queries and the search date; take a random sample of about 60 eligible repositories.
2. **Inclusion:** public, Python, computes WER or CER, linked to a paper, model card or reported result. Forks and tutorials copied verbatim are excluded.
3. **Freeze:** record commit hashes.
4. **Review:** run the conformance cases where the scoring function can be isolated; read the code for every failure.
5. **Protocol:** use what the authors declare. Where nothing is declared, report "undeclared", not "wrong".
6. **Second reviewer:** an independent ASR practitioner re-reviews all positives and a sample of negatives; report agreement.
7. **Impact:** recompute WER/CER only where predictions and references are available.
8. **Disclosure:** contact authors before publication; publish aggregates, and name repositories only with care.
