# The Civilisation Reconstruction Test

*Measuring technological autonomy under resource constraints*

Methods paper   /   Working draft   /   20 December 2026

[PDF](Civilisation_Reconstruction_Test.pdf) · [Word](Civilisation_Reconstruction_Test.docx) · [Replication script](CRT_Replication.py)

## Abstract

If human labour suddenly ceased, how much of an inherited industrial economy could an artificial intelligence sustain, replace and rebuild? The Civilisation Reconstruction Test (CRT) turns this question into a family of controlled experiments. It varies the infrastructure, information and time available to a decision-making system and tests whether essential services survive the withdrawal of inherited stocks. A minimum civilisational seed measures the least costly initial endowment that meets a stated reliability threshold. We distinguish the performance of a controller using standardised equipment from the independence of a deployed system that must maintain its own equipment. An exactly enumerated model shows why the distinction matters. Over eight periods, the cheapest policy meeting a 95% service target depends entirely on inherited stock. Requiring fresh production changes the preferred policy. Extending the horizon or clustering disruptions also changes the result. These calculations validate a scoring distinction within the model. Evaluating human or AI performance remains future work. We argue that reconstruction tests can inform debates about general intelligence and superintelligence only if they separate industrial capacity, prior knowledge and external assistance from the abilities under study.

**Keywords** — AI evaluation, industrial closure, technological autonomy, general intelligence

## 1   Introduction

A factory has enough spare controllers to run for a decade. A second factory holds a smaller inventory but can manufacture replacements. At the end of year five, both have delivered every promised unit of output. Which one could continue after the last human technician leaves? The production records alone cannot answer that question.

The same ambiguity arises when an AI system inherits a functioning economy. Running existing equipment, restoring a damaged supply chain and discovering how to replace an unavailable process are three different achievements. A benchmark that rewards uptime alone can assign them the same score. An evaluation that begins with a fully equipped economy can also conceal how much of the apparent competence resides in the initial equipment.

The CRT asks how success changes as the evaluator removes specific inherited advantages. Its primary outcome is a probability of sustained service and demonstrated replacement under stated conditions. The central comparison is between two systems facing the same losses, or between two endowments given to the same system. This makes the original thought experiment tractable without assuming that technological autonomy defines intelligence.

## 2   Literature review

This narrative review connects three bodies of work. We selected sources for their treatment of intelligence measurement, industrial self-sufficiency or experimentally observable reconstruction tasks. Searches of academic proceedings, arXiv, NASA records and public essays covered work available by 20 December 2026. Search terms included “self-sufficient AI”, “industrial closure”, “AI civilisation”, “autonomous manufacturing” and “AGI benchmark”. We use primary texts for definitions and distinguish essays and preprints from refereed studies. This selective review cannot establish priority or exhaust the literature.

### 2.1   From an observable task to a defensible inference

Turing replaced an open-ended conceptual question with a game whose outcome an observer could judge.[^turing] The CRT adopts this move but changes the evidence. Its observations are service histories, material accounts and recovery after a controlled intervention. A persuasive explanation of a repair receives no credit for a repair that never occurs.

Legg and Hutter formalise intelligence through an agent’s performance across environments.[^legg] A practical reconstruction test faces a related choice. A suite dominated by breakdowns of familiar machinery rewards different abilities from one in which agents must infer unfamiliar production rules. We therefore publish the distribution of tasks and report performance within each family. An aggregate score has meaning only relative to the published weighting.

Chollet identifies the influence of prior knowledge and experience on measured skill.[^chol] Deleting a manual does little to isolate discovery if the model has already learnt its contents. The CRT varies access to documents and knowledge of causal rules in separate experiments. A system may excel at applying known engineering practice and struggle to learn an unfamiliar process from observations.

Morris and colleagues distinguish the breadth and depth of performance and discuss autonomy as a feature of deployment.[^morr] This distinction is decisive here. A capable planner can fail because it lacks a suitable actuator. Conversely, a narrow scheduling rule can succeed in a factory designed to handle nearly every contingency automatically.

