# Give the Evaluator a Body: Goal Construction and Inner Critics Beyond Objective-Closed Reinforcement Learning

## Perspective

### Abstract

Across the canonical Sutton–Barto formulation and its common extensions, reinforcement learning begins after an evaluative criterion has been named. In a Markov decision process, that criterion may be a scalar reward, a vector of costs, a preference ordering or a learned function, but it is treated as sufficiently identifiable, stable or externally supplied for optimization [1–4]. We call this condition objective closure. It becomes a central obstacle in open-world autonomy, where an agent must construct the evaluator that decides which outcomes matter, how multiple pressures should be composed and how priorities should change with history.

This is the field's first design assumption. The truth of the external target is transparent enough to the designer that an optimization interface can be specified, even when the numerical value is uncertain. Open-world autonomy removes that transparency. The agent must learn which target should be represented before it can optimize it.

Here, goal construction means selecting, composing and revising what an agent treats as worth protecting. We use objective for the task-level specification supplied by a designer, criterion for the rule that ranks outcomes at a given time and evaluator for the subsystem that selects, composes and updates criteria. Normative value is the content of what matters, whereas a value function is a predictive estimate of return under an already specified criterion. Reward is a signal presented to the actor. An inner critic is an evaluator whose state is causally coupled to the agent’s consequences and available to the actor without a live external judge.

We argue that goal construction, rather than reward maximization alone, should be treated as a latent dynamical problem [1]. Homeostatic reinforcement learning provides a partial answer by relating reward to the reduction of internal drive [2]. Brain-derived feedback proposals such as reinforcement learning from human brain data (RLHB) and reinforcement learning from brain feedback (RLbF) point to a possible access layer for valuation, conflict, uncertainty and goal-activation variables that behavioural labels may omit [3–4]. Interoceptive and somatic-marker theories provide candidate mechanisms for fast, body-coupled control signals, but they do not establish that a neural signal is a value function or that brain-derived feedback improves foundation models [5–7].

We define an inner critic as an evaluator whose persistent state is causally changed by the agent’s actions, whose feedback spans multiple timescales, whose history can alter what it treats as worth protecting and whose signal is available to the actor without a live external judge. The label is earned only by a causal intervention that changes criterion selection under matched forecasts and outcomes. This definition shifts the research target from importing a better reward to learning the evaluator itself. We propose evaluator scaling as a testable programme involving evaluative dimensionality, bandwidth, temporal horizon and causal depth. Neural interfaces may become necessary if the missing variables are genuinely brain-internal, but that claim remains conditional on incremental information, causal utility and transfer beyond matched behavioural and synthetic controls. The next decade should therefore move from objective specification toward evaluator construction.

### RL begins after value has been named

The canonical reinforcement-learning problem is written as an optimization over a reward supplied to the learner [8]. In the textbook Markov decision process, 

\[
\mathcal{M}=(\mathcal{S},\mathcal{A},P,R,\gamma), \qquad \pi^*=\arg\max_{\pi}\mathbb{E}_{\pi}\left[\sum_{t=0}^{\infty}\gamma^tR(S_t,A_t,S_{t+1})\right].
\]

The important assumption is not that every system uses one scalar. Multi-objective reinforcement learning can use \(R_t\in\mathbb{R}^m\) [9]. Preference learning can infer a ranking. Constrained reinforcement learning can optimize one objective subject to costs [10]. A reward model can be learned from comparisons. The common structure is that an evaluative criterion or interface is supplied, selected or supervised before the policy is asked to improve. The optimizer can be uncertain about its numerical output. It cannot be indifferent to what the output, ordering or constraint means [2–4,11].

This is the objective-specification assumption. The designer need not possess a metaphysical truth about value. The designer must provide an objective interface that is sufficiently specified to rank trajectories, elicit comparisons or define acceptable constraints. The framework remains mathematically well-defined under its stated assumptions [8]. The Perspective’s criticism is historical and structural. Reward-centric reinforcement learning solves policy optimization after an evaluator has been named. Open-world intelligence begins where the evaluator itself must be formed.

A scalar, vector or function does not remove this closure. A scalar compresses conflicts into one ordering. A vector preserves more dimensions but still requires a Pareto rule, lexicographic priority, constraint set or context-dependent scalarization. A learned reward model moves the objective source into data and architecture. Inverse reinforcement learning moves it into an inference problem. Preference learning moves it into comparisons. None of these methods eliminates the need for an evaluator whose semantics are sufficiently available to optimization [2–4,11].

The problem can therefore be stated in one sentence. **The missing object is not a better score. It is the mechanism that determines which score should exist.**

Taniguchi et al. organize cognition across embodied, intuitive, deliberative and collective processes [12]. Figure 1 asks a complementary question about valuation. When experience changes a choice, what changed in the agent? A delivery promise can shape a decision immediately, while battery capacity changes over many journeys. Time alone cannot tell us whether experience changed the body, a forecast or the criterion used to rank outcomes.

For the schematic, \(z_t\) denotes the latent evaluator state, \(\hat{y}_t\) the forecast and \(x_t\) the internal body state. The formal distinction between these quantities is specified in Appendix A.

![Body state, forecast and criterion each vary across a choice, a trip and repeated trips. Two feedback paths lead from experienced consequences to later route rankings.](figures/fig1_evaluator.png)

**Figure 1. Goal construction across time windows and levels of explanation.** A courier can recharge before or after a promised delivery. The criterion row is the latent evaluator state \(z_t\), the prediction row is the forecast \(\hat y_t\) and the body row is the internal state \(x_t\). Read across a row to track one quantity over time. Read down a column to find competing explanations for the same choice. The solid return path in B updates the state and forecasts used to rank routes. The dashed path is the hypothesis that consequences can also revise the ranking criterion. The routes and choices are illustrative.

### Four closures that open-world autonomy breaks

For this Perspective, objective closure is the condition that the criterion being optimized is sufficiently specified for policy improvement. We use state closure for the assumption that the Markov state is sufficient for predicting consequences relevant to that criterion, temporal closure for the assumption that discounting and the horizon define the relevant trade-off between present and future outcomes, and evaluator closure for the assumption that the evaluator is external or stable enough that the agent’s actions do not substantially change what it regards as important [8].

Open-world autonomy can violate each condition. The relevant state may include bodily condition, remembered commitments, social relationships, uncertainty and a changing sense of what matters. A goal may be activated by context, composed with other goals and revised by history. The agent’s actions may change its internal state and thereby change the priority of future goals. The resulting problem is not just partial observability of the external world. It is partial observability and nonstationarity of the agent’s own value state.

Markovization does not refute this diagnosis. In principle, one can augment the state with every relevant internal variable and history. In practice, constructing that sufficient evaluator state is the problem. A world model can predict what will happen. A policy can choose an action. Goal construction determines which predicted consequences matter and how that determination changes [1,13].

Discounting illustrates the same point. A fixed discount factor γ expresses a temporal preference for earlier or later consequences. Human urgency can change with threat, fatigue, social context, reversibility and accumulated commitments. An adaptive discount factor can represent these effects only if an evaluator already exists to determine when urgency should change. Temporal credit assignment is therefore not identical to temporal goal formation [8].

Table 1 gives each closure a separate diagnostic question. Several can fail in the same decision.

**Table 1. Four assumptions one can vary in a decision experiment.**

| Closure | Question in the delivery task | Controlled comparison |
|---|---|---|
| Objective | Who specifies how much delay a safer route is worth? | Supply a priority ordering, then withhold it while keeping the outcomes available. Test which further information the agent needs to rank the routes. |
| State | Does the same battery reading predict the same journey? | Match the reading, route and action after different battery histories. Test whether the histories still predict arrival charge. |
| Temporal | How does the timing of a consequence affect its weight? | Keep the outcomes and their probabilities fixed. Move a consequence closer or farther in time and compare the rankings. |
| Evaluator | Can past consequences revise what the agent now protects? | Match current charge, commitments and forecasts. Freeze or enable the candidate priority update during prior experience, then rank the same options. |

### From closed objectives to goal construction

We propose a latent evaluator state \(z_t\) that is conditioned on history, context and internal variables. Let \(o_t\) denote observations, \(a_t\) actions, \(x_t\) internal or bodily variables and \(h_t\) history. An open-world evaluator can be written as

\[
z_{t+1}=F_{\psi}(z_t,h_t,o_t,a_t,x_t,o_{t+1}),
\]

with an action-relevant evaluator readout

