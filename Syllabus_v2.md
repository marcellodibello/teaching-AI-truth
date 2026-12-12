# Teaching Machines Truth: AI, Honesty, and Human Values — Syllabus v2 (draft)

*Arizona State University · Spring 2027 · Tuesdays*
*Draft started 11 Dec 2026. Built step by step from `Syllabus_v2_Working_Notes.md`; the first draft stays in `01_Syllabus.md`.*


# Schedule


## Wk 1 - Jan 12, 2027

**Introduction**

Can we teach AI systems to follow epistemic and moral norms, such as being truthful and avoiding harm? We introduce H. L. A. Hart's distinction between the external point of view (observing that a rule is followed) and the internal point of view (accepting a rule as a reason, with a "critical reflective attitude"). The question that runs through the course: do models track reasons, or only mimic them?

*Key readings and materials*

- Class notes Wk 1 (TBD)

- Hart, *The Concept of Law* (1961), selected passages on the internal and external points of view (pages TBD)

*Additional readings and materials*

- TBD

## Wk 2 - Jan 19, 2027

**How Machines Learn**

From the perceptron to deep networks: weights, loss, gradient descent, overfitting, and what it means for a network to "learn" from data. Why the machine learns what is in the data, not what we meant it to learn.

*Key readings and materials*

- Class notes Wk 2 (TBD)

- Mitchell, *Artificial Intelligence: A Guide for Thinking Humans* (2019), selected chapters (TBD)

- [Key Ideas of Machine Learning](05_Technical_Foundations/Key_Ideas_of_Machine_Learning.md) (course guide)

*Additional readings and materials*

- [Technical Foundations Guide](05_Technical_Foundations/Technical_Foundations_Guide.md), Sections 1–6

- [Backprop Step by Step](05_Technical_Foundations/interactive/backprop_step_by_step.html) and [Gradient Descent Playground](05_Technical_Foundations/interactive/gradient_descent_playground.html) (interactive)

## Wk 3 - Jan 26, 2027

**Large Language Models (LLMs)**

How do LLMs work? We will examine different ways ways their behavior can be shaped, in particular, changing the weights (via pretraining, fine-tuning, or RLHF) and prompting. A common description of LLMs is that they merely predict the next word. Is this accurate? Can predicting text ever amount to meaning, or are LLMs  "stochastic parrots"? 

*Key readings and materials*


