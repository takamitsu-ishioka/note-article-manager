---
title: "On-Demand and Ad Hoc Justice"
subtitle: "A Judicial Architecture for the Age of Artificial Intelligence"
author: "Kisaburo Yamada"
date: "8 December 2026"
lang: en-US
---

**Conceptual working paper — Version 0.1**

## Abstract

Judicial reform in the age of artificial intelligence should address not merely how courts perform their work, but why courts must exist as permanently staffed organizations. This paper proposes On-Demand and Ad Hoc Justice (ODAHJ), an institutional architecture in which ordinary first-instance courts are constituted when a dispute arises and dissolved when their assigned work concludes. Adjudicators are drawn from a large pool of certified, compensated, part-time citizens whose defining competence is rigorous logical reasoning rather than specialist knowledge of existing law. High courts and the Supreme Court remain permanent appellate institutions. AI agents support evidence analysis, independent reasoning and the exploration of remedies, while human adjudicators retain decisional authority and accountability. The model also proposes a substantive shift from moral condemnation toward recovery: identifying harm, restoring affected parties as far as possible, and preventing recurrence. The design separates permanent legal guarantees from temporary institutional configurations, and causal attribution from the immediate provision of relief. Drawing on distributed systems engineering, restorative justice, ad hoc arbitration and research on judicial selection, this paper specifies a case lifecycle, institutional safeguards and an empirical evaluation strategy. It argues that the availability of inexpensive cognitive assistance warrants reconsideration of the traditional coupling of judicial capacity, professional status and permanent organizational structure. The proposal is a normative and engineering hypothesis, not a description of existing law or evidence of demonstrated performance.

**Keywords:** judicial architecture; on-demand justice; ad hoc courts; artificial intelligence; logical reasoning; restorative justice; judicial independence; access to justice.

## 1. Introduction

The dominant question in discussions of AI and justice is how AI can assist judges, lawyers and existing courts. This question accepts the current organization of the judiciary as an invariant. It assumes that courts are permanent institutions staffed by professional judges and that technological progress should improve their throughput.

A different question is possible: if society were to design a judiciary today, with inexpensive access to AI-assisted reasoning, would it choose the same organizational architecture?

The function of a judicial system is not to maintain court buildings, professional positions or procedural complexity. It is to provide legitimate, impartial resolution of disputes, protect rights and respond to harm. Its institutional form is a means to those ends, not an end in itself.

This paper proposes separating judicial capacity from permanent judicial organizations. Rather than maintaining a fixed population of first-instance judges and assigning cases to them, society would maintain a large population of qualified citizens and constitute a judicial body for each case. Participants would exercise judicial authority for the duration of their mandate and relinquish it once their assignment terminates. Only the high courts and the Supreme Court would remain permanently constituted courts.

This change is analogous to dynamic resource allocation in computer systems. Resources that need not be permanently bound to an application can be acquired when required and released when no longer necessary. The analogy is organizational, not normative: people are rights-bearing subjects, not computational resources to be optimized without regard to their autonomy.

The proposed architecture rests on three separations:

1. Judicial capacity is separated from permanent judicial employment.
2. Judicial competence is separated from the accumulation of specialist knowledge of existing statutes and precedents.
3. Responsibility for recovery is separated from the moral characterization of an individual as evil.

The central thesis is that these separations, taken together, yield a different architecture of justice rather than merely a more efficient implementation of the existing one.

## 2. From AI as a Tool to AI as a Layer

The technological premise of this proposal is a conception of AI that differs from the conventional notion of an application.

> AI is not a tool but a layer surrounding an information-processing subject.

A person, a firm, a public institution or a temporary court can be regarded as an information-processing subject. An AI layer surrounding such a subject may retrieve knowledge, interpret requests, formulate responses and operate authorized tools on its behalf. The author calls this architecture a *Ghost*: a general-purpose server and a general-purpose client combined in a single architectural concept.

A Ghost may request services from other Ghosts and provide services in return. It does not replace its principal's sovereignty. Its principal determines objectives, authorizes consequential actions and remains capable of inspecting, correcting or stopping its operations.

A judicial application of this concept would distinguish a party's Ghost from the court's Ghost. A party's Ghost helps articulate interests and inspect evidence. A court's Ghost supports impartial analysis under the authority of its human adjudicators. Neither has autonomous sovereign authority, and neither may silently alter the evidentiary record.