\[
u_t=\rho_{\theta}(z_t,h_t,o_t,a_t,o_{t+1}).
\]

Canonical RL treats ρ as fixed or externally learned. Goal construction makes \(z_t\), the composition rule and the update dynamics part of the problem. The agent must decide which internal variables to protect, which context should activate them, how conflicts should be resolved and how history should revise their priorities.

This formulation recasts three properties of motivation as testable computational claims. Goal composition means that the evaluator is not one-dimensional. Scene activation means that context changes the posterior weight of competing objectives after controlling for direct task instruction. Temporal evolution means that the same physical outcome can acquire a different value after learning, fatigue, loss, attachment or changed expectations. A scalar may still be emitted as a reward-like readout to the actor. It should be understood as a projection of the evaluator state rather than as the ontology of value.

A latent evaluator representation is not scientific merely because it is hidden. It must predict choices, conflict resolution, persistence and transfer better than a fixed scalar criterion. It must also be distinguishable from a hidden instruction or a larger reward model. The decisive question is whether its internal state changes in a way that is causally linked to the agent’s consequences and remains useful when the task changes.

### The data-wall debate points toward a missing source of value

Existing forecasts do not establish that human internet data are literally exhausted. Under particular assumptions about dataset growth, training repeats and compute allocation, they estimate that high-quality human-generated text could become a bottleneck within a broad window [5,14]. The stronger phrase “used up” therefore compresses several different claims and overstates what those forecasts show. The practical concern is marginal access to high-quality human data, not the disappearance of every useful signal.

The deeper question is what a behavioural dataset does not contain. Text, ratings and actions are produced by brains, but the recording process exposes only a task-dependent projection of the underlying neural and bodily dynamics. Donoso formalizes this intuition by distinguishing full brain activity (B(t)), observable actions (A(t)) and measured neural data \(B^*(t)\) [3]. The relation \(A(t)\subset B(t)\) should be read as a conceptual statement about observability, not as a universal set-theoretic theorem. Measurement noise can make \(B^*(t)\) less useful than behaviour for a particular task.

A neural measurement is valuable only if it adds information or causal utility beyond matched behaviour and context. For a target \(Y\), one can estimate

\[
\Delta I=I(Y;A,B^*\mid E)-I(Y;A\mid E)=I(Y;B^*\mid A,E),
\]

where \(E\) denotes task and environmental context. This is a predictive-information quantity, not a causal utility claim. The neural window must precede the target and the analysis must avoid conditioning on a post-signal action that acts as a collider; causal utility requires a separate intervention and held-out outcome analysis. A positive estimate is not enough. The gain must replicate across sessions and people, and it must improve an agent under equal compute, interaction and supervision budgets. This turns the cognitive-latent-space claim into an empirical question.

Figure 2 separates the information in a recording from the benefit of using it for learning. Each comparison has its own outcome.

![Two predictors differ in access to neural data. A separate randomized comparison of behavioural, synthetic, replayed and live feedback measures performance.](figures/fig2_neural_measurement.png)

**Figure 2. Additional information and learning benefit require different comparisons.** Figure 2 is the measurement and incremental-information panel. A compares forecasts of the same later choice, using only information available before that choice. With the true conditional distributions, the expected increase in log score equals the conditional mutual information. Held-out estimates depend on model fit. B assigns training runs to feedback conditions and scores performance on independently specified tasks. Panel B tests task-level training benefit only. It does not test criterion revision or establish an inner critic. An event-aligned replay retains a recorded trace while breaking its pairing with the current actions. Generalization to new people requires holding out people as well as sessions.

By brain-internal priors we mean candidate value-relevant variables that are not exposed by recorded behaviour under a specified task and control set. The conditional neural-interface thesis is stronger than a data-acquisition slogan. If symbolic interaction, cultural records and synthetic curricula can learn transferable objective-forming variables, neural interfaces are optional. If matched experiments show that these routes systematically fail because the missing variables are genuinely brain-internal, neural interfaces may become a necessary access layer for collecting such priors. The present evidence does not decide between these possibilities.

### HRRL supplies a first partial repair

Homeostatic reinforcement learning gives the objective-closure problem a concrete starting point. Keramati and Gutkin showed how drive-reduction theory can be integrated with reinforcement learning so that reward maximization and physiological regulation become related objectives [2,6]. For illustration, a simple drive can be written as

\[
D_t=\frac{1}{2}(x_t-x_t^*)^\top W_t(x_t-x_t^*),
\]

where \(x_t\) is an internal state, \(x_t^*\) a reference state and \(W_t\) a weighting matrix. A drive-reduction signal \(r_t^{drive}=D_t-D_{t+1}\) rewards actions that move the internal state toward the reference. This provides a normative bridge. An outcome can matter because it changes an internal variable, even when it does not deliver an external commodity.

HRRL answers one question. How can deviation from an internal reference become reward-like? It does not answer which internal variables should count as references, how many should coexist, who sets their weights or how those weights change when the world changes. It is therefore a partial repair of objective closure, not a complete theory of human value.

For this Perspective, we distinguish local homeostatic regulation, anticipatory regulation and social regulation as a conceptual ladder [2,6]. Goal construction selects, composes and revises the variables represented at these levels. It is tempting to collapse hunger, loneliness and self-realization into one drive hierarchy. Current evidence does not warrant that identity. The useful claim is narrower. HRRL exposes the missing design problem of how multiple internal pressures become a context-sensitive evaluator.

Continuous-time and continuous-space extensions move the framework toward richer dynamics [7]. Their current status supports a computational extension, not a general demonstration of biological autonomy. The important lesson is to preserve internal-state dynamics, viability constraints and competing drives when the system is scaled. Replacing them with an arbitrary scalar would remove the mechanism that made HRRL informative.

### Brain-derived feedback may probe objective formation

The appeal of RLHB is a measurement hypothesis. Some valuation, conflict, uncertainty and action-selection variables may participate in objective formation before they are compressed into a verbal label. Donoso’s preprint proposes RLHB and CoTHB as methods for using limited neuroimaging data at strategically selected points in foundation-model training [3]. The paper is a programme-setting preprint, not an experimental demonstration of a brain-trained foundation model.

Kay, Furman, Kogan and Chiang propose RLbF as a framework in which calibrated EEG-derived cognitive-state predictors provide continuous, noisy feedback for language-model adaptation [4]. The source is explicitly a preprint and concept paper. Its contribution is a concrete training interface that treats neural feedback as a multidimensional trajectory with uncertainty, temporal alignment and a possible role in online credit assignment. It does not establish cross-person generalization, causal improvement over behavioural feedback or long-term safety.

The evidence ladder has four levels. First, decoding asks whether a neural signal predicts a target. Second, incremental information asks whether it adds information beyond behaviour and context. Third, causal intervention asks whether changing the signal changes policy choice or goal selection. Fourth, transfer asks whether the learned evaluator generalizes to new tasks, people and timescales. Level three supports a local functional inner-critic claim when the intervention changes criterion selection under matched forecasts and outcomes. Level four adds evidence for transfer and generality. A signal can be statistically decodable and still be irrelevant to objective formation.

The minimal causal experiment is a matched comparison. Use the same policy family, compute budget, task distribution, interaction time and supervision count. Compare behavioural preference feedback, synthetic trajectory feedback, peripheral physiology and neural-interface feedback. Separate within-person prediction, cross-session transfer and cross-person transfer. Report calibration, distribution shift, reward hacking, safety-relevant behaviour and incremental policy benefit. If neural feedback predicts a user’s state but does not improve goal selection or transfer under matched controls, it remains a useful measurement channel rather than an inner critic.

### Evaluator construction is a stricter claim than feedback improvement

The established alignment literature offers many ways to obtain a useful training signal, but these methods should not be collapsed into one category. In this Perspective, feedback is any information used to update, rank or inspect an actor. An evaluator is narrower. It selects, composes and updates the criteria that determine which consequences matter. Evaluator construction therefore asks whether the system learns a persistent, causally affected criterion-selection mechanism, rather than whether it learns to predict or optimize a supplied score. This distinction matters when comparing brain-derived proposals with reward modeling, process supervision, critique models, debate, Constitutional AI, RLHF, DPO, inverse reinforcement learning and preference learning. The boundary claim is about what the cited implementations test. A more expressive future system could acquire action-dependent criterion revision without changing its method label, so the acceptance test is behavioural and interventional.

