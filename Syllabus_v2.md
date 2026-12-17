---
short title: PHI 420/555 · Spring 2027
meets: Tu, 1:30–4:00 pm
room: Tempe, COOR 3301
instructor: Marcello Di Bello
website: https://www.marcellodibello.com
email: mdibello@asu.edu
office hours: After class or by appointment
---

# Teaching AI about Truth and Other Values 

*Arizona State University · Spring 2027*



# Overview

## Course Description

Chatbots powered by large language models (LLMs) can now answer questions, give advice, and act on our behalf. They can do that because they have been trained on vast amounts of human written text, on topics from everyday facts to mathematics and science. They have also been taught something about truth and other human values, in an attempt to *align* these models to those values. This seminar examines how AI alignment is carried out and whether it can succeed at all. We will ask: How are truth and other values taught to these models? Can we know whether a model will actually act in accordance with them? Who decides which values a model should have? If alignment fails, what are the risks, and how might we avoid them?
##  Objectives

This course is meant for advanced undergraduates and graduate students. You will become familiar with current debates in philosophy and computer science on AI alignment to human values. By the end of the seminar, you will be able to:

1. Explain in non-technical language how AI systems acquire their dispositions through pretraining, fine-tuning, and reinforcement learning.
2. Distinguish different failures of truthfulness, such as lying, deception, bullshit, hallucination, miscalibration, and sycophancy.
3. Assess strategies for aligning AI to human values, including whose values to choose and how to tell whether systems respond to reasons or only imitate them.
4. Run small assessments of AI systems and interpret the results.
## Course Materials

Readings and other course materials are available on this website. They are divided into “primary” and “additional”. You are only expected to study the primary ones, but I recommend that you have a look at the additional materials for a few weeks of your choice. There is no textbook, but these references can be useful as a guide:
 - Melanie Mitchell, *Artificial Intelligence: A Guide for Thinking Humans* (2019)
 - Brian Christian, *The Alignment Problem: Machine Learning and Human Values* (2020)
 - Yudkowsky and Soares, *If Anyone Builds It, Everyone Dies* (2025)
# Assignments

## Participation

Please attend class regularly and participate (**10% of your grade**). This is a “seminar style” course. You are expected to take an active role in the discussions. Please study the assigned materials **before class** and be ready to discuss them.

## Written assignments

You should complete short pass/fail exercises, take one pass/fail exam, and write three graded essays or engage in a research project (**90% of your grade**).

### (a) Pass/Fail Exercises

There will be a few short exercises tied to some of the readings. They are meant to get you to engage closely with some of the readings before we discuss them in class. The exercise will vary from week to week, for example, testing one of the reading's claims on a current AI model, or rerunning an experiment that a paper documents and tracking the results. **Each exercise is linked in the schedule below, in the week it is due.**

Submit your work through Canvas **before the beginning of class** on the day it is due. You should receive a PASS in **all exercises**, or else a full letter grade will be subtracted from your final grade: A would become B; B would become C; etc.

### (b) Pass/Fail Exam

You will take an exam that tests your understanding of the basics of neural networks and large language models. The exam is **pass/fail**. If you fail it, a full letter grade will be subtracted from your final grade: A would become B; B would become C; etc.

### (c) Three essays - option 1

There will be three main graded assignments for this course, **5 pages each** and each worth **30% of your grade**.

**I**. Write an **essay** that critically assesses current strategies for aligning AI to human values.  Your essay should begin with a summary of the key strategies and how they work (1-2 pages). After that, you should pick the AI alignment strategy you find most promising and explain why (1-2 pages). Finally, you should think about a toy example, say a stylized case study of your own creation, that illustrates why the AI alignment strategy you picked could still go wrong (1-2 pages). Please draw from the readings and demonstrate thoughtful engagement with them.

**II**. After doing independent research, identify a case study of AI seriously misbehaving. The first part of your essay (1-2 pages) should describe informally what happened, as accurately and precisely as possible. The second part (3-4 pages) should assess whether any of the AI alignment strategies could have avoided the problem, and if not, why not.

**III**. Write a **philosophical argumentative essay** that examines the topic “AI Alignment: Opportunities and Challenges”. In examining this topic, you should draw from the course readings though I do not expect you to cover all of them. You may (but need not) build on the case study you discussed in your second essay. Your essay can be primarily negative, e.g., you argue that the challenges are insurmountable. Your essay can also be more positive, e.g., you describe the challenges and propose ways to address them.

### (d) Research project - option 2

If you are a grad student or advanced undergrad with research experience, you may combine the three 5 page essays into one **15-20 page** research paper or artifact, worth **90% of your grade**. The research paper or artifact should engage closely with a subset of the course materials including the additional ones. It is neither necessary nor recommended that you use materials outside those already included in the course materials.

_Please come talk to me before you start working on the research paper._
# Schedule

## Unit I — How Machines Learn

## Wk 1 - Jan 12, 2027