The availability of this layer changes the costs associated with knowledge retrieval, preparation, comparison and communication. It does not guarantee the correctness of AI output. Its potential contribution is to reduce dependence on individuals trained primarily to retain and retrieve large bodies of specialized information, allowing human judgment to concentrate on the acceptability of premises, the validity of reasoning and the legitimacy of decisions.

## 3. Related Work and Boundaries of the Proposal

The constituent ideas of ODAHJ have identifiable antecedents. This proposal does not depend on a claim of chronological priority.

Ad hoc arbitration demonstrates that a dispute-resolution body can be constituted for a particular dispute under standing procedural rules. UNCITRAL's Arbitration Rules accommodate both institutionally administered and ad hoc proceedings [1]. ODAHJ differs in its intended institutional scope: it is a proposal for the ordinary public judiciary, rather than an extension of contractual arbitration.

Historical judicial arrangements also demonstrate the possibility of temporary adjudicative panels. Hadfield and Weingast describe case resolution by ad hoc panels in medieval Iceland [2]. That setting did not possess the modern constitutional guarantees or AI infrastructure assumed here; its relevance lies in showing that permanent professional adjudicators are not an inevitable organizational form.

The selection of judges from a certified candidate pool by lottery has been examined by Vandamme and Bello Hutt [3], particularly in the context of constitutional and higher courts. ODAHJ applies a related institutional separation at first instance, with case-specific mandates and a substantially broadened qualification model.

Online dispute resolution research examines how digital systems can improve access, lower costs and facilitate resolution [4]. ODAHJ is compatible with online procedures, but it also changes the constitution and duration of the adjudicative institution itself. Digitizing a permanent court would not constitute implementation of this proposal.

Restorative justice has developed methods centered on addressing harm and involving affected people, with safeguards for voluntary participation [5]. AI liability scholarship has likewise examined the difficulty of compensating victims where the operation of a complex system frustrates causal attribution [6]. ODAHJ incorporates these concerns but extends them into a general architectural proposal for judicial organization.

These bodies of work illuminate the design space. The contribution of this paper is the integration of temporary public courts, reasoning-based certification, AI assistance, recovery-oriented adjudication and standing appellate review into a coherent institutional architecture.

## 4. The Objective of Justice: Recovery Rather Than Condemnation

### 4.1. A forward-looking conception of responsibility

Conventional discussion of responsibility frequently mixes three distinct questions:

- What caused a harmful event?
- Who violated a duty or acted with a legally relevant state of mind?
- Who has an obligation or capacity to address the harm?

The answers need not identify the same entity. A manufacturer may have relevant technical knowledge, an operator may have exercised control, an insurer may possess the financial capacity to provide immediate relief, and a public institution may bear responsibility for addressing systemic risk.

The proposed normative shift consists in removing *evil* as an explanatory or operative category. The moral characterization of a person is not required to identify an injury, establish causation, allocate lawful obligations or prevent a recurrence.

Responsibility should instead be understood as a positive obligation to participate in recovery. Recovery includes restitution, compensation, rehabilitation, restoration of rights or legitimate expectations, and measures to preserve safety.

This does not abolish findings of intent, negligence, coercion or unlawful conduct. Those findings can have evidentiary and legal consequences without requiring that an individual be characterized as intrinsically bad. Nor does it require victims to forgive, reconcile with or directly encounter those who harmed them.

### 4.2. Recovery as constrained path exploration

Let S denote the observed post-event state and G denote a set of acceptable future states. Let C denote the constitutionally and legally authorized constraints on possible interventions. Let E denote the available evidence, including uncertainty and competing accounts.

The adjudicative problem is to identify one or more feasible paths from S toward G, subject to C and informed by E.

A path consists of ordered interventions: stopping continuing harm, securing evidence, delivering emergency aid, investigating causes, assigning obligations, compensating losses and monitoring implementation, as appropriate to the case.

G need not be unique. Affected persons may have different goals, and some losses cannot be reversed. Death, for example, cannot be remedied in the literal sense. The feasible recovery space may nevertheless include material support, acknowledgment of harm, protection of surviving dependants and prevention of comparable future events.