RLHF and preference-based reinforcement learning begin with an externally elicited ordering. Christiano et al. trained a reward model from pairwise preferences over trajectory segments and used it to optimize policies in Atari and simulated locomotion [11]. Stiennon et al. trained a model to predict preferred summaries before optimizing that model with reinforcement learning [15]. InstructGPT made the pipeline explicit. Demonstrations initialize a supervised model, human rankings fit a reward model and PPO updates the policy against that model [16]. These studies establish that relative judgments can replace hand-coded scalar rewards and can improve task behaviour. They do not show that an agent decides which dimensions of value should be represented, how conflicts should be resolved or when a preference criterion should be revised. Preference learning changes the source and format of supervision while retaining an elicited preference relation.

Reward-model scaling sharpens this boundary. Gao, Schulman and Hilton measured how optimizing a proxy reward can diverge from a synthetic gold reward as reward-model size, data, policy parameters and KL regularization change [17]. Their results support a scaling analysis of proxy accuracy and overoptimization under a fixed gold criterion. This is directly relevant to evaluator engineering because proxy optimization can fail even when the reward model becomes larger. Scaling a model that predicts a fixed preference relation expands capacity or reduces approximation error. A criterion is constructed only if the system learns how the relation itself should be selected or updated under new histories and consequences.

Process reward models alter the temporal granularity of supervision. Lightman et al. compared outcome supervision with step-level process supervision for mathematical reasoning and reported an advantage for process supervision on the MATH benchmark, with PRM800K providing step labels [18]. A process reward model can reduce credit-assignment ambiguity and penalize locally invalid reasoning before the final answer. Its label semantics remain externally supplied. A step is judged correct relative to the task's mathematical criterion. Dense or temporally resolved feedback therefore demonstrates better verification or optimization, not normative plasticity. The same logic applies to a value head or a learned verifier that predicts expected return under a named objective.

Critique models and debate improve how feedback is generated. McAleese et al. trained CriticGPT with RLHF to produce natural-language bug critiques and found that model critiques could help contractors detect more errors, while hallucinated bugs remained a failure mode [19]. Irving, Christiano and Amodei proposed debate in which two agents argue and a human judges which argument is more useful or true [20]. Both approaches can increase oversight bandwidth and expose errors that a direct label misses. Neither result, by itself, changes the criterion used to judge correctness. The critic remains a judge of an assigned task, and the debate judge remains the source of the normative standard. A critic is not an inner critic merely because it is internal to a model family or because its output is available to the actor.

Constitutional AI moves specification into a written constitution and delegates critiques and comparisons to another model. Bai et al. describe a supervised stage of self-critique and revision followed by AI-generated preference data and reinforcement learning from AI feedback [21]. This reduces direct human labels for harmlessness and makes governing principles more legible. Yet the constitution is selected by designers, and the AI feedback model is trained to apply those principles. Constitutional AI is therefore a powerful method for scaling supervision and changing the provenance of labels. It is not evidence that the assistant constructs its own evaluative dimensions or that its history can revise what it treats as worth protecting.

DPO removes the separately trained reward-model and PPO stages under a stated preference model. Rafailov et al. show that, for a KL-constrained objective with Bradley-Terry preferences, the optimal policy can be represented by a log ratio between the policy and a reference model [22]. DPO then fits this implicit reward with a classification loss. Eliminating an explicit reward model does not eliminate the preference assumptions, the reference policy or the fixed objective. DPO is a different parameterization of preference optimization, not a mechanism for constructing an evaluator.

IRL makes the objective an inference target, but underdetermination remains central. Ng and Russell characterize reward functions consistent with an observed optimal policy [23]. Inferring a compatible reward can support apprenticeship and transfer when the assumptions hold. It does not establish that the demonstrator or learner has a causally self-updating evaluator. The inferred reward is still a model of behaviour under a chosen representation and optimality assumption. Preference-based policy iteration makes a related move with qualitative rankings [24]. These methods identify or fit a criterion from evidence. They do not show that the agent learns when to create, compose or revise criteria.

The proposed target is consequently more demanding than any one of these feedback mechanisms. A candidate evaluator must have persistent state, action-contingent causal coupling, multi-timescale feedback and history-dependent changes in criterion selection. The decisive test is a matched-budget incremental comparison. Hold actor and evaluator parameters, optimization steps, tokens, feedback frequency, latency, interaction time and privileged observations fixed. When neural data are used, also match acquisition time, calibration burden, hardware and participant burden, and block any post-outcome leakage. Let \(C\) be a fixed-criterion control selected on a validation split and frozen before confirmatory testing. “Strongest” means the best validation control under this pre-registered selection rule, not a post-hoc winner. Compare the candidate with this control assembled from reward models, process reward models, critique or debate protocols, Constitutional AI, DPO, IRL and preference learning. Score held-out tasks that require priority shifts, conflict resolution and consequences that alter an internal state. Let U be held-out utility and B the full budget. The evaluator claim requires \(\Delta U_{\mathrm{eval}}=U(E\mid B)-U(C\mid B)>0\) with a pre-registered effect size and confidence interval. It must survive synthetic-feedback, historical-replay and evaluator-distillation controls. Criterion revision is a separate confirmatory endpoint. On a priority-switch task, forecasts, outcomes and current observations are held fixed, and \(C_{\mathrm{sel}}\) is the difference in the probability of the registered priority choice between a criterion-state intervention and a sham intervention. Prediction score, latency and task utility are reported as separate endpoints. Intervening on evaluator state should change criterion selection, and the effect should transfer across sessions or embodiments when that transfer is part of the claim. Better optimization of a fixed score is a feedback gain. Evaluator construction begins only when the criterion itself changes causally and usefully under matched budgets.

### Candidate brain-internal variables and the identification boundary

The phrase brain-internal prior should refer to a candidate variable, a measurement model and a failure test. It should not be used as a synonym for any neural signal that correlates with a choice. The candidate set in this Perspective has eight families. They are interoceptive prediction error, conflict and control demand, uncertainty or precision, a context-dependent posterior over active goals, an expected error trajectory for future outcomes, deviation from a social reference state, commitment or attachment state and fatigue or resource reserve. A behavioural label can omit each variable because the same overt action can be produced by different internal states, because rejected counterfactuals are not recorded or because a compensatory policy can hide an accumulating deficit.

Interoceptive predictive processing motivates the first family, but it does not identify every prediction error with emotion or value [25–26]. Somatic-marker work motivates body-related biasing signals in decision-making [27–28], while the Iowa Gambling Task has competing interpretations involving explicit knowledge, task structure and learning dynamics [29–32]. Measures of interoceptive accuracy, sensibility and awareness are empirically dissociable, so a self-report or heartbeat task cannot be treated as a unitary body-state variable [33]. Conflict monitoring provides a model for a control-demand signal, but conflict, surprise, difficulty and motor preparation require matched controls [34]. Pupil and autonomic signals can index arousal or neuromodulation, but they are not unique readouts of locus-coeruleus activity [35–36]. Social-homeostasis proposals provide candidate reference variables for social connection [37–38], but do not establish a universal set point.

For each candidate, the minimal evidence ladder is the same. First, a decoder must predict a held-out target without post-outcome leakage. Second, the signal must add information beyond behaviour, context and peripheral physiology. Third, a controlled intervention must change criterion selection or action timing. Fourth, the result must transfer to new sessions, people or tasks if generality is claimed. A failure at any level narrows the interpretation. A neural signal may remain a useful measurement channel without being an inner critic. The full variable cards, measurement options and failure modes are given in Appendix D.

### The inner critic is the evaluator after closure breaks

An inner critic should not be treated as a homunculus. It is a functional architecture with five properties. It has a persistent internal state. Actions have causal consequences for that state through bodily or environmental effects. The evaluator emits feedback at multiple timescales, including signals that precede terminal success. The actor can use the feedback without consulting a live external judge. The evaluator exhibits normative plasticity, meaning that history can change what it treats as worth protecting without turning it into an arbitrary external reward model.

Here, a live signal is a feedback trajectory generated during the current episode. A live judge is an external evaluator consulted during that episode. The LIVE-CAT condition in Appendix C is the former and does not imply the latter.

These criteria distinguish familiar components. A reward model estimates a score for an output. A value function, including an actor–critic value head, estimates expected return under a specified criterion. A world model predicts consequences. An external critic evaluates experiments from outside the actor. An inner critic participates in forming and updating the criterion itself. **The critic is not the inner critic because it is inside the network. It is the inner critic when the system’s own history changes what the critic treats as worth protecting.**