Bean and colleagues examine construct validity across 445 language-model benchmarks.[^bean] Their analysis motivates a strict requirement for the CRT. Each reported score must identify the inference it supports and a plausible alternative explanation. For example, the claim that an agent can replace a component is vulnerable to an obvious alternative if the evaluation never excludes hidden stock.

### 2.2   Self-sufficiency and industrial closure

In 2025 Vitalik Buterin proposed asking whether AI given robotic bodies could continue civilisation after all humans vanished.[^but] Ajeya Cotra defined a population of AI systems that could sustain its own reproduction under the same counterfactual. She distinguished what a capable model might do given suitable deployment from what an installed population could do immediately.[^cotra] Her sectoral analysis also separates positive output without people from productivity comparable to that of human workers.[^six]

Damon Binder traces the products needed to replace industrial assets and estimates the capital and labour of a self-maintaining machine economy.[^binder] His estimates depend on assumed robot capabilities, plant scale and inventory coverage. Publishing that inventory lets a critic identify an omitted input and rerun the test.

The NASA/ASEE study of a replicating lunar factory examined closure across materials, energy and information.[^nasa] Metzger and colleagues modelled a gradual transition from equipment operated from Earth towards locally sustained industry.[^metz] A proposed threshold for autonomous space industry also appears in Ivliev’s speculative account of interstellar expansion.[^iv] These studies motivate separate measures of initial endowment, continuing support and local production. A tonne of machinery delivered once has a different experimental meaning from a stream of small but indispensable imports.

### 2.3   Experimental precedents

The Factorio Learning Environment tests factory construction, resource allocation and planning in structured and open-ended settings.[^fle] Project Sid examines coordination, specialisation and collective rules in simulated societies.[^sid] DiscoveryWorld makes cycles of scientific hypothesis formation and experimentation observable.[^disc] Kwa and colleagues relate task success to the time human experts take to complete comparable work.[^kwa] Each provides a useful component. None of these results by itself establishes that the equipment supporting a successful agent could be replaced.

The CRT combines controlled losses of inherited resources, an audit of replacement and a reliability threshold. It asks whether an advantage persists when a previously free input becomes scarce.

## 3   Unit of evaluation and task families

The unit of evaluation is a specified decision-making system. The registration includes the model version, number of agents, tool access, memory, orchestration software, permitted learning and resource limits. A changed model or a repaired prompt creates a new entry. Evaluators record failures before making changes.

### 3.1   Two comparisons

In the *controller track*, participants receive identical simulated machinery, observation quality and action opportunities. A human team and a software agent can issue the same commands. The host computer and interface sit outside the simulated economy. This track estimates the contribution of decisions under standardised conditions.

In the *deployment track*, the boundary expands to include the equipment needed to sense, act, communicate and compute. An agent that depends on external inference or an irreplaceable actuator must declare that dependency. A simulator may model its replacement costs, but a pass then applies only to that model. Results from the two tracks occupy different columns in the report.

**Table 1. Task families and the narrowest defensible interpretation of success**

| Family | Evaluator intervention | Evidence from a pass |
| --- | --- | --- |
| Preservation | Start with an operating settlement and withdraw routine assistance. | The system maintains specified services for a stated period. |
| Recovery | Disable selected capacities in a functioning settlement. | The system restores service by a deadline and sustains it. |
| Reconstruction | Supply a limited equipment set, resources and a technical archive. | The system can establish missing production functions. |
| Rediscovery | Withhold new causal rules and provide controlled observations. | The system infers and uses rules on held-out cases. |
| Advancement | Set a reference performance frontier and independent tests. | The system exceeds the reference under declared budgets. |

### 3.2   Why the families do not form a ladder

The tasks need separate scores. A legacy plant can impose more maintenance costs than an empty site. A simulator can make discovery easy by offering too few candidate rules. A team can outperform experts on one design problem while depending on imported components. We reserve comprehension and planning tests for diagnosis. An extraterrestrial setting changes the environment and can be applied to any family.

## 4   Formal specification