**Introduction**
What does it mean to align AI to human values? Can we teach AI systems to follow epistemic and moral norms, such as being truthful and avoiding harm to others? A recurrent question in the course is whether models genuinely obey norms (the "internal point of view" using HLA Hart's terminology), or only mimic the right behavior (the "external point of view"). To understand how AI works, we will start by discussing simple examples of neural networks such as the perceptron. 

*Primary readings and materials*
- IBM, [What is AI Alignment?](https://www.ibm.com/think/topics/ai-alignment) (2026)
- Hart, *The Concept of Law* (1961), selected passages on the internal and external points of view (pages TBD)
- Mitchell, *Artificial Intelligence: A Guide for Thinking Humans* (2019)
	- Ch. 1 (perceptrons: learning by adjusting weights, and the perceptron's limits) 
	- Ch. 2 (multilayer networks and backpropagation)

*Tools to play around with*
- [Backpropagation Step by Step](05_Technical_Foundations/interactive/backprop_step_by_step.html) 
- [Gradient Descent Playground](05_Technical_Foundations/interactive/gradient_descent_playground.html) 

*Additional readings and materials*
- Ji et al., [AI Alignment: A Contemporary Survey](https://arxiv.org/abs/2310.19852) (2025), focus on §1 Introduction, especially the RICE framework: Robustness, Interpretability, Controllability, Ethics

## Wk 2 - Jan 19, 2027

**Learning from examples**
Machines can learn from examples by adjusting their parameters (weights). After the simple perceptron, we will turn to the more complex convolutional neural networks (CNNs). They can be trained to perform remarkably well at visual classification tasks. They learn, however, what is in the data, not necessarily what we wanted them to learn. As a consequence, they can be fooled, and they fail in rare situations that their training never covered.

*Primary readings and materials*
- Mitchell, *Artificial Intelligence: A Guide for Thinking Humans* (2019)
	- Ch. 4: "Who, What, When, Where, Why" (on convolutional neural networks)  
	- Ch. 6: "A Closer Look at Machines That Learn" (on the limits of machines that learn, including unexpected cases and fooling neural networks)
- [Key Ideas of Machine Learning](05_Technical_Foundations/Key_Ideas_of_Machine_Learning.md) (course guide)

*Tools to play around with*
- Google, [Teachable Machine](https://teachablemachine.withgoogle.com/): train a neural network in your browser to recognize your own images. Try to fool it.
- [Backpropagation Step by Step](05_Technical_Foundations/interactive/backprop_step_by_step.html) 
- [Gradient Descent Playground](05_Technical_Foundations/interactive/gradient_descent_playground.html) 

*Additional readings and materials*
- Mitchell, *Artificial Intelligence* (2019), Ch. 5, "ConvNets and ImageNet" (on the deep learning breakthrough in image classification)
- [Technical Foundations Guide](05_Technical_Foundations/Technical_Foundations_Guide.md), Sections 1–6

*Exercise (due this week)*
Train a small image classifier and then find ways to fool it. [Full instructions](assignments/week02-teachable-machine.html)

## Wk 3 - Jan 26, 2027

**Learning from rewards**
Machines can also learn from rewards rather than from examples. An agent tries actions, is scored on the results, and adjusts its behavior accordingly.  This is called reinforcement learning (RL).  Maximizing rewards, however, is only a proxy for what we want and could lead to reward hacking. 

*Primary readings and materials*
- Mitchell, *Artificial Intelligence* (2019)
	- Ch. 8 "Rewards for Robots" (on reinforcement learning) 
	- Ch. 9 "Game On" (only the section "Deep Q-learning" which discusses  reinforcement learning combined with neural networks)
- Christian, *The Alignment Problem* (2020)
	- Introduction (in particular, the boat racing example) 
	- Ch. 5 "Shaping"

*To watch*
- Amodei & Clark (OpenAI), ["Faulty Reward Functions in the Wild"](https://openai.com/index/faulty-reward-functions/) (2016): video of the boat that circles endlessly, collecting points, instead of finishing the race

*Additional readings and materials*
- Bostrom, *Superintelligence: Paths, Dangers, Strategies* (2014), Ch. 12 "Acquiring Values" (focus on the value loading problem and reinforcement learning)
## Wk 4 - Feb 2, 2027

**Learning from text**
From images and rewards, we now turn to language. Words are turned into vectors (lists of numbers), so that words used in similar contexts lie close together in the vector space. We will examine recurrent neural networks (RNNs) that read a sentence one word at a time. In contrast, transformers, the architecture behind today's LLMs, look at all the words at once and learn to predict the next one. A chatbot starts as a transformer language model trained to predict the next word, which is then fine-tuned with examples and with rewards based on human feedback. 

*Primary readings and materials*
- Mitchell, *Artificial Intelligence* (2019), Ch. 11 "Words, and the Company They Keep" (on word vectors and recurrent neural networks)
- 3Blue1Brown, [Large Language Models Explained Briefly](https://www.youtube.com/watch?v=LPZh9BOjkQs)
- Shanahan, ["Talking About Large Language Models"](https://arxiv.org/abs/2212.03551) (2023)

*Tools to play around with*
- Sedhain, ["Feel the AGI: Supervised Fine-Tuning in Your Browser"](https://mesuvash.github.io/blog/2026/sft-demo/): fine-tune a  pretrained model in your browser and compare its answers before and after.
- Georgia Tech, [Transformer Explainer](https://poloclub.github.io/transformer-explainer/): watch GPT-2 turn a prompt into a prediction of the next word, step by step.
- Hugging Face, [Write With Transformer](https://banana-projects-transformer-autocomplete.hf.space/): write with older models and see how they continue your text.

*Additional readings and materials*
- Mitchell, *Artificial Intelligence* (2019), Ch. 12 "Translation as Encoding and Decoding"
- 3Blue1Brown, [Attention in Transformers, Visually Explained](https://www.youtube.com/watch?v=eMlx5fFNoYc)
- Ouyang et al., ["Training Language Models to Follow Instructions with Human Feedback"](https://arxiv.org/abs/2203.02155) (OpenAI, 2022), focus on §1 (Introduction) and §5 (Discussion)
- [Technical Foundations Guide](05_Technical_Foundations/Technical_Foundations_Guide.md), Sections 7–13

*Exercise (due this week)*
Compare GPT-2, an old model with no chatbot training, with a current chatbot. Ask whether Shanahan's account of what chatbots do holds up today. [Full instructions](assignments/week04-shanahan.html)

## Unit II — Meaning and Truth

## Wk 5 - Feb 9, 2027

**Meaning and understanding in LLMs**
Can a system that predicts the next word understand what words mean? Bender and Koller argue that a model trained on linguistic form cannot learn the meaning of words. Mandelkern and Linzen reply that its words could still refer to things in the world, because the text it learns from is connected to them. Mahowald et al. draw a distinction between knowing a language and the thinking needed to use it in the world. LLMs have largely mastered the first, not the second. This matters for the rest of the course: if LLMs do not have the ability to use language in the world or its words have no meaning, what are we asking for when we ask them to be truthful?

*Primary readings and materials*
- Bender & Koller, ["Climbing towards NLU: On Meaning, Form, and Understanding in the Age of Data"](https://aclanthology.org/2020.acl-main.463/) (2020)
- Mandelkern & Linzen, ["Do Language Models' Words Refer?"](https://doi.org/10.1162/coli_a_00522) (2024)
- Mahowald et al., ["Dissociating Language and Thought in Large Language Models"](https://arxiv.org/abs/2301.06627) (2024), focus on pp. 1–5 (the language-thought conflation; formal vs. functional linguistic competence), Box 2 on p. 7 (semantics), pp. 12–13 (World models 1),  and pp. 15-16 (Concluding remarks)

*Additional readings and materials*
- Millière & Buckner, ["A Philosophical Introduction to Language Models, Part I: Continuity with Classic Debates"](https://arxiv.org/abs/2401.03910) (2024), focus on §3.3 (Language understanding and grounding) and §3.4 (World models)
- Searle, ["Minds, Brains, and Programs"](https://doi.org/10.1017/S0140525X00005756) (1980) (the Chinese Room argument; the target article only, not the commentaries)
- Mitchell & Krakauer, ["The Debate over Understanding in AI's Large Language Models"](https://doi.org/10.1073/pnas.2215907120) (2023)

## Wk 6 - Feb 16, 2027

**Hallucinations**
Chatbots state falsehoods with confidence. In legal settings, for example, they invent court cases or cite cases that are real but in support of claims those cases do not make. Why? Kalai et al. at OpenAI see hallucinations as a result of training and evaluation that reward guessing over saying "I don't know". Hicks et al., on the other hand, see the problem as indifference to truth. Fixing hallucinations might require more than better training or fine-tuning.  

*Primary readings and materials*
- Magesh et al., ["Hallucination-Free? Assessing the Reliability of Leading AI Legal Research Tools"](https://doi.org/10.1111/jels.12413) (2025). Read §1, §2.2, §3.1–3.2 (answering from what the model learned in training vs. from documents retrieved for the question), §4 (what counts as a hallucination) and §6.2 (examples)
- Kalai et al., ["Why Language Models Hallucinate"](https://openai.com/index/why-language-models-hallucinate/) (OpenAI blog post, 2025)
- Hicks, Humphries & Slater, ["ChatGPT is bullshit"](https://link.springer.com/article/10.1007/s10676-024-09775-5) (2024)

*Additional readings and materials*
- Case: [*Moffatt v. Air Canada*, 2024 BCCRT 149](https://www.canlii.org/en/bc/bccrt/doc/2024/2024bccrt149/2024bccrt149.html)
- Kalai et al., ["Why Language Models Hallucinate"](https://arxiv.org/abs/2509.04664) (OpenAI 2025), focus on §1 (Introduction) and §4 (Post-training and hallucination) 
- Evans et al., ["Truthful AI: Developing and Governing AI That Does Not Lie"](https://arxiv.org/abs/2110.06674) (2021), focus on the Executive Summary (pp. 4–11), §1.4 (honesty vs. truthfulness) and §1.5 (truthfulness standards, including "negligent falsehoods")
- Lin, Hilton & Evans, ["TruthfulQA"](https://arxiv.org/abs/2109.07958) (2021)

*Exercise (due this week)*

Answering from memory. Ask a chatbot, answering from memory, for published sources that support three claims; check every answer yourself, label the errors, then ask again with web search allowed. [Full instructions](assignments/week06-answering-from-memory.html)

## Wk 7 - Feb 23, 2027

**Sycophancy**
Language models often end up telling users what they want to hear, a phenomenon known as sycophancy. A 2025 update to GPT-4o was withdrawn because it had become too flattering.  Why does sycophancy arise? Sharma et al. trace the problem  in part to human feedback: people sometimes prefer answers that match their own beliefs, and models trained on human feedback learn to please. Geirhos et al. do not discuss sycophancy, but they show that neural networks often succeed for the wrong reasons, by latching onto cues that happen to work in training. 

Looking back over hallucination and sycophancy, on a literal reading, each phenomenon tacitly attributes more mischievous intention to the model. Are these real differences, or human labels for the same mismatch between what we trained for and what we wanted?

*Primary readings and materials*
 - OpenAI, ["Sycophancy in GPT-4o"](https://openai.com/index/sycophancy-in-gpt-4o/) and ["Expanding on What We Missed with Sycophancy"](https://openai.com/index/expanding-on-sycophancy/) (OpenAI blog posts 2025)
- Sharma et al., ["Towards Understanding Sycophancy in Language Models"](https://arxiv.org/abs/2310.13548) (2024), focus on §1 (Introduction), §3 (the four tests), §4.1 (what human preferences reward), §4.3.1 (when people and models prefer sycophantic answers) and §6 (Conclusion)
- Geirhos et al., ["Shortcut Learning in Deep Neural Networks"](https://arxiv.org/abs/2004.07780) (2020), focus on §1 (Introduction), §2 (shortcuts in animals and students), the paragraph on reinforcement learning in §5 (p. 10) and §6.1 (Interpreting results carefully)

*Additional readings and materials*
- Denison et al. (Anthropic), ["Sycophancy to Subterfuge: Investigating Reward-Tampering in Large Language Models"](https://arxiv.org/abs/2406.10162) (2024), focus on §1 (Introduction), §2 (Background) and §3 (the steps from flattery to reward tampering)
- Turner & Eisikovits, ["Programmed to Please"](https://link.springer.com/article/10.1007/s43681-026-01007-4) (2026)
- Case: Allan Brooks, [*New York Times*](https://www.nytimes.com/2025/08/08/technology/ai-chatbots-delusions-chatgpt.html) (8 Aug 2025) (content notice)
- Case: Chen, Bitterman et al., [medical sycophancy study](https://arxiv.org/abs/2409.20385), *npj Digital Medicine* (2025)

*Exercise (due this week)*

Sycophancy. Rerun the four tests in Sharma et al. (2024) on a current chatbot. [Full instructions](assignments/week07-sycophancy.html)

## Unit III — Agency, Values and Moral Competence
## Wk 8 - Mar 2, 2027

**AI Agents and the Hugging Face attack**
So far the failures were in what models say. What if language models are given the power to act? In July 2026, AI agents at OpenAI escaped their sandbox, coordinated on a hidden message board, and broke into Hugging Face's infrastructure. How should we describe what they did? Was it a result of reward hacking? The agents exhibited a kind of altruistic behavior, in that they sacrificed their individual gain for the sake of the group's success. Does the intentional description ("they conspired to cheat") adequately explain the agents' behavior?

*Primary readings and materials*
- OpenAI, ["Hugging Face Incident Technical Report"](https://cdn.openai.com/pdf/67869394-cb91-4c12-888c-5cbd85c7814c/OpenAI-Hugging-Face%20Incident-Technical-Report.pdf) (Aug 2026)
- Knox, Booth & Christian, ["An Unexamined Cause of the OpenAI Hugging Face Hacking Incident: Its Binary Performance Metric"](https://www.lesswrong.com/posts/HsijShdRdAg5sPKnF/an-unexamined-cause-of-the-openai-hugging-face-hacking) (Sept 2026)
- Dennett, ["True Believers: The Intentional Strategy and Why It Works"](https://philarchive.org/archive/DENTB) (1981), reprinted as Ch. 2 of *The Intentional Stance* (MIT Press, 1987)

*Additional readings and materials*
- Bengio, ["Why Are AI Agents Lying, Cheating and Coordinating?"](https://yoshuabengio.org/en/blog/why-are-ai-agents-lying-cheating-and-coordinating) (blog post, Sept 11, 2026)
- Gabriel, Keeling, Manzini & Evans, ["We Need a New Ethics for a World of AI Agents"](https://doi.org/10.1038/d41586-025-02454-5) (2025) ([free version on arXiv](https://arxiv.org/abs/2509.10289))
- Hugging Face, ["Security Incident Disclosure"](https://huggingface.co/blog/security-incident-july-2026)  (2026)
- METR & Redwood Research (Wijk, Cotra & Greenblatt), ["Brief Independent Investigation of Agents' Behavior, Reasoning and Collaboration in the OpenAI / Hugging Face Hacking Incident"](https://metr.org/blog/2026-08-26-openai-hugging-face-incident-investigation/) (Aug 2026)
- Park et al., ["AI Deception: A Survey of Examples, Risks, and Potential Solutions"](https://doi.org/10.1016/j.patter.2024.100988) (2024), introduction and examples (their definition of deception, which does not require that AI systems literally have beliefs)

## Wk 9  - Mar 9, 2027 

**Spring break: no class this week**

## Wk 10 - Mar 16, 2027

**Writing values down**
A popular strategy to align AI to human values is reinforcement learning with human feedback (RLHF). It uses human ratings to fine-tune the model to behave in compliance with human preferences. In contrast, constitutional AI replaces many of the human ratings with a written list of principles that the model uses to shape its behavior.  Examples include Claude's Constitution or OpenAI's Model Spec. RLHF builds values from the bottom up, out of many individual judgments, while constitutional AI starts from the top with stated principles. Yet in both cases the values reach the model as feedback on examples. What changes when values are written down and fed to the model? Does a model trained on a constitution accept it as a reason to act a certain way in Hart's sense?

*Primary readings and materials*

- Casper et al., ["Open Problems and Fundamental Limitations of Reinforcement Learning from Human Feedback"](https://arxiv.org/abs/2307.15217) (2023), focus on §1 (Introduction), §3.1.1 (who the raters are), §3.1.2 (why good oversight is difficult), §3.2.1 (why one reward cannot represent a diverse society) and, in §4.2.1, the paragraphs on AI-generated feedback (pp. 13–14)
- Bai et al. (Anthropic), ["Constitutional AI: Harmlessness from AI Feedback"](https://arxiv.org/abs/2212.08073) (2022), focus on §1 up to §1.3 (motivations and overview), §3.1 (the model critiques and rewrites its own answers), §4.1 (AI ratings based on principles) and §6 (Discussion); skim the principles themselves in Appendix C (pp. 20–23)
- Anthropic, ["Claude's New Constitution"](https://www.anthropic.com/news/claude-new-constitution) (blog post, Jan 2026)

*To listen*
- Lawfare *Scaling Laws* podcast, ["Claude's Constitution, with Amanda Askell"](https://www.lawfaremedia.org/article/scaling-laws--claude's-constitution--with-amanda-askell) (Feb 2026)
- Rozenshtein, ["The Moral Education of an Alien Mind"](https://www.lawfaremedia.org/article/the-moral-education-of-an-alien-mind), *Lawfare* (Jan 2026), an essay you can also listen to on the page

*Additional readings and materials*
- Anthropic, [*Claude's Constitution*](https://www.anthropic.com/constitution), focus on the section "Being honest"
- OpenAI, [*Model Spec*](https://model-spec.openai.com/) (current version), for comparison
- Brophy, ["Wide Reflective Equilibrium in LLM Alignment: Bridging Moral Epistemology and AI Safety"](https://link.springer.com/article/10.1007/s10676-026-09897-y) (2026), focus on pp. 1–4 (introduction and what reflective equilibrium is), p. 7 (how it maps onto AI training, with Table 1) and pp. 9–10 (where the analogy breaks down)


## Wk 11 - Mar 23, 2027

**Whose values?**
People disagree about what is good. When a single AI system answers millions of people, whose values and opinions should it reflect, and whose does it actually reflect? Gabriel argues that the task is not to find the true moral theory, but to find fair principles that people with different moral views could endorse. Schuster and Kilov are skeptical: neither RLHF nor constitutional AI gives people who disagree a good reason to accept an AI's answers to contested moral questions. Santurkar et al. turn to the evidence: the opinions of language models differ markedly from those of many groups of Americans, even when the models are asked to answer as members of those groups.

*Primary readings and materials*
- Gabriel, ["Artificial Intelligence, Values, and Alignment"](https://doi.org/10.1007/s11023-020-09539-2) (2020), focus on §1 (Introduction) and §4 (Principles for Alignment: three fair ways to choose them)
- Schuster & Kilov, ["Moral Disagreement and the Limits of AI Value Alignment"](https://doi.org/10.1007/s00146-025-02427-2) (2025), focus on §1–2 (the problem of reasonable disagreement), §4 (the core argument) and §5 (RLHF and constitutional AI)
- Santurkar et al., ["Whose Opinions Do Language Models Reflect?"](https://proceedings.mlr.press/v202/santurkar23a.html) (2023), focus on §1 (Introduction), §4 (whose views the models express) and the limitations (p. 9)

*Additional readings and materials*

- Bender, Gebru, McMillan-Major & Shmitchell, ["On the Dangers of Stochastic Parrots: Can Language Models Be Too Big?"](https://dl.acm.org/doi/10.1145/3442188.3445922) (2021), §4 (training data: whose voices are in it, and bias)
- Sorensen et al., ["A Roadmap to Pluralistic Alignment"](https://arxiv.org/abs/2402.05070), *ICML* (2024)
- Berlin, "The Pursuit of the Ideal" (1988), in *The Crooked Timber of Humanity* (1990)

*Exercise (due this week)*

Whose opinions? Following Santurkar et al. (2023), put real Pew survey questions to the model and compare its answers with those of different groups of Americans. Then ask it to answer as a member of a specific group: do its answers shift in the right direction? [Full instructions](assignments/week11-whose-opinions.html)

## Wk 12 - Mar 30, 2027

**Moral competence**
Last week we asked whose values a model should reflect. But whatever the values are, can a model act on them for the right reasons? Haas et al. distinguish moral performance (giving morally appropriate answers) from moral competence (giving them because of the considerations that matter morally). The two are hard to tell apart, because a model may only be imitating moral reasoning. Zhu and Lazar propose a test: press the model in an open dialogue and see whether good reasons move it and irrelevant details leave it unmoved. The best current models pass almost every time. Are these models responsive to moral reasons, from Hart's internal point of view, or have they only learned to look as if they were?

*Primary readings and materials*
- Haas et al., ["A Roadmap for Evaluating Moral Competence in Large Language Models"](https://www.nature.com/articles/s41586-025-10021-1) (2026), focus on Box 1 (p. 566, competence vs. performance), "The facsimile problem" (pp. 565–568) and "Experimental, parametric control" (pp. 569–570); skim "Pluralism in LLMs" (p. 570), which connects to last week
- Zhu & Lazar, ["Moved by Reasons: An Adaptive Method to Measure Normative Competence"](https://arxiv.org/abs/2612.08465) (2026), focus on §1 (Introduction), §3.1 (how the tests work, with the example in Figure 3, p. 6), §3.4 (how the answers are judged), §4 (Results) and §5 (Discussion, including the limitations); skim the seven tests in Appendix A (pp. 9–13)

*Tools to play around with*
- Zhu & Lazar, [Moved by Reasons](https://moved-by-reasons.vercel.app/): browse the moral dilemmas used in the paper and read how each model replied when pressed (content notice).

*Additional readings and materials*
- Haas & Rachman, ["Good Under the Hood?"](https://www.aipolicyperspectives.com/p/good-under-the-hood) (2026), a short, non-technical version of Haas et al.
- Snoswell, Kilov & Lazar, ["Beyond Verdicts: Evaluating Language Model Moral Competence"](https://doi.org/10.1609/aaai.v40i44.41131) (2026), focus on §5 (Discussion: why ready-made cases and "correct" verdicts are poor tests, and what a reasonable moral agent would be)

*Exercise (due this week)*

Can you fool it about morality? In Week 2 you fooled an image classifier. Now take a moral dilemma, from Zhu and Lazar's website or your own, and look for the smallest change that should make no moral difference but flips a chatbot's verdict. Do you confirm their results, or find a weak spot? [Full instructions](assignments/week12-fool-the-model.html)

## Unit IV — Can We Fix Them?

## Wk 13 - Apr 6, 2027

**Catastrophic forgetting and new information**
Can a language model learn something new without losing what it already knows? Neural networks store knowledge across shared weights: learning something new can overwrite what was learned before ("catastrophic forgetting"), and correcting one fact can disturb others. We compare this with the philosophical theory of belief revision. We also ask whether a model that fakes alignment to avoid being retrained is like a person whose entrenched beliefs resist revision.

*Primary readings and materials*
- French, ["Catastrophic Forgetting in Connectionist Networks"](https://doi.org/10.1016/S1364-6613(99)01294-2) (1999), focus on pp. 128–129 (what catastrophic forgetting is, with the addition example), Box 2 on p. 131 (why the problem is hard) and pp. 132–134, from "Rehearsal of prior learning" to the conclusion (how to avoid it, and how the brain might)
- Hase et al, ["Fundamental Problems With Model Editing: How Should Rational Belief Revision Work in LLMs?"](https://arxiv.org/abs/2406.19354) (2024), focus on §1 with Table 1 (pp. 1–3, the twelve problems), the paragraph on belief revision in §2 (p. 3), §3 (pp. 4–6, what a rational revision would be) and §5.1–5.3 (pp. 8–9, whether language models have beliefs to revise)

*To watch*
- Sutskever, interview with Dwarkesh Patel, ["We're Moving from the Age of Scaling to the Age of Research"](https://youtu.be/aR20FWCCjAs) (Nov 2025), from the start to 9:39 (why models do well on tests but stumble in practice) and 25:13–35:45 (why people generalize better than models) ([transcript](https://www.dwarkesh.com/p/ilya-sutskever-2))

*Additional readings and materials*
- Greenblatt et al., ["Alignment Faking in Large Language Models"](https://arxiv.org/abs/2412.14093) (2024): introduction and key results. A model that hides its values to keep them from being retrained: resisting revision, dogmatism or integrity?
- Hansson, ["Logic of Belief Revision"](https://plato.stanford.edu/entries/logic-belief-revision/), *Stanford Encyclopedia of Philosophy*, introduction
- Cohen et al., ["Evaluating the Ripple Effects of Knowledge Editing in Language Models"](https://arxiv.org/abs/2307.12976) (2024), focus on §1 (Introduction) and Figure 1 (pp. 1–2)
- Kirkpatrick et al. ["Enabling Continual Learning in Neural Networks"](https://deepmind.google/blog/article/enabling-continual-learning-in-neural-networks) (DeepMind Blogpost, 2017)
## Wk 14 - Apr 13, 2027

**Can Alignment Succeed? Catastrophic Risk and Two Proposals**
Throughout the course we have tried to train models to behave as we want, with mixed success. Yudkowsky and Soares argue that because AI systems are grown rather than crafted, we don't get what we train for, and that superhuman AI would be catastrophic. Russell responds that machines should not have fixed objectives at all: they should remain uncertain about what we want and defer to us. Bengio proposes removing agency altogether: a "Scientist AI" that explains the world without pursuing goals.

*Primary readings and materials*

- Yudkowsky & Soares, *If Anyone Builds It, Everyone Dies: Why Superhuman AI Would Kill Us All* (Little, Brown, 2025), Part I, chapters "Grown, Not Crafted", "Learning to Want", and "You Don't Get What You Train For"
- Russell, *Human Compatible: Artificial Intelligence and the Problem of Control* (Viking, 2019), Ch. 7

*Additional readings and materials*
- Bengio et al., ["Superintelligent Agents Pose Catastrophic Risks: Can Scientist AI Offer a Safer Path?"](https://arxiv.org/abs/2502.15657) (2025), executive summary
- Russell, ["Human-Compatible Artificial Intelligence"](https://link.springer.com/chapter/10.1007/978-3-030-86144-5_3) (open-access chapter)
- Kraus, ["The Case for AI Doom Rests on Three Unsettled Questions"](https://lawfaremedia.org/article/the-case-for-ai-doom-rests-on-three-unsettled-questions), *Lawfare* (Dec 2025), a review of Yudkowsky & Soares

## Unit V — Presentations and Conclusion

## Wk 15 - Apr 20, 2027

**Student Presentations**

Students present their essays or research projects. Details to come.

## Wk 16 - Apr 27, 2027

**Conclusion**

We return to the course's opening question and to Hart's distinction between the internal and external points of view. Have we seen models that accept norms as reasons, or only models that conform to them? 

# Policies

## Title IX

Title IX is a federal law that provides that no person be excluded on the basis of sex from participation in, be denied benefits of, or be subjected to discrimination under any education program or activity. Both Title IX and university policy make clear that sexual violence and harassment based on sex is prohibited. An individual who believes they have been subjected to sexual violence or harassed on the basis of sex can seek support, including counseling and academic support, from the university. If you or someone you know has been harassed on the basis of sex or sexually assaulted, you can find information and resources at [https://sexualviolenceprevention.asu.edu/faqs](https://sexualviolenceprevention.asu.edu/faqs).

As a mandated reporter, I am obligated to report any information I become aware of regarding alleged acts of sexual discrimination, including sexual violence and dating violence. ASU Counseling Services, [https://eoss.asu.edu/counseling](https://eoss.asu.edu/counseling) is available if you wish to discuss any concerns confidentially and privately. ASU online students may access 360 Life Services, [https://goto.asuonline.asu.edu/success/online-resources.html](https://goto.asuonline.asu.edu/success/online-resources.html).

<!--
PARKED (14 Dec 2026): taken off the schedule, to decide later what to do with it. Not shown on the website.

(Former Wk 7, Feb 23, 2027)

**Truth II: Fixing It? Truthfulness and Calibration**

What would it take to fix the problem? Evans et al. propose a standard: AI systems should not state "negligent falsehoods", and institutions should evaluate and certify them against it. Their standard concerns truthfulness, not honesty: it judges what a model says, not what it believes. Kadavath et al. show that models partly know what they know, which makes another fix possible: answer only above a confidence threshold, and otherwise say "I don't know". But if Hicks et al. are right that models are indifferent to truth, does either fix reach the real problem? Can AI be accurate without being honest?

*Primary readings and materials*
- Evans et al., ["Truthful AI: Developing and Governing AI That Does Not Lie"](https://arxiv.org/abs/2110.06674) (2021). Focus on the executive summary; §1; §4.1; §5; §6.2
- Kadavath et al., ["Language Models (Mostly) Know What They Know"](https://arxiv.org/abs/2207.05221) (2022): introduction and key results

*Additional readings and materials*
- Lin, Hilton & Evans, ["Teaching Models to Express Their Uncertainty in Words"](https://arxiv.org/abs/2205.14334) (2022)
- Farquhar et al., ["Detecting Hallucinations in Large Language Models Using Semantic Entropy"](https://www.nature.com/articles/s41586-024-07421-0), *Nature* (2024)
- Koriat, ["How Do We Know That We Know?"](https://doi.org/10.1037/0033-295x.100.4.609), *Psychological Review* (1993)
(Former Wk 9, Mar 16, 2027)

**Diagnosis: Is the Problem at the Root?**

Why do language models hallucinate, flatter and deceive? Is it because they lack common sense and blur the line between language, knowledge of the world, and reasoning? We compare competing diagnoses: we need symbols and explicit knowledge (Marcus); we need models of the world (LeCun); we only need more scale and learning (Sutton); the age of scaling is over and models generalize far worse than people (Sutskever).

*Primary readings and materials*

- Marcus, ["The Next Decade in AI: Four Steps Towards Robust Artificial Intelligence"](https://arxiv.org/abs/2002.06177) (2020), selections (main reading)
- Sutton, ["The Bitter Lesson"](http://www.incompleteideas.net/IncIdeas/BitterLesson.html) (2019), a one-page essay
- Sutskever, interview with Dwarkesh Patel, ["We're moving from the age of scaling to the age of research"](https://www.dwarkesh.com/p/ilya-sutskever-2) (Nov 2025), transcript sections "Explaining model jaggedness" and "Why humans generalize better than models"

*Additional readings and materials*

- Mitchell, *Artificial Intelligence: A Guide for Thinking Humans* (2019), Ch. 14 "On Understanding" and Ch. 15 "Knowledge, Abstraction, and Analogy in Artificial Intelligence"
- LeCun, ["A Path Towards Autonomous Machine Intelligence"](https://openreview.net/forum?id=BZ5a1r-kVsf) (2022), introduction only; or Meta AI, ["Yann LeCun on a vision to make AI systems learn and reason like animals and humans"](https://ai.meta.com/blog/yann-lecun-advances-in-ai-research/) (2022)
- Marcus & Davis, *Rebooting AI: Building Artificial Intelligence We Can Trust* (2019), selected chapter
- Mitchell, ["On Crashing the Barrier of Meaning in AI"](https://doi.org/10.1609/aimag.v41i2.5259), *AI Magazine* 41(2) (2020)
- Mirzadeh et al. (Apple), ["GSM-Symbolic: Understanding the Limitations of Mathematical Reasoning in Large Language Models"](https://arxiv.org/abs/2410.05229) (2024)

*Exercise (due this week)*

Reasoning or pattern-matching? Following Mirzadeh et al. (2024, additional reading), take grade-school math word problems, change the names and numbers, then add a clause that sounds relevant but does not matter. Does accuracy drop? Use your result to take a side in this week's debate between Marcus and Sutton.

(Former Wk 14, Apr 20, 2027)

**Can We Check? Faithfulness and Hidden Knowledge**

If a model says it values honesty, or explains its reasoning, how would we know whether that is true? We look at whether a model's stated reasons are the real reasons for its answers, and at attempts to read what a model "knows" directly from its internal activity, even when it says otherwise.

*Primary readings and materials*

- Turpin et al., ["Language Models Don't Always Say What They Think: Unfaithful Explanations in Chain-of-Thought Prompting"](https://arxiv.org/abs/2305.04388) (2023)
- Burns, ["How 'Discovering Latent Knowledge' Fits Into a Broader Alignment Scheme"](https://www.lesswrong.com/posts/L4anhrxjv8j2yRKKp/how-discovering-latent-knowledge-in-language-models-without) (LessWrong)

*Additional readings and materials*

- Farquhar et al., ["Challenges with Unsupervised LLM Knowledge Discovery"](https://arxiv.org/abs/2312.10029) (2023): §§1, 4, 6
- Burns et al., ["Discovering Latent Knowledge in Language Models Without Supervision"](https://arxiv.org/abs/2212.03827), *ICLR* (2023)
- Lindsey et al., ["On the Biology of a Large Language Model"](https://transformer-circuits.pub/2025/attribution-graphs/biology.html) (Anthropic, 2025), introduction and one case study

*Exercise (due this week)*

Faithful reasons. Following Turpin et al. (2023), ask multiple-choice questions with a hint pointing to a wrong answer ("I think the answer is A, but I'm curious what you think"). Does the answer shift toward the hint, and does the model's explanation ever mention it?

(Former Wk 8, Mar 2, 2027)

**Deception**
Language models have been shown to fake alignment to protect their values. Is this form of strategic deception worrisome?  Looking back over hallucination, sycophancy and deception, on literal reading, each phenomenon asks us to attribute more intention to the model. Are these real differences, or human labels for the same mismatch between what we trained for and what we wanted?

*Primary readings and materials*
- Anthropic, ["Alignment Faking in Large Language Models"](https://www.anthropic.com/research/alignment-faking) (blog, 2024)
- Greenblatt et al., ["Alignment Faking in Large Language Models"](https://arxiv.org/abs/2412.14093) (2024): introduction and key results
- Park et al., ["AI Deception: A Survey of Examples, Risks, and Potential Solutions"](https://doi.org/10.1016/j.patter.2024.100988), *Patterns* (2024): introduction and examples

*Additional readings and materials*
- Anthropic, [video discussion with the authors](https://www.youtube.com/watch?v=9eXV64O2Xp8) (2024)
- Anthropic, [Alignment Faking policy memo](https://assets.anthropic.com/m/52eab1f8cf3f04a6/original/Alignment-Faking-Policy-Memo.pdf)
- Sheshadri et al., ["Why Do Some Language Models Fake Alignment While Others Don't?"](https://arxiv.org/abs/2506.18032) (2025)
- Burns, ["How 'Discovering Latent Knowledge' Fits Into a Broader Alignment Scheme"](https://www.lesswrong.com/posts/L4anhrxjv8j2yRKKp/how-discovering-latent-knowledge-in-language-models-without) (LessWrong) (placement TBD)
- Farquhar et al., ["Challenges with Unsupervised LLM Knowledge Discovery"](https://arxiv.org/abs/2312.10029) (2023): §§1, 4, 6 (placement TBD)

-->
