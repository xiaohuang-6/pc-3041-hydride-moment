# PC-3041. A pressure-matched test of the low-frequency explanation

How much can extra coupling below 20 THz accomplish if the high-frequency channel stays within the hydrogen moments reported for LaH10 at 250 GPa? In the linearized, Fermi-surface-restricted Eliashberg equations, a total coupling budget of 4 and those moment bounds give a sharp isotropic ceiling between 421 and 423 K, even allowing zero Coulomb repulsion. Reaching 473 K under the same **average** budgets requires some Fermi-surface patch to exceed the corresponding mean finite-frequency kernel by more than 20.9%. The threshold is sharp to 0.1 percentage point over the stated spectral class.

This is a conditional exclusion and a quantification of the anisotropy alternative. It does not identify the actual hydrogen site or band in Li2MgH16. The source data for 300 GPa and 250 GPa must be distinguished.

Read [proof.md](proof.md) for the comparison with binary clathrates, sharpness construction and hypotheses. Run **python3 verify.py** with Python 3.9 or newer, standard library only, assertions enabled. Each check uses exact fractions for the certificate, including an infinite-frequency tail bound. See [log.md](log.md) for the source and method audit.

## Reproduction and provenance

Run `sh verify.sh` in this directory. The recorded output is in [check_output.txt](check_output.txt). The derivation is in [proof.md](proof.md) and the research summary in [log.md](log.md).

[Timestamped research trajectory](trace/events.jsonl) includes the recoverable research tool calls, their outputs and final verification. Each row is one pair. Timestamps are in UTC. Some earlier batch commands cover several problems. Earlier screening results need not be part of the proof. Event names beginning with C refer to Codex, A to Antigravity. The last row records a fresh run of the packaged check. Failed attempts are retained where logged. The source harness may have truncated output. External works may be represented by their locators. Private conversation, internal reasoning, unrelated operations, local identifiers and access details are excluded or redacted. Historical commands depend on session state and should not be executed.

Original text and data are offered under CC BY 4.0 and original code under Apache-2.0. External sources remain subject to their own terms.
