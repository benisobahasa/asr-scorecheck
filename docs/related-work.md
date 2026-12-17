# Related work

| Work | What it covers | What this project adds |
|---|---|---|
| [Grusky, Rogue Scores, ACL 2023](https://aclanthology.org/2023.acl-long.107.pdf) | Audit of ROUGE software and reporting | The analogous question for ASR scoring code |
| [Manohar et al., EMNLP 2024](https://arxiv.org/abs/2409.02449) | How ASR normalisers distort Indic scripts | Executable checks on project-level code |
| [MLReproMutate](https://github.com/ilyuka/MLReproMutate) | Mutation testing of seeds, dependencies, splits, cross-validation | Correctness of WER/CER scoring |
| [MeetEval](https://arxiv.org/pdf/2307.11394), [asr_eval](https://arxiv.org/pdf/2601.20992), JiWER | Computing and improving ASR metrics | Checking that project code uses them as declared |
| [asr-tier-audit](https://github.com/vahit19/asr-tier-audit) | How normaliser choice changes accuracy claims | Conformance tests across codebases |

To our knowledge (limited web search, not a systematic review) there is no systematic audit of ASR research scoring code with a reusable conformance kit.