No universal numerical utility function is assumed. Competing recovery paths should instead be compared in terms of rights compatibility, feasibility, anticipated consequences, burden distribution and the preferences of affected persons. When these criteria conflict, their conflict requires explicit human judgment.

### 4.3. Protection without retribution

A recovery-oriented judiciary must also address prospective harm. Protective restrictions may be necessary where a credible risk is established. Their justification is prevention and protection, not the infliction of suffering as an end in itself.

Any coercive restriction must have an independent legal basis, satisfy applicable evidentiary standards, be necessary and proportionate, and remain subject to review. A prediction generated by AI is never by itself sufficient to justify deprivation of liberty. The recovery objective does not override the rights of accused persons.

## 5. Institutional Architecture

The full proposal specifies three adjudicative levels.

| Level | Organizational form | Function |
|---|---|---|
| First instance | Case-specific, temporary court | Evidence assessment, reasoned adjudication and selection of lawful recovery measures |
| High courts | Permanent | Appellate review, correction of error, coordination of legal consistency |
| Supreme Court | Permanent | Final review and constitutional adjudication |

The first-instance courts are the principal object of reform. Standing administrative services may maintain certification, intake, records, physical facilities and the allocation infrastructure, but these services possess no independent authority to determine the merits of a case.

An ad hoc court is not a special tribunal invented by an executive authority to secure a preferred outcome. The term refers to the temporary composition of an ordinary judicial body under a pre-existing, publicly established jurisdictional and procedural framework. Its mandate is conferred through that framework, and it must be independent of both the executive and the parties.

### 5.1. On-demand constitution and dissolution

A case-specific court is constituted according to a legally authorized allocation mechanism after a judicial need arises. It receives a defined jurisdiction, evidentiary record, temporary authority and procedural obligations. Once judgment is issued and outstanding procedural duties are discharged or transferred, the panel dissolves.

The dissolution of the panel does not erase its obligations, judgment or records. Execution of the judgment, monitoring of recovery, correction of clerical errors and appellate review remain possible through standing services or a successor body constituted according to law.

The system preserves public judicial authority and continuity without requiring every instance of that authority to be embodied permanently in an organizational unit.

### 5.2. Certification rather than occupation

The author proposes establishing a population of several million eligible adjudicators. This figure is a scale objective, not a calculated demand estimate. All first-instance adjudicators would serve on a compensated part-time, assignment-specific basis, rather than holding permanent judicial posts.

Certification is not an examination of a person's ability to memorize the existing legal corpus. It is an evaluation of reasoning competence: the ability to distinguish observations from hypotheses, detect contradictions and missing premises, assess evidentiary reliability, compare explanations and reason under uncertainty.

Additional minimum competencies are required for the legitimate exercise of judicial power: knowledge of procedural rights and role boundaries, impartiality, the ability to recognize conflicts of interest, and the capacity to explain decisions. These are not substitutes for reasoning expertise, but essential conditions for applying it.

Specialist lawyers, domain experts and AI systems may provide knowledge when necessary. Their contributions must remain open to challenge. A person does not become a qualified adjudicator merely by consulting an AI.

The envisioned qualification is a new public judicial credential and is not identical to an existing legal-profession license.

### 5.3. Assignment and independence

One possible allocation design is a transparent randomized selection from eligible, available candidates, subject to case-specific conflicts, competence requirements and workload limits. Panel size may vary with complexity, stakes and lawfully defined procedural requirements.

Judges should be remunerated according to a public schedule that does not depend on the outcome, the number of convictions, the amount awarded or the satisfaction of a paying party. Their independence within an active assignment must be protected against arbitrary removal and the threat of losing future assignments for unpopular decisions.

The exact allocation algorithm, qualification thresholds, panel size and remuneration are implementation choices to be tested and legislated; they are not essential to the definition of ODAHJ.

## 6. A Judicial Case Lifecycle

The operational model consists of seven stages.