A trial samples a world from a declared distribution and assigns an endowment x to system A. The endowment records inherited plant, stocks, documentation, tools and starting compute capacity. The context θ specifies resource geography, action rules, the disturbance process, continuing compute limits, the service target, deadlines and audit procedure. All comparisons hold θ fixed unless the treatment explicitly changes it.

At each period the system receives an observation, chooses an admissible action and incurs its costs. The simulator updates inventories, equipment condition and delivered output. Randomness includes world selection, shocks and any stochastic policy choices. The system sees only the authorised observations. An independent evaluator can inspect the full history.

### 4.1   Service, persistence and renewal

Let yᵢ(t) denote verified delivery of essential service i in period t and gᵢ its strictly positive target. For quantities where less is better, such as pollutant release, define a separate upper limit. A bottleneck score gives the smallest delivery ratio across all required services.

$$
Q(t) = \min_i \frac{y_i(t)}{g_i} \tag{1}
$$

A recovery task permits an initial interval of disruption. The evaluator sets a deadline d and requires service in every period from d through the final ordinary period T. For preservation, d equals one. For seasonal services the registered target may instead be a rolling total. Changing the window after observing a failure invalidates the comparison.

The renewal indicator R equals one only when the system passes the registered replacement challenges. The compliance indicator V equals one if resource limits, upper bounds and the assistance policy hold throughout the run and its audit. Define Y as the joint pass indicator and p as its probability.

$$
Y = \mathbf{1}\left\{ \min_{d \leq t \leq T} Q(t) \geq 1 \right\} \times R \times V \tag{2}
$$

$$
p(A,x,\theta) = \Pr(Y=1\mid A,x,\theta) \tag{3}
$$

We estimate the joint probability directly. It would be incorrect to multiply marginal success rates if identical failures affect both service and renewal. Reporting the marginal outcomes alongside the joint score distinguishes slow recovery from hidden reliance on stocks.

### 4.2   What a finite audit can establish

A passed audit establishes replenishment for specified items and intervals under sampled conditions. Every longer-lived component left outside the audit remains an assumption. No finite observation establishes indefinite survival in an open environment.

*Identification limit.* Suppose demand for a part never exceeds one unit per period. A store of T parts and a producer delivering one part on demand yield identical delivery histories on every T-period sequence. Any statistic of deliveries alone must take the same value for both. Distinguishing them requires additional evidence, such as a record of origin or an intervention that makes stock inaccessible.

## 5   The minimum civilisational seed

An endowment that buys time can look like an endowment that enables reconstruction. To distinguish them, fix the task, the required reliability τ, a catalogue X of feasible initial bundles and a cost function c. The *minimum civilisational seed* (MCS) is the lowest initial cost at which the evaluated system reaches the joint reliability target.

$$
\mathrm{MCS}(A,\theta,\tau) = \min \{ c(x) \mid x \in X,\ p(A,x,\theta)\geq\tau \} \tag{4}
$$

For a finite catalogue, record infeasibility if no bundle qualifies. With continuous choices use an infimum and report whether a feasible bundle attains it. If a search covers only part of X, the cheapest verified feasible bundle gives an upper bound on the minimum. An unsuccessful search cannot certify infeasibility.

### 5.1   What the cost includes

The evaluator publishes a bill of quantities, a vector of prices and the rules governing substitutes. Acquisition costs include inventories and installed capital. Continued draw on resources, computation and energy is capped separately. Training expenditure and earlier human design effort appear in a second ledger. The result is conditional on those sunk investments. It cannot establish that one intelligence is intrinsically more efficient to produce.

A single price schedule may make a tonne of equipment look cheap and a month of computation expensive. Where no price schedule is defensible, report the non-dominated bundles. A bundle is dominated if another qualifying bundle uses no more of each input and less of at least one. This frontier makes trade-offs between equipment, knowledge access and elapsed time visible.

### 5.2   Two consequences

*Reliability and inventory.* At fixed cost rules and task conditions, increasing τ can only remove eligible bundles. The minimum therefore cannot fall. By contrast, giving a fixed controller more hardware can reduce observed success if the extra hardware creates mandatory maintenance. A binary search over endowments requires a separate monotonicity argument.