ENPIRE is a useful reference point because it demonstrates how physical autoresearch can be organized around robot fleets, coding agents, resets and external evaluation [39]. The project page reports multi-agent scaling and a pass@8 metric. These results show an external evaluator scaffold. They do not show that the robot has developed a self-maintaining value system. The decisive comparison is external evaluator versus distilled critic versus body-coupled evaluator under matched interaction and compute budgets.

A sufficiently rich value function might approximate an evaluator’s behaviour. That possibility is not a defeat. It is the correct control. If a distilled critic matches a body-coupled evaluator across tasks, then biological or brain-derived access adds no measured advantage for the tested capability. If it fails specifically when priorities must revise under history and context, the failure identifies the missing normative plasticity.

Figure 3 makes the distinction observable in an instrumented agent by separating the consequences it expects from the consequences it prefers.

![Two diagrams yield the same switch from delivery to recharging. A forecast moves in one and an indifference line rotates in the other. A controlled comparison freezes or updates priorities.](figures/fig3_criterion_intervention.png)

**Figure 3. Two ways to reverse a choice.** Each point gives the expected punctuality and reserve for one option. Each line joins outcomes that the courier ranks equally with recharging first. In A, a new forecast for delivering first crosses the fixed line. In B, both forecasts stay fixed, but giving greater weight to reserve rotates the line past the delivery point. Both changes favour charging first. C holds the described outcomes and context fixed and tests whether freezing priority updates during experience abolishes the later reversal on new routes. Any finite collection of rankings also admits a sufficiently flexible fixed rule over histories. The coordinates are illustrative.

### Interoception and somatic markers motivate a fast control signal

Interoceptive predictive-processing accounts describe regulation as a process in which internal-state predictions, sensory errors and actions interact across a hierarchy [25–26]. Constructed-emotion theory places affective categories within predictive and conceptual processes rather than treating them as a fixed list of universal modules [26]. Somatic-marker theories propose that body-related signals can bias future choice and help an organism evaluate consequences before slow deliberation is complete [27]. In this Perspective, these frameworks motivate a candidate fast readout that could narrow a search space before a long planning loop finishes. This is a synthesis and engineering hypothesis, not a finding established by any one of the cited theories.

The Iowa Gambling Task remains useful precisely because its interpretation is contested. Anticipatory skin-conductance findings and lesion evidence have been interpreted as evidence that bodily signals precede explicit verbal knowledge. Later analyses questioned how strongly the task demonstrates unconscious knowledge or future simulation [22–25]. The engineering lesson is narrower. A body-coupled signal may provide an early, action-relevant constraint. To establish this, an experiment must separate awareness, arousal, motor preparation and task difficulty, and then show that manipulating the signal changes subsequent choices.

A formal proposal is that affective valence tracks the trajectory of an internal prediction error rather than its instantaneous value. Candidate models can compare error magnitude, first difference, second difference and context-dependent attribution. This is a hypothesis, not an implication of Barrett’s framework. Its value lies in making the claim testable against models that use only error magnitude or only categorical labels.

Social homeostasis offers another extension, but not an identity claim. Human social isolation can recruit motivational and midbrain responses that resemble aspects of hunger-related craving [37–38]. Such findings support the idea that social variables can become regulated needs. They do not show that social pain is simply higher-level hunger or that self-realization is already a measurable homeostatic variable. The open problem is to identify which social variables are controlled, how their reference states are formed and how their conflicts are represented.

Table 2 identifies the evidence that would be needed to extend drive reduction from a regulated bodily variable to a lasting commitment.

**Table 2. What would count as regulation in different domains?**

| Candidate domain | What is grounded | What remains to be shown |
|---|---|---|
| Metabolic regulation | HRRL specifies a reference state and assigns reward to a reduction in deviation [2,6]. | Identify the regulated variable and reference independently. Test whether a perturbation elicits compensatory action. |
| Social contact | After acute isolation, midbrain responses to social cues and reported craving provide evidence of social motivation [38]. | Estimate an individual reference for contact and test whether corrective behaviour tracks deviation from it across contexts. |
| Commitments and aspirations | A promise defines observable outcomes, such as keeping or missing a handoff. Self-realization has no comparable reference variable specified here. | Hold instructions and forecasts fixed. Test whether consequences of an earlier commitment change later trade-offs. Generalization to aspirations remains open. |

### Three application stress tests for an inner critic

The value of an inner critic should be judged by the failure modes it repairs. Three application domains expose different temporal requirements. They are hypotheses about computation, not consequences already proved by somatic-marker theory, neuromodulation or agentic robot systems.

Figure 4 puts the three tests on one journey. Choosing a route, learning from its cost and deciding when to ask for a new handoff time can succeed or fail independently.

![A fork offers a steep route and a charging detour. Three experiments compare planning latency, learning across routes and timing of a rescheduling request.](figures/fig4_delivery_decisions.png)

**Figure 4. Three uses of feedback on one delivery.** Figure 4 is the application view of the courier scenario introduced in Figure 1. A, B and C are parallel stress tests, not one causal chain. A asks whether a signal speeds planning at matched safety and delivery success, with the planner given the same observations and forecasts. B compares action-contingent reserve readings with replay when learning from a trip. C compares risk-triggered requests with scheduled checks at matched checking and interruption costs. The ticks mark sampling opportunities. The dashed line denotes communication en route. Each experiment has a different endpoint. A fixed goal could support improvements on all three, so a claim of goal construction also requires the criterion test in Figure 3. The complete protocol adds synthetic, yoked, shuffled, user-triggered and random-trigger controls; this figure is a conceptual application map, not the protocol itself.

#### Fast action selection and the reasoning–action gap

Patients with ventromedial prefrontal damage can retain relatively intact formal intelligence while showing severe real-world decision impairment and absent or altered anticipatory physiological responses in gambling paradigms [7,22–25,40]. The somatic-marker interpretation is that body-related states bias the evaluation of future options before explicit deliberation is complete. The evidence is contested. Alternative analyses show that participants may possess more explicit task knowledge than the original Iowa Gambling Task interpretation assumed [29–30], and the task does not by itself establish unconscious future simulation.

The engineering hypothesis is narrower and stronger than the metaphor. A body-coupled trajectory may prune or reweight action candidates before a slower planner evaluates them. The stronger conjecture is that this compression could allow a deliberative planner to operate at a latency usually associated with fast control. It does not imply that deliberation becomes reflexive. It predicts a measurable reduction in candidate-set entropy or planning latency under matched task difficulty, while preserving calibration under distribution shift.

The corresponding failure mode in an artificial agent would be deliberative non-termination or repeated reconsideration rather than a simple lack of knowledge. The agent may represent the consequences of several actions and still fail to convert that representation into a timely embodied choice. This is a computational interpretation of the clinical pattern, not a claim that the patient cases literally instantiate an AI system-2 failure.

A minimum test should compare a planner-only policy, the same planner with a physiological trajectory, the same planner with a synthetic trajectory matched for dimensionality and noise, and a shuffled-signal control. The benchmark should measure end-to-end latency, action entropy, safety violations, transfer to unseen perturbations and calibration. A bodily signal earns a causal claim only if intervention on that signal changes action selection and the effect exceeds synthetic and shuffled controls.

#### Dense, action-contingent feedback for learning in the physical world

Terminal success labels are often sparse and delayed in long-horizon reinforcement-learning tasks [8]. A candidate inner critic could expose temporally structured feedback that tracks how an action changes internal constraints before an external task has visibly succeeded or failed. This may make learning more sample-efficient in an open physical world. The relevant property is not signal density alone. Dense signals can encode shortcuts, amplify measurement artefacts or create new reward-hacking channels. The claim is that action-contingent trajectories can preserve causal consequences over multiple timescales and thereby reduce the credit-assignment burden.

Let \(y_k\) denote externally verified outcomes that arrive at irregular times \(t_k\), and let \(c_t\) denote an inner-critic trajectory available at a finer temporal scale. Temporal density is the number of informative updates per unit time. Spatial coverage is the fraction of decision-relevant state–action regions for which the signal is calibrated. Effective horizon is the interval over which the evaluator retains an action-dependent trace. A candidate inner critic is useful when it provides a lower-variance estimate of downstream consequences without destroying delayed credit assignment. The key causal quantity is sensitivity

\[
G_{t,\ell}=\frac{\partial \hat V_{t+\ell}}{\partial a_t},
\]