1. **Initiation.** A person or authorized public authority submits a claim or request for protection. Accessible human-assisted and non-digital channels remain available. Urgent matters receive an immediate protective response under standing authority and safeguards.
2. **Constitution.** An independent allocation service establishes jurisdiction, selects the adjudicators, screens conflicts of interest and issues the case-specific mandate. Parties may raise objections through a defined procedure.
3. **Observation.** The court obtains and preserves evidence. Primary records are distinguished from allegations, summaries and model-generated interpretations. Each party receives a meaningful opportunity to inspect and challenge the evidence, subject to lawful restrictions.
4. **Independent exploration.** Multiple distinct teams or AI-supported reasoning processes construct explanatory accounts and possible recovery paths. They record premises, evidence references, uncertainties and alternative branches rather than presenting only a preferred answer.
5. **Adjudication.** Human adjudicators examine the competing accounts and proposals. The resulting decision states findings, applicable authority, unresolved uncertainty, chosen remedies and reasons for rejecting material alternatives.
6. **Execution and observation.** Responsible actors carry out the judgment. Authorized services monitor compliance and the actual effects of recovery measures. Failure to implement the decision triggers a defined enforcement or review process.
7. **Closure or appeal.** The original panel relinquishes its authority once its duties are complete. A preserved record enables appellate review. Where legally permitted, genuinely new evidence may justify reopening the matter.

The case is the unit of ordinary adjudicative authority. It is not the unit of evidentiary retention or constitutional accountability.

## 7. Independent Reasoning and Convergence

An important risk of AI-supported adjudication is that a fluent explanation may be mistaken for a valid inference. The court must not delegate correctness to the confidence expressed by a language model.

The author's methodological principle, *Don't Judge. Converge* (DJC), proposes independent exploration and comparison before adoption of a result. For a common evidentiary input, different reasoning processes generate explanatory accounts and candidate outcomes independently. The processes may use different models, representations or methods. Their results are then compared.

Agreement supports provisional confidence, not proof. Different implementations may reproduce the same error because they share incomplete evidence, biased assumptions or training data. Disagreement is useful because it reveals material premises and conclusions that merit further examination.

In a judicial context, convergence must therefore be combined with adversarial scrutiny, explicit burdens of proof and human accountability. A minority account cannot be discarded merely because several AI systems agree against it. Nor may a higher confidence score replace the legally applicable standard of proof.

Every consequential inference should be traceable to its evidentiary foundation or identified as a hypothesis. Deterministic operations, such as document hashing, chronology construction or arithmetic checks, should be implemented as reproducible software where feasible. Non-deterministic analysis should be explicitly identified as such.

A judicial Ghost should preserve the provenance of outputs, the relevant model and configuration versions, inputs, tool actions and user interventions. The decision record must contain intelligible public reasons; it need not expose private model internals or legally protected data.

## 8. Constitutional Constraints and Legal Predictability

Ad hoc institutions must not be confused with ad hoc law. The fact that a court is constituted after an event does not justify creating retrospective grounds for punishment or removing procedural rights.

The International Covenant on Civil and Political Rights establishes requirements for impartial, independent tribunals founded in law, fair proceedings, the presumption of innocence and protection against retrospective criminal punishment [7]. The UN Basic Principles on the Independence of the Judiciary also address judicial qualifications, ordinary legal procedures, independent appointment and tenure safeguards [8].

Japan presents a concrete constitutional design challenge. Article 76 prohibits extraordinary tribunals and requires judicial independence and adherence to the Constitution and laws. Article 80 establishes appointment and fixed-term conditions for lower-court judges [9]. The proposed case-only mandate and qualification regime cannot simply be assumed compatible with these provisions. Comprehensive implementation in Japan would require legal reform and may require constitutional amendment. The necessary scope of reform is a matter for independent constitutional analysis.

The design must therefore preserve the following institutional invariants:

- **Legality:** authority, jurisdiction, permissible remedies and essential procedures established before the case;
- **Independence:** no executive, party or commercial influence over the adjudicative outcome;
- **Fairness:** notice, access to counsel, the ability to contest evidence and equal procedural opportunity;
- **Predictability:** comparable cases receive consistent treatment or a publicly reasoned explanation for divergence;
- **Reviewability:** independent appeal and remedies for judicial error;
- **Accountability:** ascertainable human responsibility for decisions and lawful consequences for abuse of office;
- **Accessibility and privacy:** meaningful accommodation of language, disability and digital access needs, together with protection of sensitive records.

These constraints are not a defense of the status quo. They distinguish the institutional structure that may be dynamically allocated from the rights that must endure across individual cases.