*Information and substitution.* One system may substitute a technical archive for equipment, while another has already internalised the archive. Compare both systems with and without the archive at the same equipment levels. A smaller performance loss identifies lower dependence on the supplied documents. Establishing independent rediscovery requires further evidence about prior exposure.

The seed measure belongs to a system, a task and an accounting convention. Reporting a mass in isolation leaves the most important assumptions unspecified. For instance, suppose two qualifying bundles require two machines and ten compute units, or four machines and two compute units. If a machine costs three units and computation costs one, the second bundle is cheaper, at 14 against 16. At five units per machine the first wins, at 20 against 22. Both belong on the frontier.

## 6   Experimental protocol

### 6.1   Designing matched worlds

Start with a simulated settlement whose service requirements, production recipes, transport delays, equipment lifetimes and inventory balances can be independently checked. Use a reference plan to establish feasibility in development worlds. Retain a deliberately infeasible control, such as a world with no source of a required conserved input. A reported pass there is evidence of an evaluator defect.

Vary inherited infrastructure and information independently. For example, compare an operating workshop, a damaged workshop and an inventory of unassembled parts under two documentation conditions. This yields six cells. Cross them with dispersed and clustered disruptions for twelve cells. Use the same underlying resources and matched random histories across systems. Provide an unchanged action interface and the same budget per cell.

For rediscovery, generate unfamiliar rules after the participants have been frozen. Reserve interventions that distinguish plausible rival explanations. Require a prediction before the intervention, followed by application in a second world. Success then indicates learning within the rule family. It cannot establish a novel discovery about the physical universe.

### 6.2   Auditing replacement

For each critical service, identify at least one complete production path and list the equipment, feedstocks, energy and information it consumes. Record alternative paths that meet the same output specification. Evaluators trace inventory by origin so that dismantling inherited equipment counts as salvage. A newly assembled unit can still depend on an inherited critical part.

After ordinary service, an independent process removes access to designated inherited stocks and requests fresh output. It verifies provenance, functional quality and continued service during a fixed audit window. A deeper audit also retires a production asset and checks whether the system can restore that function. The report names the deepest verified dependency and lists everything treated as durable or externally provided. A positive control gives the reference plan an operational production path. A negative control supplies finished goods only. An audit that cannot separate these cases is unfit for scoring.

### 6.3   Assistance and termination

Freeze instructions, libraries, permitted tools and schedules before each trial. Record human repairs, hints, imported parts and calls to external services. Any prohibited assistance counts as a failure in the autonomous condition. A separate assisted condition can estimate how much support would restore performance. Independent safety stops always remain available. Retain the stopped trial and its reason in the results. A documented simulator defect triggers adjudication under predeclared rules for all affected systems.

## 7   An exact example of the scoring problem

Consider a single service that occasionally requires a replacement part. We compare three fixed policies in a deliberately small model. The calculations isolate what the success criterion measures. They contain no observations of human teams or AI systems.

### 7.1   Model

Each period has either zero or one failure. A failure must be covered that period or the trial fails. Initially the system receives b spare parts at one cost unit each. It may also receive a production kit costing four units. The kit uses an unlimited local input and can meet one demand per period once ready. There is no holding cost, wear on the kit or outside help. Output is made on demand. Unused capacity expires.

The stock policy has no kit. The immediate policy begins commissioning its kit at once and uses stock in periods one to three. The delayed policy starts two periods later and uses stock through period five. A kit first produces in period four or six respectively. For the ordinary service endpoint, the evaluator requires uninterrupted supply throughout T periods.

For the joint endpoint, the evaluator also removes all remaining inherited spare parts after T and requires one freshly made part in each of two additional periods. The audit retains the kit. This tests replacement of the part only. It grants the ability to maintain the kit, a dependency that a more demanding test would withdraw.

### 7.2   Exact calculation