estimated through intervention or controlled counterfactuals, where \(\hat V\) denotes predicted downstream value under the current evaluator. If \(G_{t,\ell}\) is absent, the signal may be correlated monitoring rather than an evaluator.

Construct a delayed-reward benchmark with irreversible hazards and multiple valid strategies. Compare terminal outcomes, engineered dense shaping, a learned synthetic trajectory critic and a body- or brain-derived trajectory signal accessed through a generic neural interface. Match compute, interaction, data and privileged information. Evaluate long-horizon success, regret, calibration, transfer across dynamics, reward hacking, update density, effective horizon and causal sensitivity. The neural-interface condition earns an incremental claim only if it improves held-out transfer or recovery after the synthetic trajectory control has been matched for bandwidth and noise.

This experiment separates two claims that are often conflated. A denser signal may improve optimization because it supplies more labels. An inner critic adds something stronger if its state changes as a consequence of the agent’s trajectory and changes which outcomes it protects under context shifts. The first is a credit-assignment result. The second is a goal-construction result.

#### Proactive long-horizon agents

A common engineering implementation of agent proactiveness uses scheduled prompts, periodic self-checks, timers or event rules. These mechanisms create activity, but they do not by themselves show that the agent has an endogenous estimate of when an objective is at risk. Biological arousal systems provide a candidate inspiration. Locus-coeruleus–norepinephrine circuits are implicated in arousal, attention, adaptive gain and uncertainty-related modulation [35]. They should not be identified with a biological scheduler or an inner critic.

An operational definition of proactive behaviour is that an agent initiates evaluation or action when its internal estimate of future constraint violation, opportunity cost or evaluator drift crosses a threshold. Let \(q_t=P(\text{future evaluator violation}\mid h_t)\). An initiation occurs when the expected utility of acting, including information gain and interruption cost, exceeds a threshold. This reframes the problem from “wake up every \(T\) seconds” to event-triggered control under a changing evaluator. The neural analogy motivates the architecture. It does not validate the mapping.

A minimum test should compare fixed-heartbeat prompting, user-triggered prompting, random-trigger prompting and event-triggered initiation driven by a learned evaluator state. Use long-horizon tasks with hidden deadlines, changing priorities and expiring opportunities. Measure useful initiations, false alarms, missed opportunities, interruption cost, task completion and calibration of predicted future risk. The proactive-value claim is supported only if event-triggered initiation improves held-out timing and priority shifts without increasing harmful or unwanted interventions.

Across these applications, the proposed inner critic spans three timescales. Fast body-coupled trajectories may constrain action from milliseconds to seconds. Internalized evaluators may preserve consequences from seconds to minutes. Event-triggered value estimates may organize activity from minutes to hours. The common claim is that temporal continuity and causal coupling can reduce dependence on external, sparse and delayed supervision. The common falsifier is that matched synthetic or distilled evaluators perform equally well under equal information, compute and interaction budgets.

### Evaluator scaling is a proposed research programme

Parameter scaling measures capacity. Data scaling measures experience. We propose evaluator scaling as an additional experimental axis. Let evaluator dimensionality (d) denote the number of separable value-relevant variables, bandwidth (b) the rate at which feedback changes and horizon (H) the duration over which consequences remain represented. The symbol \(\kappa\) is a typed registry rather than one universal scalar. Its structural member \(\kappa_{\mathrm{path}}\) counts an identified action–evaluator-state–outcome path, whereas \(\kappa_{\mathrm{lag}}\) and \(\kappa_{\mathrm{info}}\) quantify persistence and information at registered lags. The proposed descriptor is

\[
\mathcal{E}=(d,b,H,\kappa).
\]

The hypothesis is that long-horizon transfer improves only when these properties are adequate for the task. This is not an established scaling law. It could be a relabelling of extra supervision or privileged information. The test is to construct evaluator families with matched parameter counts, interaction budgets and information access, vary one property at a time, pre-register functional forms and compare against null models. A null result is evidence against the proposed axis. A positive result must replicate across tasks, embodiments and laboratories.

This proposal also clarifies what brain-internal prior data would have to add. They would not matter merely because they produce more channels. They would matter if they preserve action-dependent trajectories that remain useful when the task changes, reveal objective-forming variables that behaviour does not expose or provide causal leverage over goal selection. The relevant quantity is not the volume of neural data. It is the causal depth and temporal structure of the evaluator’s feedback.

### A neural-interface research roadmap

The near-term stage should use peripheral physiology and passive EEG as uncertain auxiliary trajectories. The immediate objective is not to claim intrinsic value. It is to build calibrated predictors, quantify incremental information beyond behaviour and context and determine whether any gain transfers across sessions. The deployment target is adaptive interaction with conservative privacy, revocable consent and explicit uncertainty.

Figure 5 connects the proposed scaling variables to decisions about whether a feedback channel merits further study.

![Four controlled manipulations vary the properties of an evaluator. Evidence at measurement, intervention and transfer stages determines the next research decision.](figures/fig5_evaluator_experiments.png)

**Figure 5. Experiments for evaluator scaling and decisions about neural feedback.** Figure 5 is the intervention, evaluator-property and go-or-stop panel, whereas Figure 2 separates information gain from training benefit. In this caption, a live signal is generated during the current episode and a live judge is an external evaluator consulted during that episode; LIVE-CAT is the former and does not imply the latter. The left column varies evaluator properties under matched budgets. Faster sampling can repeat the same information, so measure the independent predictive information delivered per unit time. A trace may last longer while carrying the effect through the same number of links. Test depth by bypassing an intermediate dependence within the evaluator at matched delay and predictive quality. The right column gives a decision for each research stage. A channel that helps with prediction can remain useful for measurement even if intervening on it yields no additional task benefit. The stages are conditional proposals.

The next stage should combine non-invasive neural measures with task and physiological variables, then introduce causal perturbation where scientifically and ethically justified. The decisive questions are whether neural-interface feedback changes policy behaviour, whether it improves long-horizon goal selection and whether the effect survives a synthetic-feedback control. Public benchmarks should report calibration, cross-person transfer, distribution shift, reward hacking and the difference between monitoring and training use.

A higher-fidelity stage can examine clinically justified neural interfaces where they are already appropriate for human research. The stage should be defined by evidence requirements rather than by a hardware destination. A pass criterion is a reproducible objective-forming variable, meaning a variable whose intervention changes goal selection or criterion formation, together with causal controllability and a benefit over non-neural controls. A stop criterion is any indication that apparent improvement is explained by measurement artefacts, loss of signal responsiveness, instability, privacy violations or failure to transfer.

If matched experiments show that symbolic interaction and behavioural supervision cannot recover transferable brain-internal priors, neural interfaces may become a necessary access layer. That is a scientific conclusion to be earned, not an implementation recommendation. The substrate, device architecture and industrial route remain open until the information and causal claims are established.

### Conclusion

The central limitation exposed by the reward-centric formulation is not that its scalar is too crude. It is that the source of relevance sits outside the learning loop. Open-world autonomy makes that source endogenous. The agent must learn what it is regulating, which conflicts matter and how its own history changes the answer.

HRRL gives a first mathematical foothold by showing how internal deviation can become reward-like. RLHB and RLbF identify a possible measurement route for brain-internal priors, but their present status is proposal-level. Interoception and somatic-marker theories offer candidate mechanisms for fast, body-coupled control signals, but neither proves that a neural signal is a value function. The inner critic is the evaluator after objective closure breaks. It is persistent, causally coupled, multi-timescale and normatively plastic.

The next frontier is therefore evaluator construction. If neural interfaces are required to observe the missing variables, they will become a scientific necessity before they become an engineering recommendation. The decisive experiment is whether an evaluator formed from such signals supports goal construction and transfer that fixed rewards, learned reward models and external critics cannot match.

> **You are not adding emotion to an LLM. You are testing whether its evaluator can acquire a body whose state changes because of what the agent does.**

### Appendix A. Minimal model for separating criterion updates from forecast updates

The purpose of this appendix is to make the central distinction executable. Consider two routes with expected punctuality and reserve \(y_{i,t}=(p_{i,t},r_{i,t})\). Let \(\alpha_t\) be the criterion weight placed on reserve. The route utility is
\[
U_{i,t}=(1-\alpha_t)\hat p_{i,t}+\alpha_t\hat r_{i,t},
\qquad a_t=\arg\max_i U_{i,t}.
\]
The fixed-scalar model \(M_0\) holds \(\alpha_t=\alpha_0\) and forecasts fixed. The forecast-only model \(M_1\) holds \(\alpha_t=\alpha_0\) and updates the selected route's forecast with a prediction-error rule. The criterion-only model \(M_2\) holds forecasts fixed and updates \(\alpha_t\) after a registered commitment event. The coupled model \(M_3\) updates both quantities. A risk-sensitive forecast model \(M_4\) changes the forecast and variance estimate while keeping the criterion fixed.