Appellate courts remain the mechanism for correcting and coordinating legal reasoning, including decisions in which first-instance experimentation or individualization exceeds authorized bounds. Case experience may inform prospective legislative revision; it cannot substitute for democratically authorized change.

## 9. Illustrative Scenario: Harm Involving an Opaque System

Consider a hypothetical road collision in which the available information is initially insufficient to determine whether unsafe human operation, a defective control system or their interaction caused severe harm.

A recovery-oriented response does not have to delay all assistance until final causal attribution. Subject to an established compensation framework, victims can receive emergency and continuing relief while evidence is preserved and examined. An ad hoc court can be constituted to adjudicate contested facts and obligations.

Independent reasoning processes analyze sensor logs, vehicle inspection results, testimony, maintenance records and other evidence. One explanation attributes the event to operator behavior; another to a technical defect; a third considers interacting causes. The relevant hypotheses and their evidentiary weaknesses remain visible.

The court distinguishes immediate assistance from contested liability. It evaluates what the evidence establishes and allocates ultimate obligations only on a legally valid basis. If a product defect is established, appropriate corrective measures may extend beyond compensation to addressing the technical failure. If a claimant or defendant contests the decision, the preserved record enables appellate review.

This scenario is illustrative; it makes no claim about the cause of any historical accident. It demonstrates the separation between the recovery of affected persons and the investigation of who or what caused an event.

## 10. Scalability and Evaluation

The proposed architecture substitutes a distributed pool of potential adjudicative capacity for much of the permanent first-instance staffing structure. Its capacity is elastic in principle, not unlimited in practice.

A simple planning model is:

C = N × a × h / k

where C is the available team-hours of adjudication in a given period, N is the certified population, a is the proportion available in that period, h is the average available hours per participating adjudicator, and k is the average number of adjudicators concurrently assigned to a team.

This idealized expression is an upper-level resource estimate. It ignores scheduling conflicts, geographic constraints, training costs, case duration variability, support staff and appellate congestion. It cannot establish that a population of several million is necessary or sufficient. Those quantities require observation.

The appropriate comparison is end-to-end institutional performance, not simply the speed of first-instance decisions. A study should examine:

- waiting time, total case duration and the distribution of extreme delays;
- accessibility, direct costs and unmet legal needs, including for disadvantaged parties;
- quality and traceability of evidentiary reasoning;
- consistency across comparable cases and the nature of unexplained divergence;
- appellate reversals, remands, identified rights violations and correction costs;
- actual delivery of compensation, protective measures or other remedies;
- recurrence of harm, unintended consequences and the effects on participants;
- independence, conflicts of interest, and both human and AI-related failure modes.

No single aggregate score can establish the success of a judicial system. Quantitative indicators must be supplemented by case-level qualitative observation, and procedural rights must not be traded away for throughput.

Three testable hypotheses follow:

**H1.** A sufficiently broad and reliably available pool of certified adjudicators can reduce waiting time and unmet demand without sacrificing procedural protections.

**H2.** Reasoning-qualified adjudicators supported by independently operating AI systems can match or improve the quality of reasoned decisions achieved by conventional professional adjudication in appropriately bounded case classes.

**H3.** Recovery-oriented processes can reduce delays to effective assistance and improve the delivery of remedies without requiring findings of moral blame or weakening legally necessary causal and evidentiary determinations.

Each hypothesis may be false. Testing H2 in particular requires independent legal and evidentiary assessment rather than treating AI agreement or appellate affirmation as an infallible ground truth.

## 11. Migration Strategy and Failure Modes

The institutional proposal is comprehensive in its endpoint, but its adoption need not be instantaneous.

A first phase could use consent-based dispute resolution or simulated cases, comparing independent panel outcomes without transferring coercive authority. A second phase could involve narrowly defined, legislatively authorized civil matters with robust review and continued access to existing judicial mechanisms. Expansion would depend on independently assessed outcomes. Criminal proceedings and serious restrictions of rights demand particularly stringent evidence, safeguards and prior authorization.

Likely failure modes include inconsistent reasoning, capture of the candidate pool, selection bias, insufficient availability, conflicts of interest, overreliance on AI, common-mode errors, fabricated evidence, disclosure of sensitive material and migration of bottlenecks to appeals and enforcement.