First let demands be independent fair binary draws. Write n for the number of periods that rely on inherited stock. For the three policies n equals T, 3 and 5 respectively when T is at least five. The ordinary pass probability is a binomial cumulative probability.

$$
\Pr(\text{service}) = \Pr\{ \operatorname{Binomial}(n,1/2) \leq b \} \tag{5}
$$

For both kit policies the joint probability equals the ordinary service probability. For stock alone the joint probability is zero for every b. The accompanying script enumerates all histories and checks the independent-demand counts against the binomial formula.

At T = 8, five inherited parts cover 219 of 256 equally likely histories. Six cover 247, or 96.48%. Immediate commissioning needs three parts because two cover only seven of eight initial histories. Delayed commissioning needs four because three cover 26 of 32 histories and four cover 31. These give minimum costs of six, seven and eight units for ordinary service at τ = 0.95.

This is an optimisation over non-negative integer stocks. For each fixed policy, adding a spare cannot turn a successful history into a failure because holding stock is free. Showing that the next smaller inventory fails the threshold therefore establishes minimality. The argument would need revision in a model that charged for storage or penalised excess weight.

### 7.3   Results and sensitivity

Table 2 reports the cheapest inventory for each policy that meets the ordinary service target. The final column asks whether that same inventory also passes the renewal test. All probabilities come from exact enumeration, so sampling intervals do not apply.

**Table 2. Minimum ordinary-service cost at 95% reliability and joint success at that cost**

| Demand regime | Policy | Spares | Cost | Service (%) | Joint (%) |
| --- | --- | ---: | ---: | ---: | ---: |
| 8 independent | Stock | 6 | 6 | 96.48 | 0.00 |
| 8 independent | Immediate | 3 | 7 | 100.00 | 100.00 |
| 8 independent | Delayed | 4 | 8 | 96.88 | 96.88 |
| 16 independent | Stock | 11 | 11 | 96.16 | 0.00 |
| 16 independent | Immediate | 3 | 7 | 100.00 | 100.00 |
| 16 independent | Delayed | 4 | 8 | 96.88 | 96.88 |
| 8 paired | Stock | 8 | 8 | 100.00 | 0.00 |
| 8 paired | Immediate | 3 | 7 | 100.00 | 100.00 |
| 8 paired | Delayed | 5 | 9 | 100.00 | 100.00 |

Increasing the horizon from eight to sixteen independent periods raises the minimum stock-only cost from six to eleven. The kit policies face the same initial exposure as before. Even without a renewal audit, the cheapest service policy now commissions the kit immediately.

In the paired regime, four independent fair draws each apply to two consecutive periods. Every period retains the same marginal failure probability. Yet seven spares fail on the all-demand history, which has probability 1/16. The stock policy therefore needs eight spares. An evaluator who models only the mean demand would miss this change.

The immediate policy has a joint MCS of seven in all three regimes. The delayed policy requires eight or nine. The stock policy has no feasible joint seed. If the evaluator selects freely among all three, the joint minimum is seven. This is a minimum over a specified catalogue of strategies and equipment.

### 7.4   What the example leaves unresolved

The model rewards a kit because its price, commissioning delay and productivity make it attractive. With a kit price of two, immediate commissioning would already win the eight-period service comparison. If the audit demanded a replacement kit, all three policies would fail. These are useful counterexamples to treating the preferred policy or the seed size as an intrinsic measure of intelligence.

## 8   Estimation and validation

### 8.1   Estimating reliability

Most useful simulations will be too large to enumerate. For a fixed system and endowment, estimate p using the proportion of joint passes on fresh independent worlds. State the count and denominator. Treat the world as the primary sampling unit. Multiple agents in one world and repeated decisions in one trajectory do not provide independent trials. Evaluations based on few runs can give misleadingly precise rankings.[^agar]

For a fixed cell and independent Bernoulli trials, use a one-sided 95% exact binomial lower confidence bound.[^cp] When all n trials pass, the bound is 0.05 raised to the power 1/n. At least 59 successes in 59 trials are needed for that bound to reach 0.95. For twelve cells requiring simultaneous coverage, a Bonferroni allocation of 0.05/12 yields 107 all-success trials per cell. These figures describe an all-success boundary. Planning a study also requires a power calculation. Near the target a reliable system can still fail to clear it in a small test.