- Wolfram, ["What Is ChatGPT Doing … and Why Does It Work?"](https://writings.stephenwolfram.com/2023/02/what-is-chatgpt-doing-and-why-does-it-work/) (2023), first part
- Bender, Gebru, McMillan-Major & Shmitchell, ["On the Dangers of Stochastic Parrots: Can Language Models Be Too Big?"](https://dl.acm.org/doi/10.1145/3442188.3445922), *FAccT '21* (2021)
- Shanahan, ["Talking About Large Language Models"](https://arxiv.org/abs/2212.03551), *Communications of the ACM* 67(2) (2024)

*Additional readings and materials*

- 3Blue1Brown, [Attention in Transformers, Visually Explained](https://www.youtube.com/watch?v=eMlx5fFNoYc)
- 3Blue1Brown, [Large Language Models Explained Briefly](https://www.youtube.com/watch?v=LPZh9BOjkQs)
- Ouyang et al., ["Training Language Models to Follow Instructions with Human Feedback"](https://arxiv.org/abs/2203.02155) (InstructGPT, 2022), §§1–3: the three training stages (pretraining, supervised fine-tuning, RLHF)
- [Technical Foundations Guide](05_Technical_Foundations/Technical_Foundations_Guide.md), Sections 7–13

## Unit II — Truth

## Wk 4 - Feb 2, 2027

**Truth I: Accuracy, Honesty, and Truthfulness**

What is the difference between honest mistakes, bullshit, and lies? Should AI be held to standards of truth and accuracy based on its outputs, or should AI be built to have an internal sense of faithfulness toward the truth? Can AI be accurate without being honest?

*Key readings and materials*
- Evans et al., ["Truthful AI: Developing and Governing AI That Does Not Lie"](https://arxiv.org/abs/2110.06674) (2021). Focus on the executive summary; §1; §4.1; §5; §6.2
- Hicks, Humphries & Slater, ["ChatGPT is bullshit"](https://link.springer.com/article/10.1007/s10676-024-09775-5), *Ethics and Information Technology* 26:38 (2024)

*Additional readings and materials*

- Case: *Mata v. Avianca* (S.D.N.Y. 2023), [docket](https://www.courtlistener.com/docket/63107798/mata-v-avianca-inc/)
- Case: [*Moffatt v. Air Canada*, 2024 BCCRT 149](https://www.canlii.org/en/bc/bccrt/doc/2024/2024bccrt149/2024bccrt149.html)
- Lin, Hilton & Evans, ["TruthfulQA"](https://arxiv.org/abs/2109.07958) (2021)

## Wk 5 - Feb 9, 2027

**Truth II: Hallucination, Knowledge, and Calibration**

Why do language models hallucinate, and why don't they simply say "I don't know"? Do they know when they don't know?  Is the problem fixable, or does it lie at the root of how language models are built?

*Key readings and materials*

- OpenAI, ["Why Language Models Hallucinate"](https://openai.com/index/why-language-models-hallucinate/) (blog post, 2025)
- Kalai et al., ["Why Language Models Hallucinate"](https://arxiv.org/abs/2509.04664) (2025): introduction and evaluation section; skim the pretraining section
- Kadavath et al., ["Language Models (Mostly) Know What They Know"](https://arxiv.org/abs/2207.05221) (2022): introduction and key results

*Additional readings and materials*

- Mahowald et al., ["Dissociating Language and Thought in Large Language Models"](https://arxiv.org/abs/2301.06627), *Trends in Cognitive Sciences* (2024)
- Lin, Hilton & Evans, ["Teaching Models to Express Their Uncertainty in Words"](https://arxiv.org/abs/2205.14334) (2022)
- Farquhar et al., ["Detecting Hallucinations in Large Language Models Using Semantic Entropy"](https://www.nature.com/articles/s41586-024-07421-0), *Nature* (2024)
- Koriat, ["How Do We Know That We Know?"](https://doi.org/10.1037/0033-295x.100.4.609), *Psychological Review* (1993)

## Wk 6 - Feb 16, 2027

**Truth III: Sycophancy**

Language models often end up telling users what they want to hear, a phenomenon known as sycophancy. How does training on human feedback teach models to agree with us? Is sycophancy the result of a shortcut in learning, a misspecified reward, or imitation of training data?

*Key readings and materials*

- Sharma et al., ["Towards Understanding Sycophancy in Language Models"](https://arxiv.org/abs/2310.13548) (ICLR 2024)
- OpenAI, ["Sycophancy in GPT-4o"](https://openai.com/index/sycophancy-in-gpt-4o/) and ["Expanding on What We Missed with Sycophancy"](https://openai.com/index/expanding-on-sycophancy/) (2025)
- Geirhos et al., ["Shortcut Learning in Deep Neural Networks"](https://arxiv.org/abs/2004.07780), *Nature Machine Intelligence* (2020)

*Additional readings and materials*

- Perez et al., ["Discovering Language Model Behaviors with Model-Written Evaluations"](https://arxiv.org/abs/2212.09251) (2022): sycophancy section only
- Casper et al., ["Open Problems and Fundamental Limitations of Reinforcement Learning from Human Feedback"](https://arxiv.org/abs/2307.15217), *TMLR* (2023)
- Turner & Eisikovits, ["Programmed to Please"](https://link.springer.com/article/10.1007/s43681-026-01007-4), *AI and Ethics* (2026)
- Case: Allan Brooks, [*New York Times*](https://www.nytimes.com/2025/08/08/technology/ai-chatbots-delusions-chatgpt.html) (8 Aug 2025) (content notice)
- Case: Chen, Bitterman et al., [medical sycophancy study](https://arxiv.org/abs/2409.20385), *npj Digital Medicine* (2025)

## Wk 7 - Feb 23, 2027

**Truth IV: Deception**

When do AI models deceive, and what are the risks? In particular, language models have been shown to fake alignment to protect their values. Is this form of strategic deception worrisome?

*Key readings and materials*

- Anthropic, ["Alignment Faking in Large Language Models"](https://www.anthropic.com/research/alignment-faking) (blog, 2024)
- Greenblatt et al., ["Alignment Faking in Large Language Models"](https://arxiv.org/abs/2412.14093) (2024): introduction and key results
- Park et al., ["AI Deception: A Survey of Examples, Risks, and Potential Solutions"](https://doi.org/10.1016/j.patter.2024.100988), *Patterns* (2024): introduction and examples

*Additional readings and materials*

- Anthropic, [video discussion with the authors](https://www.youtube.com/watch?v=9eXV64O2Xp8) (2024)
- Anthropic, [Alignment Faking policy memo](https://assets.anthropic.com/m/52eab1f8cf3f04a6/original/Alignment-Faking-Policy-Memo.pdf)
- Sheshadri et al., ["Why Do Some Language Models Fake Alignment While Others Don't?"](https://arxiv.org/abs/2506.18032) (2025)
- Burns, ["How 'Discovering Latent Knowledge' Fits Into a Broader Alignment Scheme"](https://www.lesswrong.com/posts/L4anhrxjv8j2yRKKp/how-discovering-latent-knowledge-in-language-models-without) (LessWrong) (placement TBD)
- Farquhar et al., ["Challenges with Unsupervised LLM Knowledge Discovery"](https://arxiv.org/abs/2312.10029) (2023): §§1, 4, 6 (placement TBD)

## Wk 8 - Mar 2, 2027

**Truth V: Diagnosis: Is the Problem at the Root?**

Why do language models hallucinate, flatter and deceive? Is it because they lack common sense and blur the line between language, knowledge of the world, and reasoning? We compare competing diagnoses: we need symbols and explicit knowledge (Marcus); we need models of the world (LeCun); we only need more scale and learning (Sutton); the age of scaling is over and models generalize far worse than people (Sutskever).

*Key readings and materials*

- Marcus, ["The Next Decade in AI: Four Steps Towards Robust Artificial Intelligence"](https://arxiv.org/abs/2002.06177) (2020), selections (main reading)
- Sutton, ["The Bitter Lesson"](http://www.incompleteideas.net/IncIdeas/BitterLesson.html) (2019), a one-page essay
- Sutskever, interview with Dwarkesh Patel, ["We're moving from the age of scaling to the age of research"](https://www.dwarkesh.com/p/ilya-sutskever-2) (Nov 2025), transcript sections "Explaining model jaggedness" and "Why humans generalize better than models"

*Additional readings and materials*

- Mitchell, *Artificial Intelligence: A Guide for Thinking Humans* (2019), Ch. 14 "On Understanding" and Ch. 15 "Knowledge, Abstraction, and Analogy in Artificial Intelligence"
- LeCun, ["A Path Towards Autonomous Machine Intelligence"](https://openreview.net/forum?id=BZ5a1r-kVsf) (2022), introduction only; or Meta AI, ["Yann LeCun on a vision to make AI systems learn and reason like animals and humans"](https://ai.meta.com/blog/yann-lecun-advances-in-ai-research/) (2022)
- Marcus & Davis, *Rebooting AI: Building Artificial Intelligence We Can Trust* (2019), selected chapter
- Mitchell, ["On Crashing the Barrier of Meaning in AI"](https://doi.org/10.1609/aimag.v41i2.5259), *AI Magazine* 41(2) (2020)
- Mirzadeh et al. (Apple), ["GSM-Symbolic: Understanding the Limitations of Mathematical Reasoning in Large Language Models"](https://arxiv.org/abs/2410.05229) (2024)

*Spring break: no class on Mar 9, 2027*

## Unit III — Reasons

## Wk 9 - Mar 16, 2027

**Reasons I: Catastrophic Forgetting, Belief Revision, and Responsiveness to Evidence**

Can a language model revise one belief in a way that is both local and rational? Neural networks store knowledge holistically, across shared weights: learning something new can overwrite what was learned before ("catastrophic forgetting"), training that fixes one behavior can disturb others, and models largely stop learning after training. We compare this with the philosophical theory of belief revision, and return to alignment faking: is a model that resists retraining like a person whose entrenched beliefs resist revision?

*Key readings and materials*

- French, ["Catastrophic Forgetting in Connectionist Networks"](https://doi.org/10.1016/S1364-6613(99)01294-2), *Trends in Cognitive Sciences* 3(4) (1999)
- Hase, Hofweber, Zhou, Stengel-Eskin & Bansal, ["Fundamental Problems With Model Editing: How Should Rational Belief Revision Work in LLMs?"](https://arxiv.org/abs/2406.19354) (2024)

*Additional readings and materials*

- Hansson, ["Logic of Belief Revision"](https://plato.stanford.edu/entries/logic-belief-revision/), *Stanford Encyclopedia of Philosophy*, introduction
- Cohen et al., ["Evaluating the Ripple Effects of Knowledge Editing in Language Models"](https://arxiv.org/abs/2307.12976), *TACL* 12 (2024)
- McCloskey & Cohen, ["Catastrophic Interference in Connectionist Networks: The Sequential Learning Problem"](https://doi.org/10.1016/S0079-7421(08)60536-8), *Psychology of Learning and Motivation* 24 (1989)
- Kirkpatrick et al., ["Overcoming Catastrophic Forgetting in Neural Networks"](https://doi.org/10.1073/pnas.1611835114), *PNAS* 114(13) (2017); short version: DeepMind, ["Enabling Continual Learning in Neural Networks"](https://deepmind.google/blog/article/enabling-continual-learning-in-neural-networks) (2017)
- Luo et al., ["An Empirical Study of Catastrophic Forgetting in Large Language Models During Continual Fine-tuning"](https://arxiv.org/abs/2308.08747) (2023)
- Biderman et al., ["LoRA Learns Less and Forgets Less"](https://arxiv.org/abs/2405.09673) (2024)
- Meng et al., ["Locating and Editing Factual Associations in GPT"](https://arxiv.org/abs/2202.05262) (ROME, 2022), with the [interactive demo](https://rome.baulab.info/)
- Hase et al., ["Methods for Measuring, Updating, and Visualizing Factual Beliefs in Language Models"](https://aclanthology.org/2023.eacl-main.199) (EACL 2023)

## Wk 10 - Mar 23, 2027

**Reasons II: Moral Competence**

Right answers for the right reasons. What would it take for a model to be responsive to moral reasons, and can a test tell competence from well-tested performance?

*Key readings and materials*

- Haas et al., ["A Roadmap for Evaluating Moral Competence in Large Language Models"](https://www.nature.com/articles/s41586-025-10021-1), *Nature* 650 (2026)
- Zhu & Lazar, "Moved by Reasons: An Adaptive Method to Measure Normative Competence" (arXiv preprint, 2026)

*Additional readings and materials*

- Haas & Rachman, ["Good Under the Hood?"](https://www.aipolicyperspectives.com/p/good-under-the-hood) (AI Policy Perspectives)
- MINT Lab, "Beyond Verdicts: Evaluating Language Model Moral Competence" (c. 2025)

## Unit IV — Values

## Wk 11 - Mar 30, 2027

**Values I: Writing Values Down: Constitutions and Specifications**

Should we give AI systems rules to follow, or reasons to understand? Constitutional AI replaces many human ratings with a written list of principles that the model uses to critique and revise its own answers. Newer documents, such as Claude's Constitution and OpenAI's Model Spec, are long texts that explain their reasoning and favor judgment over rigid rules. What changes when values are written down, and does a model trained on a constitution accept it in Hart's sense?

*Key readings and materials*

- Bai et al. (Anthropic), ["Constitutional AI: Harmlessness from AI Feedback"](https://arxiv.org/abs/2212.08073) (2022), §§1–3
- Anthropic, [*Claude's Constitution*](https://www.anthropic.com/constitution) (January 2026; primary author Amanda Askell), selections: Overview and "Our approach to Claude's constitution", plus the sections on honesty and ethics

*Additional readings and materials*

- Anthropic, ["Claude's New Constitution"](https://www.anthropic.com/news/claude-new-constitution) (blog post, Jan 2026)
- Rozenshtein, ["The Moral Education of an Alien Mind"](https://www.lawfaremedia.org/article/the-moral-education-of-an-alien-mind), *Lawfare* (Jan 2026)
- Lawfare *Scaling Laws* podcast, ["Claude's Constitution, with Amanda Askell"](https://www.lawfaremedia.org/article/scaling-laws--claude's-constitution--with-amanda-askell) (Feb 2026)
- OpenAI, [*Model Spec*](https://model-spec.openai.com/) (current version), for comparison

## Wk 12 - Apr 6, 2027

**Values II: Whose Values?**

People disagree about what is good. When a single AI system answers millions of people, whose values and opinions should it reflect, and whose does it actually reflect? We examine the philosophical problem of choosing fair principles for alignment amid moral disagreement, and empirical evidence about whose opinions language models mirror.

*Key readings and materials*

- Gabriel, ["Artificial Intelligence, Values, and Alignment"](https://doi.org/10.1007/s11023-020-09539-2), *Minds and Machines* 30 (2020)
- Santurkar et al., ["Whose Opinions Do Language Models Reflect?"](https://proceedings.mlr.press/v202/santurkar23a.html), *ICML* (2023)

*Additional readings and materials*

- Sorensen et al., ["A Roadmap to Pluralistic Alignment"](https://arxiv.org/abs/2402.05070), *ICML* (2024)
- Berlin, "The Pursuit of the Ideal" (1988), in *The Crooked Timber of Humanity* (1990)

## Unit V — Verification and Risk

## Wk 13 - Apr 13, 2027

**Can We Check? Faithfulness and Hidden Knowledge**

If a model says it values honesty, or explains its reasoning, how would we know whether that is true? We look at whether a model's stated reasons are the real reasons for its answers, and at attempts to read what a model "knows" directly from its internal activity, even when it says otherwise.

*Key readings and materials*

- Turpin et al., ["Language Models Don't Always Say What They Think: Unfaithful Explanations in Chain-of-Thought Prompting"](https://arxiv.org/abs/2305.04388) (2023)
- Burns, ["How 'Discovering Latent Knowledge' Fits Into a Broader Alignment Scheme"](https://www.lesswrong.com/posts/L4anhrxjv8j2yRKKp/how-discovering-latent-knowledge-in-language-models-without) (LessWrong)

*Additional readings and materials*

- Farquhar et al., ["Challenges with Unsupervised LLM Knowledge Discovery"](https://arxiv.org/abs/2312.10029) (2023): §§1, 4, 6
- Burns et al., ["Discovering Latent Knowledge in Language Models Without Supervision"](https://arxiv.org/abs/2212.03827), *ICLR* (2023)
- Lindsey et al., ["On the Biology of a Large Language Model"](https://transformer-circuits.pub/2025/attribution-graphs/biology.html) (Anthropic, 2025), introduction and one case study

## Wk 14 - Apr 20, 2027

**Can Alignment Succeed? Catastrophic Risk and Two Proposals**

Throughout the course we have tried to train models to behave as we want, with mixed success. Yudkowsky and Soares argue that because AI systems are grown rather than crafted, we don't get what we train for, and that superhuman AI would be catastrophic. Russell responds that machines should not have fixed objectives at all: they should remain uncertain about what we want and defer to us. Bengio proposes removing agency altogether: a "Scientist AI" that explains the world without pursuing goals.

*Key readings and materials*

- Yudkowsky & Soares, *If Anyone Builds It, Everyone Dies: Why Superhuman AI Would Kill Us All* (Little, Brown, 2025), Part I, chapters "Grown, Not Crafted", "Learning to Want", and "You Don't Get What You Train For"
- Russell, *Human Compatible: Artificial Intelligence and the Problem of Control* (Viking, 2019), Ch. 7

*Additional readings and materials*

- Bengio et al., ["Superintelligent Agents Pose Catastrophic Risks: Can Scientist AI Offer a Safer Path?"](https://arxiv.org/abs/2502.15657) (2025), executive summary
- Russell, ["Human-Compatible Artificial Intelligence"](https://link.springer.com/chapter/10.1007/978-3-030-86144-5_3) (open-access chapter)
- Kraus, ["The Case for AI Doom Rests on Three Unsettled Questions"](https://lawfaremedia.org/article/the-case-for-ai-doom-rests-on-three-unsettled-questions), *Lawfare* (Dec 2025), a review of Yudkowsky & Soares

## Wk 15 - Apr 27, 2027

**Conclusion: Do Models Track Reasons?**

Last class meeting. We return to the course's opening question and to Hart's distinction between the internal and external points of view: across truth, reasons and values, have we seen models that accept norms as reasons, or only models that conform to them? Wrap-up and discussion of final projects.

*Key readings and materials*

- No new readings. Re-read Hart (Wk 1) and one required text of your choice from earlier in the term.

## Exam week - May 4, 2027

**Optional: final presentations** (depending on the exam schedule)