The simulation uses a common latent outcome table, a fixed random seed of 1729 and 60 episodes per condition. In the criterion-shift condition, an intervention changes the registered commitment signal from 0.15 to 0.75 while expected route outcomes remain the same. In the forecast-shift condition, the expected outcome of route A changes while the criterion signal remains unchanged. The script, CSV outputs and figures are in the reproducibility package.

In the criterion-shift condition, \(M_2\) and \(M_3\) reverse from route A to route B for the first time at episode 9 and switch twice. \(M_0\), \(M_1\) and \(M_4\) do not reverse. In the forecast-shift condition, \(M_1\), \(M_3\) and \(M_4\) reverse at episodes 29, 29 and 28 respectively, while \(M_0\) and \(M_2\) do not reverse. These are deterministic outputs of the toy simulation, not measurements from an agent or a person. The small regret difference between \(M_2\) and \(M_3\) in the criterion-shift condition is caused by the added forecast noise in the coupled model and is not evidence that one mechanism is generally better.

The criterion-versus-forecast distinction is an algebraic result under the registered same-forecast intervention. The seed of 1729 controls the illustrative outcome draws and is not used as a statistical claim of generalization. The script should be rerun over a declared seed set before any empirical effect size is reported.

The fixed-scalar control cannot reproduce the criterion-shift reversal under the model's intervention because
\[
\Delta U=(1-\alpha_0)(p_A-p_B)+\alpha_0(r_A-r_B)
\]
is constant when forecasts, current observations and \(\alpha_0\) are fixed. This result is conditional. A history-indexed scalar or sufficiently flexible lookup table can reproduce any finite sequence of observed choices. The simulation therefore demonstrates an observable distinction under controlled interventions. It does not identify a unique internal mechanism or prove that a biological or brain-derived evaluator is required.

The fixed-scalar boundary is tested against a control family rather than one numerical scalar in the follow-up protocol. The family includes a context-conditioned fixed rule, a risk-sensitive forecast rule and a history lookup trained on disjoint histories. The claim survives only if the criterion intervention changes rankings on held-out histories while the current outcomes and forecasts remain matched.

The formal model is intentionally minimal. The criterion intervention is externally controlled, so it does not establish action-contingent inner-critic causality. A follow-up test must make the criterion signal depend on a previously verified violation, replay that signal under matched histories and intervene on its state while preserving the external outcomes.

The forecast-only update observes the selected route. A full-information variant should update both route forecasts from the same generated outcome table, while a bandit variant should keep the selected-route feedback. Both variants must be reported before attributing a reversal to criterion state rather than to an observation schedule.

### Appendix B. Operational definition and estimation plan for \(\kappa\)

This appendix defines estimands and a pre-registered estimation plan. It reports no measured \(\kappa\) value in this edition. We report four typed quantities. \(\kappa_{\mathrm{path}}\) is structural causal depth. It counts the longest prespecified chain of action, evaluator-state and outcome nodes that remains connected under intervention. \(\kappa_{\mathrm{lag}}\) is action-effect persistence. It is the longest lag at which an intervention on the action produces a standardized effect above a pre-registered threshold. \(\kappa_{\mathrm{info}}\) is the longest lag at which conditional mutual information between the action and evaluator state remains above a threshold. \(\kappa_{\mathrm{weighted}}\) is the weighted centre of the effect curve. The distinction is necessary because lag persistence can be high in a plant with no evaluator state, while structural depth is undefined when the intermediate evaluator nodes are not measured.