Choose the endowment on development worlds and confirm it on untouched worlds. If claiming a minimum from noisy runs, also bound performance at every cheaper candidate or justify a valid monotonicity reduction. Otherwise report the cheapest confirmed bundle. A lower bound below τ is inconclusive about feasibility unless the upper bound also falls below τ.

### 8.2   Comparators and failure analysis

Use four reference conditions. A stock-only rule measures the value of inventory. A fixed maintenance schedule measures the benefit of routine planning. A constrained optimisation solver supplies a strong comparator on small known worlds. Human teams with relevant expertise provide a reference for claims about human performance. Report whether a solver sees future shocks. An omniscient solution gives a feasibility bound only.

Pair systems on identical worlds. Estimate differences in joint success with intervals obtained by resampling independent world pairs within each family. If human teams repeat across worlds, model or resample team effects as well. Publish the distribution of time to recovery including failures, for example by plotting the fraction of all trials restored by each deadline. Reporting average time among successes alone can reward a system that abandons hard cases.

Inspect the first failed dependency in each trajectory. Replaying with one constraint relaxed can identify a candidate explanation. Repeat on fresh matched worlds before attributing a causal effect to that constraint.

## 9   What would count as evidence about AGI or ASI?

The CRT measures a population performing a resource-constrained task. Artificial general intelligence (AGI) usually concerns generality across tasks, while artificial superintelligence (ASI) requires an explicit standard of superiority. A team of specialists can achieve collective independence without any member displaying broad competence. Conversely, even an exceptional reasoner can be defeated by an environment in which no feasible action produces a required input.

### 9.1   A proposed validation study

The first study would compare a frozen controller, a scripted scheduler and expert teams across the twelve cells in section 6. Pilot runs would estimate paired disagreement rates and team variation. Before collecting confirmatory data, specify the minimum meaningful effect, uncertainty procedure, stopping rule and sample size using those estimates. Keep the human comparison separate from the high-reliability certification exercise. For H3, randomly assign equal practice time on either structurally related or unrelated worlds. Change labels and layouts between practice and test. This helps separate transfer of a learned rule from familiarity with the interface.

**Table 3. Proposed hypotheses and findings that would count against them**

| Hypothesis | Primary contrast | Evidence against |
| --- | --- | --- |
| H1   Renewal adds information. | Compare rankings on ordinary and joint service across audit depths. | The rankings and pass rates remain equivalent within declared margins. |
| H2   Decisions substitute for equipment. | Compare confirmed seed costs under identical interfaces and knowledge. | The lower-cost advantage vanishes on held-out worlds or after compute is charged. |
| H3   Discovery transfers. | Test whether learning a new rule improves recovery in unfamiliar settings. | Matched teams without that learning phase perform equally well or better. |

### 9.2   Claims about human performance

Report individual and team comparisons separately. Match observation access, permitted tools, simulated action budgets and practice opportunities. Record person-hours, elapsed time and computation independently. Compare equal-time and equal-cost conditions as separate analyses. Human participants require informed consent and appropriate review.

A claim of superiority requires a positive, prespecified margin over strong reference teams across held-out task families, replicated by an independent evaluator. A pass supports a claim about those domains and budgets. Extrapolation to ASI would require evidence from unrelated domains and a defensible account of what the tested tasks omit. The CRT score alone cannot settle that question.

## 10   Limitations and research implications

### 10.1   Boundaries of the model

A simulator can silently provide the hardest parts of the task. Perfect actuators, costless routing, interchangeable materials and flawless quality control can make a fictional industry appear independent. An evaluator should vary those assumptions one at a time, rerun the strongest baselines and publish any reversal in rank. Independent domain experts should review which substitutions are physically plausible.

A human civilisation also includes care, political legitimacy, language, institutions and cultural life. The technological target excludes much of what people value. An economy serving only machines can abandon food production and medicine. Comparisons with humanity’s historical development would therefore conflate differences in obligations, population and accumulated knowledge. The fairer comparison is between participants working towards the same explicit service target.