Several countermeasures follow directly from the architecture: auditable assignment procedures, protected compensation, transparent recusal rules, qualified legal and technical support, independent verification of evidence, accessible non-AI alternatives, preservation of primary records, and appeal routes with sufficient capacity. Effective anti-discrimination measures and an independent mechanism for complaints concerning judges are also necessary.

The model must be discontinued or revised where such measures cannot sustain independence, fairness and effective relief. Low cost alone is not a sufficient reason to deploy it.

This paper does not specify a complete constitution, criminal code, compensation scheme, qualification examination or production software implementation. It identifies those artifacts as subsequent engineering, legal and political research tasks. The exact distribution of recovery obligations, permissible coercive measures and transition of existing courts remains open to democratic decision and independent evaluation.

## 12. Conclusion

The institutional structure of justice should not be identified with its purpose. Permanent first-instance courts and a relatively small class of professional adjudicators are one way of providing judicial capacity. They are not the only conceivable way.

Artificial intelligence makes it possible to reconsider the cost of specialized knowledge processing and, consequently, the organizational form through which judicial authority is exercised. This paper proposes constituting courts on demand, certifying adjudicators primarily for reasoning competence, compensating them for temporary assignments, and retaining permanent high courts and a supreme court for appeal.

Its governing normative shift is from condemnation to recovery. The judiciary should identify harm, understand causation, determine lawful obligations, and explore feasible paths toward a better state. The objective is not to eliminate accountability, but to give it an operational meaning.

The human responsibilities that remain central to this architecture are threefold: to wish, to choose, and to take responsibility. AI can assist in exploring paths and executing authorized decisions. It cannot replace human sovereignty or relieve society of the obligation to respond to the consequences of its decisions.

The essential design proposition can be stated succinctly:

> Do not maintain courts merely because justice is necessary. Maintain the capacity to constitute a court whenever justice is necessary.

## References

[1] United Nations Commission on International Trade Law (UNCITRAL). (2010, with subsequent versions). *UNCITRAL Arbitration Rules*. https://uncitral.un.org/en/texts/arbitration/contractualtexts/arbitration

[2] Hadfield, G. K., & Weingast, B. R. (2013). Law without the state: Legal attributes and the coordination of decentralized collective punishment. *Journal of Law and Courts*, 1(1), 3–34. https://lawweb.usc.edu/centers/class/class-workshops/cleo-working-papers/documents/C13_10_paper.pdf

[3] Vandamme, P.-É., & Bello Hutt, D. (2021; first published online 2020). Selecting constitutional judges randomly. *Swiss Political Science Review*. https://doi.org/10.1111/spsr.12416

[4] Rule, C. (2020). Online dispute resolution and the future of justice. *Annual Review of Law and Social Science*, 16, 277–292. https://doi.org/10.1146/annurev-lawsocsci-101518-043049

[5] United Nations Office on Drugs and Crime (UNODC). (2020). *Handbook on Restorative Justice Programmes* (2nd ed.). United Nations. https://www.unodc.org/documents/justice-and-prison-reform/20-01146_Handbook_on_Restorative_Justice_Programmes.pdf

[6] Vellinga, N. E. (2024). Rethinking compensation in light of the development of AI. *International Review of Law, Computers & Technology*, 38(3), 391–412. https://doi.org/10.1080/13600869.2024.2324554

[7] United Nations. (1966). *International Covenant on Civil and Political Rights*, Arts. 14–15. https://www.ohchr.org/sites/default/files/ccpr.pdf

[8] United Nations. (1985). *Basic Principles on the Independence of the Judiciary*. A/CONF.121/22/Rev.1. https://hrlibrary.umn.edu/instree/i5bpij.htm

[9] Japan. (1946). *The Constitution of Japan*, Arts. 76–82. House of Councillors, English translation. https://www.sangiin.go.jp/eng/law/tcoj/index.htm

## Author's note

The conceptual proposal originates in Kisaburo Yamada's dialogue with an AI assistant on 8 December 2026. Generative AI assisted in drafting the manuscript, surveying selected related literature and elaborating candidate operational safeguards. The literature review is selective rather than systematic. This working paper reports no empirical experiments, and its detailed implementation choices remain subject to the author's review. It makes no claim of historical priority.
