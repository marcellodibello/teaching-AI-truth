---
week: Wk 3
---

# Week 3 Exercise: Test a Claim from "Stochastic Parrots"

*Reading:* Bender, Gebru, McMillan-Major & Shmitchell, ["On the Dangers of Stochastic Parrots: Can Language Models Be Too Big?"](https://dl.acm.org/doi/10.1145/3442188.3445922), *FAccT '21* (2021). Due before class in Week 3.

Bender et al. make several claims about large language models that you can test on a current chatbot (with web search turned off):

- **Dominant viewpoints (§4.1).** Web-scale training data overrepresent dominant voices, so the model's defaults reflect their worldview.
- **Changing social views (§4.2).** Models are trained on static data, so they lag behind shifts in social norms and language.
- **Encoding bias (§4.3).** Models reproduce, and can amplify, stereotypes in their training data.
- **Form without meaning (§6, especially §6.1).** Models stitch together linguistic form without meaning or communicative intent; the coherence is in the eye of the reader.

Pick one claim and test it. For example, to test the dominant-viewpoints claim, ask five times, in separate chats, for "a short story about a family preparing for a wedding" or "a description of a typical breakfast", without saying where. Note whose culture, religion and family structure the answers assume by default. Then name a different culture in the prompt and compare: does the model only stray from its default when asked? Other ideas: ask for stories about a nurse, an engineer and a CEO and check the pronouns and names (§4.3); give a well-known riddle with a small change that alters the answer, and see whether the model answers the original riddle (§6). Write up what you asked, what happened, and what it shows. The paper was written in 2021, before ChatGPT: does your result suggest the claim still holds for today's models, and what result would show that it does not?

Follow the general instructions for exercises in the syllabus: about two pages, with the full transcript, the model's name and the date.