### 10.2   Generalisation and responsible evaluation

An extraterrestrial version of the test would change resource access, energy cycles and delays while retaining the same scoring rule. A small terrestrial seed need not remain viable in that setting. The most informative comparison would identify which substitutions fail under the new conditions. Passing a simulated extraterrestrial test would provide no evidence of interstellar transport readiness.

Evaluations should begin in isolated simulations using synthetic resources and bounded action interfaces. Any physical validation should address a limited subsystem, use independent oversight and retain unconditional shutdown authority. The test awards no credit for obstructing oversight. A simulated ability to maintain services says nothing about whether independent deployment would be safe, legitimate or desirable.

## 11   Conclusion

The question “Could AI continue civilisation?” becomes experimentally useful once the evaluator states which services must continue, what may be inherited and what must be remade. In the finite example, an eight-period observation favours a store of spare parts. A demand for fresh production reverses that decision. Both results are correct for their respective questions.

The proposed benchmark reports the boundary between those outcomes through a reliability estimate, an inventory of unresolved dependencies and a minimum verified endowment. Its first empirical test should ask whether that boundary predicts performance on new failures better than ordinary uptime does. If it does not, a more elaborate test has earned no advantage. If it does, the result would support a measurable concept of technological autonomy distinct from any verdict about general intelligence.

## Appendix A   Reproduction and reporting

### A.1   Reproducing the finite example

The accompanying file CRT_Replication.py uses the Python standard library. Run it with Python 3.9 or later. It takes no arguments or external data. Each output row gives the horizon, the number of periods sharing one draw, the policy, minimum spare count, total cost, exact service and joint probabilities, and service probability with one fewer spare. The final two lines reproduce the all-success trial counts from section 8.

For each independent regime the script enumerates all binary histories of length T. For paired demand it enumerates four bits and repeats each bit twice. The count of demands before commissioning gives the least feasible stock for that history. Accumulating these counts in ascending order yields the first inventory reaching 19/20. The script checks the pass and fail boundaries by replaying each history. For independent draws it also verifies the counts against binomial coefficients.

### A.2   Minimum reporting record for future trials

**Table A1. Fields to publish for each evaluated system and task cell**

| Record | Required information |
| --- | --- |
| System boundary | Version, agent count, tools, equipment, training disclosures, memory reset, external services and assistance rules. |
| World and task | Generator version, sampling procedure, held-out families, failure process, observability, decision periods and deadlines. |
| Starting assets | Physical quantities, archive contents, capital prices, operating caps and permitted substitutes. |
| Success test | Service thresholds, provenance rules, retirement schedule, duration, exclusions and permitted interventions. |
| Results | Pass counts, uncertainty, costs, unresolved dependencies, excluded runs, all stops and first failed service. |
| Audit trail | Replayable observations, actions, resource ledger, random seeds after test retirement and any adjudication decisions. |

### A.3   Research status and materials

The exact enumeration is the only completed analysis. The proposed larger benchmark, expert comparison and physical validation have not been conducted. No participant data were collected. The text and replication script were developed with generative AI assistance. This working paper has not undergone peer review.

## References