For a fixed history, define
\[
d_\ell=\frac{\left|\mathbb{E}[u_{t+\ell}\mid do(a_t=a)]-\mathbb{E}[u_{t+\ell}\mid do(a_t=a')]\right|}{s_{u,\ell}+\epsilon}.
\]
Given a registered threshold \(\delta\), the estimate is
\[
\kappa_{\mathrm{lag}}(\delta)=\max\{\ell\le L:\mathrm{lowerCI}(d_\ell)>\delta\}.
\]
Here \(s_{u,\ell}\) is the standard deviation of the paired seed-level readout at lag \(\ell\), and bootstrap resampling uses the seed as the block. Lags with insufficient surviving branches are reported as censored. The estimate is a property of the environment, policy, readout, intervention and threshold. It is not a biological depth measure and it is not an established scaling law. We therefore use the registry names \(\kappa_{\mathrm{lag,Acrobot}}\) for the open-loop plant persistence null, \(\kappa_{\mathrm{path,LiveCAT}}\) for the action-to-evaluator-state path in the complete MiniGrid protocol and \(\kappa_{\mathrm{path,Event}}\) for event-triggered proactive tasks. These estimands are not pooled as one scalar.

The proposed long-horizon implementation uses Farama Gymnasium Acrobot-v1 with its registered 500-step limit. Fix the package versions, policy code, action sequence and seeds 0 through 1999. For each valid time \(t\), replay the same action prefix and force two registered actions at \(t\), then restore the same suffix. For each branch compute a future discounted readout
\[
u_k=\frac{1}{W}\sum_{j=0}^{W-1}\gamma^j r_{k+j},
\qquad W\in\{10,20,50\},\quad\gamma=0.99.
\]
Estimate paired effect curves, bootstrap confidence intervals, \(\kappa_{\mathrm{lag,Acrobot}}\) and \(\kappa_{\mathrm{weighted}}\). Repeat the same procedure for a fixed scalar, a prediction-only critic, a synthetic trace and a replay trace. Report censoring from termination, policy-family sensitivity and the dependence on \(W\), \(L\) and \(\delta\). No Acrobot \(\kappa\) value is filled in here because the long-horizon estimate remains a future run. This branch is an external outcome-persistence null. It does not contain a measured evaluator state.

### Appendix C. Complete benchmark protocol for fast action selection

The complete protocol tests whether an action-contingent evaluator trajectory reduces decision latency while preserving safety and calibration. The primary environment is MiniGrid-Dynamic-Obstacles-5x5-v0 with transfer to the 6x6 and 8x8 variants. The smoke-tested environment stack is Python 3.12.10, Gymnasium 0.29.1, MiniGrid 2.3.1 and NumPy 2.5.5. The smoke test only imports, resets and steps the environment. It provides no performance result.

The policy receives the default 7 by 7 by 3 image and a four-dimensional direction encoding. It cannot read the full grid, obstacle coordinates, future random numbers or generator state. A 200-step TimeLimit wrapper is applied to every condition. Training seeds 0–31, validation seeds 32–47, confirmatory seeds 48–95 and out-of-distribution seeds 96–127 are fixed before running. Each test seed uses at least 100 episodes and 10,000 timing decisions. The condition order is assigned by a registered Latin square. The square, its seed-to-row assignment and the episode-level yoke map are frozen in the preregistration before confirmatory training; yoking is a deterministic permutation within the same split and never re-optimized after outcomes are observed.

All conditions use the same actor-critic and PPO budget. The 147 image features and four-dimensional direction encoding are concatenated to a 151-dimensional vector, passed through \(Linear(151,128)+ReLU\), and then through a 128-unit GRU. The four-dimensional candidate assessment channel is passed through \(Linear(4,32)+Tanh\) and concatenated at the registered actor input. PPO uses clip 0.2, discount 0.99, GAE lambda 0.95, rollouts of 128, minibatches of 64, four epochs per batch, Adam learning rate 3e-4, entropy coefficient 0.01, value coefficient 0.5 and gradient norm clipping 0.5. The BASE condition receives a zero-filled four-dimensional channel through the same computation graph.

The live candidate assessment trajectory is
\[
c_t=f_\phi(o_{t-L+1:t},a_{t-L+1:t-1},r_{t-L+1:t-1}), \qquad L=8,
\]
where the frozen encoder uses only deployment-visible observations, actions and immediate feedback. Its four registered channels represent risk, local feasibility, progress and temporal stability. The encoder is trained only on the training split, then frozen. The conditions are BASE, LIVE-CAT, SYN-DIGITAL, YOKED-REPLAY, SHUFFLED and HISTORY-0. SYN-DIGITAL matches dimension, variance, marginal distribution, sampling frequency and autocorrelation with an action-independent AR(1) trace; the AR coefficient, innovation variance and channel covariance are estimated on training episodes and frozen before validation. YOKED-REPLAY takes a trace from another episode through the frozen yoke map. SHUFFLED preserves the marginal trace and update rate while breaking action alignment. HISTORY-0 resets the assessment state on every step. The protocol-specific fixed-criterion control \(C\) is selected on validation from BASE, SYN-DIGITAL, YOKED-REPLAY and HISTORY-0 by utility subject to the registered safety constraint; ties are broken by lower latency and then BASE. The selected label, metric table and tie-break are frozen before confirmatory testing.

For this protocol, \(\kappa_{\mathrm{path,LiveCAT}}\) is estimated on a discrete graph with nodes \(a_t\), \(c_{t+1},\ldots,c_{t+j}\) and the independently measured outcome \(Y_{t+\ell}\). The primary estimand is an open-loop mediator path: the representation intervention replaces \(c_j\) while the current episode history and external outcome generator are held fixed. A separate closed-loop do(\(c_j\)) analysis, in which the intervened evaluator can alter later actions and outcomes, is exploratory and is not pooled with the open-loop estimate. A candidate edge is retained only when an intervention on that edge changes the held-out outcome, the standardized effect exceeds the registered threshold, the confidence interval excludes the null and the action-shuffle permutation fails. The edge family, maximum path length and threshold are frozen before analysis, and Holm correction is applied across the pre-registered edge family. The longest retained contiguous path is the reported structural depth. Replacing a \(c_j\) value with an out-of-support percentile is labelled a representation intervention. It does not establish a biological evaluator mechanism.

The criterion-selection probe is a paired one-step fork at a pre-registered decision time \(t^*\). The observation, forecast state, external outcome generator, action-sampling seed and pre-intervention history are copied between the two branches. The active branch replaces the four-dimensional assessment vector with a training-split reserve-priority vector \(q_{\mathrm{hi}}\) at its registered percentile. The sham branch replaces it with a same-norm, action-independent vector \(q_{\mathrm{sham}}\) generated by a frozen training-split permutation. The percentile, permutation, injection time and number of probes are fixed before validation. \(C_{\mathrm{sel}}\) is the paired difference in reserve-first choice probability. This probe tests criterion selection before future outcomes can diverge.

The primary endpoints are P90 end-to-end decision latency, success under a registered collision constraint and a criterion-selection index \(C_{\mathrm{sel}}\) on priority-switch episodes. \(C_{\mathrm{sel}}\) is the difference in the probability of selecting the registered reserve-first priority between the LIVE-CAT intervention and a sham criterion intervention, with forecasts, current observations and externally generated outcomes held fixed. Secondary endpoints are action-distribution entropy, collision, success and truncation rates, candidate-set entropy, Brier score, calibration error, transfer to 6x6 and 8x8, signal failures and the action-to-outcome sensitivity of the trajectory. The main comparisons are LIVE-CAT minus SYN-DIGITAL and LIVE-CAT minus YOKED-REPLAY. Log latency is analysed with a paired seed-level randomization test using 10,000 label flips and Holm correction across the pre-registered endpoint family. Confidence intervals use paired bootstrap. A mixed-effects model is a pre-registered sensitivity analysis and episode count is not treated as independent sample size.

The seed-level sample size is
\[
n_0=\left\lceil\left(\frac{(z_{1-\alpha/2}+z_{1-\beta})\sigma_d}{\delta}\right)^2\right\rceil,\qquad
n_{\mathrm{alloc}}=\left\lceil\frac{n_0}{1-r}\right\rceil.
\]
Here \(\alpha=0.05\), target power is 0.80, \(\delta\) is the registered minimum difference, \(\sigma_d\) is the paired standard deviation and \(r=0.10\) reserves for missing seeds. A pilot of eight training seeds may estimate \(\sigma_d\) but cannot enter the confirmatory analysis. If that estimate is unstable, 30 test seeds are used as a conservative minimum and precision is labelled limited.

The analysis stops for a condition if collision rate exceeds twice BASE for two consecutive evaluation blocks, if NaNs or environment loops occur, or if fewer than 95 percent of timing decisions are valid. It does not stop on an intermediate p value or effect estimate. The claim is unsupported when the LIVE-CAT confidence interval crosses zero against the synthetic or yoked control, when safety constraints fail or when the action-shuffle null is not rejected. The protocol is a digital pressure test and cannot by itself establish a neural, wetware or LLM capability gain.

### Appendix D. Brain-internal prior variable cards

Each card distinguishes a candidate variable from a decoded signal. A candidate earns a stronger interpretation only when it adds information beyond behaviour and context, survives held-out validation and changes criterion selection under a controlled intervention.

#### Card 1. Interoceptive prediction error

The same report can follow surprise, habituation or an unreported bodily deviation. Measure time-locked cardiac, respiratory and neural features with a generative model. Motion, respiration and reporting bias can mimic the signal. The discriminating test holds overt choice and context fixed while varying bodily prediction error.

#### Card 2. Conflict and control demand

Identical correct actions can occur with different policy competition and monitoring states. Measure EEG, MEG or fMRI with a registered conflict model. Difficulty, surprise and motor preparation are confounds. The test crosses tasks at matched difficulty and response time.

#### Card 3. Uncertainty or precision

The same choice can arise from different volatility estimates and confidence. Measure model-based posterior uncertainty with pupil and autonomic signals. Pupil and skin conductance are not unique neuromodulatory readouts. The test varies volatility independently of expected value and examines information seeking.

#### Card 4. Goal-activation posterior

The same action can satisfy different active motives. Use held-out multivariate decoding across contexts with latent-state model comparison. Flexible decoders can relabel latent states or exploit lexical and motor leakage. The test holds physical outcomes fixed and predicts transfer to a novel task.

#### Card 5. Expected error trajectory

The selected action does not reveal rejected counterfactual futures. Use prospective neural state-space models with post-outcome censoring. Post-hoc decoding can leak later feedback. The test evaluates whether the signal improves counterfactual ranking before the outcome is available.

#### Card 6. Social-reference deviation

Communication behaviour can stay constant while loneliness or perceived rejection changes. Use longitudinal social-context, physiological and neural measures. Acute isolation does not establish a universal set point. The test estimates each person's reference distribution and measures recovery actions.

#### Card 7. Commitment or attachment state

Short-term choices can match while long-horizon conflicts diverge. Use repeated conflict decisions and connectivity models across time. Social desirability and connectivity misinterpretation remain risks. The test introduces controlled conflicts between immediate reward and registered commitments.

#### Card 8. Fatigue or resource reserve

Compensation can maintain current performance before later withdrawal or failure. Use performance, sleep, metabolic and autonomic time series. Motivation, circadian phase and stress are confounds. The test matches current performance, varies prior effort and measures future criterion weighting.

For Cards 1–6, the intervention is a pre-registered priority-switch manipulation with matched outcomes and forecasts. Cards 7–8 use commitment and fatigue conflict tasks. For all eight variables, the measurement plan must include a held-out decoder, a behaviour-plus-context baseline, a synthetic and replay control, a cross-session split and a pre-registered intervention or perturbation. A failure to improve criterion selection leaves the result at the level of monitoring. A positive decoder without causal utility does not establish an inner critic.

### Appendix E. Neural-science interpretation limits

Interoceptive predictive-processing accounts propose that the brain models bodily states, but they do not identify every prediction error with emotion, value or a reward function [25–26]. Somatic-marker accounts propose that body-related states can bias decisions [27–28,31], while the Iowa Gambling Task remains open to alternative interpretations involving explicit knowledge, task structure and learning dynamics [29–30,32]. Interoceptive accuracy, sensibility and awareness are empirically dissociable [33]. Conflict monitoring is a computational hypothesis that requires controls for surprise and task difficulty [34]. Pupil and autonomic measures can index arousal and neuromodulation, but they are not unique readouts of locus-coeruleus activity [35–36]. Social-homeostasis work motivates candidate reference variables for social connection [37–38], but it does not establish a universal social set point. These sources motivate variables and tests. They do not transfer biological labels directly into an artificial evaluator.

## References

1. LeCun, Y. A path towards autonomous machine intelligence. OpenReview position paper (2022). https://openreview.net/pdf?id=BZ5a1r-kVsf

2. Keramati, M. & Gutkin, B. A reinforcement learning theory for homeostatic regulation. Advances in Neural Information Processing Systems 24 (2011). https://papers.nips.cc/paper_files/paper/2011/hash/9778d5d219c5080b9a6a17bef029331c-Abstract.html

3. Donoso, M. A new strategy for artificial intelligence: training foundation models directly on human brain data. arXiv:2601.12053 (2026). https://arxiv.org/abs/2601.12053

4. Kay, E., Furman, D., Kogan, B. & Chiang, K.-J. Reinforcement learning from brain feedback for large language model improvement. Preprints manuscript 202608.1274 (2026). https://www.preprints.org/manuscript/202608.1274

5. Villalobos, P., Ho, A., Sevilla, J., Besiroglu, T., Heim, L. & Hobbhahn, M. Position: Will we run out of data? Limits of LLM scaling based on human-generated data. In Proceedings of the 41st International Conference on Machine Learning 235, 49523–49544 (2024). https://proceedings.mlr.press/v235/villalobos24a.html

6. Keramati, M. & Gutkin, B. Homeostatic reinforcement learning for integrating reward collection and physiological stability. eLife 3, e04811 (2014). https://doi.org/10.7554/eLife.04811

7. Laurencon, H. et al. Continuous time continuous space homeostatic reinforcement learning: towards biological self-autonomous agent. arXiv:2401.08999 (2024). https://arxiv.org/abs/2401.08999

8. Sutton, R. S. & Barto, A. G. Reinforcement Learning: An Introduction. 2nd ed. MIT Press (2018). https://mitpress.mit.edu/9780262039246/reinforcement-learning/

9. Roijers, D. M., Vamplew, P., Whiteson, S. & Dazeley, R. A survey of multi-objective sequential decision-making. Journal of Artificial Intelligence Research 48, 67–113 (2013). https://doi.org/10.1613/jair.3987

10. Achiam, J., Held, D., Tamar, A. & Abbeel, P. Constrained policy optimization. In Proceedings of the 34th International Conference on Machine Learning 70 (2017). https://arxiv.org/abs/1705.10528

11. Christiano, P. F. et al. Deep reinforcement learning from human preferences. In Advances in Neural Information Processing Systems 30 (2017). https://arxiv.org/abs/1706.03741

12. Taniguchi, T., Hirai, Y., Suzuki, M., Murata, S., Horii, T. & Tanaka, K. System 0/1/2/3: Quad-process theory for multitimescale embodied collective cognitive systems. Artificial Life 31, 465–496 (2025). https://doi.org/10.1162/ARTL.a.12

13. Ha, D. & Schmidhuber, J. World models. arXiv:1803.10122 (2018). https://arxiv.org/abs/1803.10122

14. Hoffmann, J. et al. Training compute-optimal large language models. arXiv:2203.15556 (2022). https://doi.org/10.48550/arXiv.2203.15556

15. Stiennon, N. et al. Learning to summarize from human feedback. Advances in Neural Information Processing Systems 33 (2020). https://arxiv.org/abs/2009.01325

16. Ouyang, L. et al. Training language models to follow instructions with human feedback. Advances in Neural Information Processing Systems 35 (2022). https://arxiv.org/abs/2203.02155

17. Gao, L., Schulman, J. & Hilton, J. Scaling laws for reward model overoptimization. arXiv:2210.10760 (2022). https://arxiv.org/abs/2210.10760

18. Lightman, H. et al. Let's verify step by step. International Conference on Learning Representations (2024). https://arxiv.org/abs/2305.20050

19. McAleese, N. et al. LLM critics help catch LLM bugs. arXiv:2407.00215 (2024). https://arxiv.org/abs/2407.00215

20. Irving, G., Christiano, P. & Amodei, D. AI safety via debate. arXiv:1805.00899 (2018). https://arxiv.org/abs/1805.00899

21. Bai, Y. et al. Constitutional AI: harmlessness from AI feedback. arXiv:2212.08073 (2022). https://arxiv.org/abs/2212.08073

22. Rafailov, R. et al. Direct preference optimization: your language model is secretly a reward model. Advances in Neural Information Processing Systems 36 (2023). https://arxiv.org/abs/2305.18290

23. Ng, A. Y. & Russell, S. J. Algorithms for inverse reinforcement learning. In Proceedings of the 17th International Conference on Machine Learning (2000). https://ai.stanford.edu/~ang/papers/icml00-irl.pdf

24. Cheng, W., Färnkranz, J., Hüllermeier, E. & Park, S.-H. Preference-based policy iteration: leveraging preference learning for reinforcement learning. European Conference on Machine Learning and Principles and Practice of Knowledge Discovery in Databases (2011). https://en.cs.uni-paderborn.de/fileadmin-eim/informatik/fg/is/Publications/ecml11_plrl.pdf

25. Barrett, L. F. & Simmons, W. K. Interoceptive predictions in the brain. Nature Reviews Neuroscience 16, 419–429 (2015). https://doi.org/10.1038/nrn3950

26. Barrett, L. F. The theory of constructed emotion: an active inference account of interoception and categorization. Social Cognitive and Affective Neuroscience 12, 1–23 (2017). https://doi.org/10.1093/scan/nsw154

27. Damasio, A. The somatic marker hypothesis and the possible functions of the prefrontal cortex. Philosophical Transactions of the Royal Society B 351, 1413–1420 (1996). https://doi.org/10.1098/rstb.1996.0125

28. Bechara, A., Tranel, D., Damasio, H. & Damasio, A. R. Failure to respond autonomically to anticipated future outcomes following damage to prefrontal cortex. Cerebral Cortex 6, 215–225 (1996). https://doi.org/10.1093/cercor/6.2.215

29. Maia, T. V. & McClelland, J. L. A reexamination of the evidence for the somatic marker hypothesis. Proceedings of the National Academy of Sciences 101, 16075–16080 (2004). https://doi.org/10.1073/pnas.0406666101

30. Colombetti, G. The somatic marker hypotheses, and what the Iowa Gambling Task does and does not show. British Journal for the Philosophy of Science 59, 51–71 (2008). https://doi.org/10.1093/bjps/axm045

31. Bechara, A., Damasio, H., Tranel, D. & Damasio, A. R. Deciding advantageously before knowing the advantageous strategy. Science 275, 1293–1295 (1997). https://doi.org/10.1126/science.275.5304.1293

32. Dunn, B. D., Dalgleish, T. & Lawrence, A. D. The somatic marker hypothesis: a critical evaluation. Neuroscience and Biobehavioral Reviews 30, 239–271 (2006). https://doi.org/10.1016/j.neubiorev.2005.07.001

33. Garfinkel, S. N., Seth, A. K., Barrett, A. B., Suzuki, K. & Critchley, H. D. Knowing your own heart: distinguishing interoceptive accuracy from interoceptive awareness. Biological Psychology 104, 65–74 (2015). https://doi.org/10.1016/j.biopsycho.2014.11.004

34. Botvinick, M. M. et al. Conflict monitoring and cognitive control. Psychological Review 108, 624–652 (2001). https://doi.org/10.1037/0033-295X.108.3.624

35. Aston-Jones, G. & Cohen, J. D. An integrative theory of locus coeruleus–norepinephrine function: adaptive gain and optimal performance. Annual Review of Neuroscience 28, 403–450 (2005). https://doi.org/10.1146/annurev.neuro.28.061604.135709

36. Reimer, J. et al. Pupil fluctuations track rapid changes in adrenergic and cholinergic activity in cortex. Nature Communications 7, 13289 (2016). https://doi.org/10.1038/ncomms13289

37. Matthews, G. A. & Tye, K. M. Neural mechanisms of social homeostasis. Annals of the New York Academy of Sciences 1457, 5–25 (2019). https://doi.org/10.1111/nyas.14016

38. Tomova, L. et al. Acute social isolation evokes midbrain craving responses similar to hunger. Nature Neuroscience 23, 1597–1605 (2020). https://doi.org/10.1038/s41593-020-00742-z

39. Xiao, W. et al. ENPIRE: agentic robot policy self-improvement in the real world. NVIDIA GEAR project page, accepted to CoRL 2026. https://research.nvidia.com/labs/gear/enpire/

40. Bechara, A., Tranel, D. & Damasio, H. Characterization of the decision-making deficit of patients with ventromedial prefrontal cortex lesions. Brain 123, 2189–2202 (2000). https://doi.org/10.1093/brain/123.11.2189
