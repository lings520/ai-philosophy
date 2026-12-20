# AI Philosophy

Research on intelligence, technological autonomy and the conditions under which a machine society could sustain itself.

## The Civilisation Reconstruction Test

**If human labour stopped tomorrow, what could an AI system keep running, what could it replace, and what could it rebuild?**

Two factories might deliver identical output for years. One draws on a warehouse of spares. The other can make its own replacements. The Civilisation Reconstruction Test asks what happens when the warehouse is empty.

[Read the paper on GitHub](papers/civilisation-reconstruction-test/README.md) · [PDF](papers/civilisation-reconstruction-test/Civilisation_Reconstruction_Test.pdf) · [Editable manuscript](papers/civilisation-reconstruction-test/Civilisation_Reconstruction_Test.docx) · [Python example](papers/civilisation-reconstruction-test/CRT_Replication.py)

The paper proposes a **minimum civilisational seed**, the lowest-cost starting bundle that lets a system meet a specified reliability target. It separates the decisions an agent makes from the infrastructure it inherits and discusses what the resulting measurements could tell us about AGI and ASI.

**Research status** — Working paper, 20 December 2026. The numerical example compares three fixed policies in an abstract model. The proposed human and AI evaluations remain open research questions. The manuscript and code were developed with generative AI assistance and have not been peer reviewed.

## Reproduce the example

From the repository root, run the following command with Python 3.9 or later. The script uses the standard library and requires no downloads.

```sh
python3 papers/civilisation-reconstruction-test/CRT_Replication.py
```

The output gives the nine rows of Table 2 as exact fractions, followed by the trial counts in Section 8. For eight independent periods, six spare parts cover 247 of 256 histories, yet that strategy fails every fresh-production audit. The immediate production strategy passes both tests at a cost of seven units.

## Open questions

- How much of a system’s measured competence comes from its starting equipment?
- Which tests distinguish rediscovery from recall?
- When does a comparison between an AI system and a human team support a claim about general intelligence?

Suggestions, counterexamples and replications are welcome through GitHub Issues.