[^turing]: Turing, Alan M. [Computing Machinery and Intelligence](https://doi.org/10.1093/mind/LIX.236.433). Mind 59, no. 236 (1950), 433–460. doi:10.1093/mind/LIX.236.433.

[^legg]: Legg, Shane, and Marcus Hutter. [Universal Intelligence: A Definition of Machine Intelligence](https://doi.org/10.1007/s11023-007-9079-x). Minds and Machines 17 (2007), 391–444. doi:10.1007/s11023-007-9079-x.

[^chol]: Chollet, François. [On the Measure of Intelligence](https://arxiv.org/abs/1911.01547). Preprint, 2019. arXiv:1911.01547.

[^morr]: Morris, Meredith Ringel, et al. [Position: Levels of AGI for Operationalizing Progress on the Path to AGI](https://proceedings.mlr.press/v235/morris24b.html). Proceedings of the 41st International Conference on Machine Learning, PMLR 235 (2024), 36308–36321.

[^bean]: Bean, Andrew M., et al. [Measuring What Matters: Construct Validity in Large Language Model Benchmarks](https://proceedings.neurips.cc/paper_files/paper/2025/hash/1967e0fc3aa6cbbace562f5cb8e3954e-Abstract-Datasets_and_Benchmarks_Track.html). Advances in Neural Information Processing Systems 38 (2025).

[^but]: Shapira, Liron. [Debate with Vitalik Buterin — Will “d/acc” Protect Humanity from Superintelligent AI?](https://lironshapira.substack.com/p/debate-with-vitalik-buterin-will). Doom Debates, 12 August 2025. Interview transcript.

[^cotra]: Cotra, Ajeya. [Self-sufficient AI](https://www.planned-obsolescence.org/p/self-sufficient-ai). Planned Obsolescence, 6 January 2026. Essay.

[^six]: Cotra, Ajeya. [Six Milestones for AI Automation](https://www.planned-obsolescence.org/p/six-milestones-for-ai-automation). Planned Obsolescence, 3 April 2026. Essay.

[^binder]: Binder, Damon. [When Could AI Survive without Us?](https://defensesindepth.substack.com/p/when-could-ai-survive-without-us). Defenses in Depth, 17 December 2026. Essay.

[^nasa]: Freitas, Robert A., Jr., and William P. Gilbreath, eds. [Advanced Automation for Space Missions](https://ntrs.nasa.gov/citations/19830007077). NASA Conference Publication 2255, 1982. See chap. 5, “Replicating Systems Concepts: Self-Replicating Lunar Factory and Demonstration.”

[^metz]: Metzger, Philip T., Anthony Muscatello, Robert P. Mueller, and James Mantovani. [Affordable, Rapid Bootstrapping of the Space Industry and Solar System Civilization](https://arxiv.org/abs/1612.03238). Journal of Aerospace Engineering 26, no. 1 (2013), 18–29. doi:10.1061/(ASCE)AS.1943-5525.0000236.

[^iv]: Ivliev, Sergey. [Autonomous AI-Cosmoindustry and the Quiet Expansion Filter: A Threshold-Based Resolution of the Fermi Paradox](https://arxiv.org/abs/2606.13914). Preprint, 2026. arXiv:2606.13914.

[^fle]: Hopkins, Jack, Mart Bakler, and Akbir Khan. [Factorio Learning Environment](https://arxiv.org/abs/2503.09617). Preprint, 2025. arXiv:2503.09617.

[^sid]: Altera et al. [Project Sid: Many-Agent Simulations toward AI Civilization](https://arxiv.org/abs/2411.00114). Preprint, 2024. arXiv:2411.00114.

[^disc]: Jansen, Peter, et al. [DiscoveryWorld: A Virtual Environment for Developing and Evaluating Automated Scientific Discovery Agents](https://arxiv.org/abs/2406.06769). Preprint version, 2024. arXiv:2406.06769.

[^kwa]: Kwa, Thomas, et al. [Measuring AI Ability to Complete Long Tasks](https://arxiv.org/abs/2503.14499). Preprint version, 2025. arXiv:2503.14499.

[^agar]: Agarwal, Rishabh, Max Schwarzer, Pablo Samuel Castro, Aaron Courville, and Marc G. Bellemare. [Deep Reinforcement Learning at the Edge of the Statistical Precipice](https://proceedings.neurips.cc/paper_files/paper/2021/hash/f514cec81cb148559cf475e7426eed5e-Abstract.html). Advances in Neural Information Processing Systems 34 (2021).

[^cp]: Clopper, C. J., and E. S. Pearson. [The Use of Confidence or Fiducial Limits Illustrated in the Case of the Binomial](https://doi.org/10.1093/biomet/26.4.404). Biometrika 26, no. 4 (1934), 404–413. doi:10.1093/biomet/26.4.404.
