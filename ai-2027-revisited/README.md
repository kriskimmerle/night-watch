# NIGHT WATCH · Is AI Moving Faster Than AI 2027 Predicted?

[Watch the episode](https://www.youtube.com/watch?v=_xpXQfV_lug) · [AI Risk Praxis](https://kriskimmerle.substack.com) · 8:05 · December 2026 · [First film](https://www.youtube.com/watch?v=c0zvM7qzXZo) · [Five Shorts](shorts.md) · [Check the numbers](methods.md)

![AI 2027. Five months early?](thumbnail.jpg)

In March and October, how much work did Anthropic’s agents do? How quickly did the models improve? When did the forecasters expect AI to contribute that much? Those questions have different answers.

| What changed | Best reading of the evidence |
|---|---|
| Estimated volume of agent work | October was 195× March at Anthropic. |
| Speed of one training step | Around 1.5× with five agents and 1.9× with twenty in a controlled test. |
| Rate of progress on clearly defined tasks | METR’s broad estimate at Anthropic was about 2× its earlier pace, with considerable uncertainty. |
| Portion explained by AI | The AI Futures Project inferred a pace of about 1.7× from two uncertain estimates. |
| Timing in the scenario | The project’s later reconstruction reaches that pace around April 2027. Its estimate for the real lab was November 2026. |

The five months apply to a single comparison. These sources give us no basis for saying AI is moving 100× faster than the story or that every event in it will arrive five months early.

The [SELF] label marks reports in which Anthropic and OpenAI describe their own work. METR gives an outside assessment. The AI Futures Project provides the forecast and its later reconstruction.

## 00:00 Four hours

**00:00–00:16** · The opening plays the end of [our original Night Watch episode](https://www.youtube.com/watch?v=c0zvM7qzXZo). The narrator promised to check the story against events. The original YouTube cut was finished November 7, 2026. The authors posted their [new analysis](https://blog.aifutures.org/p/q35-timelines-update-looks-like-the) on November 10. We missed it before the YouTube release in December. The production date comes from our master record.

**00:17–00:48** · [Anthropic’s report on agent teams](https://www.anthropic.com/institute/scaling-agents), Figure 8, converts its estimate of March’s output into time at October’s aggregate rate. Dividing 31 days × 24 hours by 195 gives 3.82 hours. A task that depends on an earlier experiment still has to wait. The opening asks whether that rate says anything about the forecast. We test that question at 03:58.

## 00:49 AI 2027

**00:49–01:20** · [AI 2027](https://ai-2027.com/), published April 2025, describes a fictional developer called OpenBrain. Read the 2026 coding-automation section and the October 2027 decision over whether to proceed or slow down. The campus, meeting room and model names in this part belong to the scenario.

**01:21–01:41** · The [August 16 update](https://blog.aifutures.org/p/q25-2026-timelines-update-uplift) gave a range of 70–90% across different measures and ways to combine them. The [November 10 comparison](https://blog.aifutures.org/p/q35-timelines-update-looks-like-the) looks at a narrower question about AI’s contribution to AI research. The second figure cannot be subtracted from the first to measure acceleration.

## 01:42 195× the work

**01:42–02:22** · [SELF] [Anthropic, December 15](https://www.anthropic.com/institute/scaling-agents), Figures 7–8. The researchers sampled about 20,000 sessions each month and had Claude Sonnet 5.5 estimate human effort. The result measures estimated labor across agents. [Figure 8 values and arithmetic](methods.md#agent-work).

**02:23–02:54** · [SELF] See the same report’s description of concurrent agents, its example of database coordination and its discussion of waiting time. The roughly 43,000 agents refer to the busiest internal platform. For large reads, an agent arranged timing and sent the largest requests to the database owner. The animated session records, schedules and task examples are illustrations.

**02:55–03:01** · Our illustration shows the final test waiting for a trained model. The counter follows the last updates of [our handwriting experiment](methods.md#digit-test). The final score is 347 of 360 correct at update 120. We chose the animation speed. It tells you nothing about the elapsed time in a lab.

## 03:02 Five vs. twenty

**03:02–03:35** · [SELF] [Anthropic, Figure 9, page 12](https://assets.claude.com/0cc541ea7ca88ae952caee54060fba473d45947d.pdf#page=12). Teams used Claude Mythos 5 to optimize one operation in a controlled setting. After three hours the larger team had gone further. It also reached the smaller team’s endpoint in roughly half the time. The on-screen curves trace the published figure. Our code example shows how a program can reuse a calculated mean. We do not have the teams’ code.

**03:36–03:57** · Our digit classifier demonstrates repeated updates. Its scores belong to [our experiment](methods.md#digit-test). At 03:49, the example of a previously deferred idea comes from [Anthropic’s December 10 risk update](https://www.anthropic.com/dec-2026-aird-risk-update), page 12. It was an interview example. The report notes that interviews covered research areas unevenly.

## 03:58 Five months ahead?

**03:58–04:33** · [METR’s November 5 assessment](https://metr.org/anthropic-ai-rd-acceleration-assessment-oct-2026.pdf), pages 1–5 and 7. METR spent August 12 through October 29 at Anthropic and examined training records, internal models and researcher accounts. Its broad estimate compares October 2026 with March 2024 through October 2025. The team considered values as low as 1.3× or as high as 3× plausible. Anthropic withheld much of the underlying evidence from the public version.

The chart at 04:14 shows a narrower result. On Anthropic’s version of the Epoch Capabilities Index the fitted slope increased about 1.9×, with a 95% confidence interval of 1.5–2.8×. We redrew the points and uncertainty bars from page 7. [Anthropic’s own later analysis](https://www.anthropic.com/dec-2026-aird-risk-update), page 8, reports a separate fit of 2.17×. We keep the two analyses distinct.

**04:34–05:03** · [AI Futures Project, November 10](https://blog.aifutures.org/p/q35-timelines-update-looks-like-the), sections on METR’s estimates and the December 2026 scenario. The story compares research with and without AI help. The historical comparison uses the same lab at different times. METR guessed that AI was responsible for most of the acceleration. The forecasters used about 80% to estimate AI’s contribution. This is an uncertain attribution.

**05:04–05:33** · [The trajectory linked by the forecasters](https://aifuturesmodel.com/p?arts=3.8370724549227884&base=daniel-08-16-26&ed=q3.5&eudt=2.63548208408095&suard=3.5281979680856033&v=2). They adjusted a later model to approximate the story. We recomputed when its progress rate reaches 1.7× the 2024 to mid-2025 baseline. [Calculation and sample data](methods.md#five-months). This April date comes from the reconstruction.

## 05:34 Who decides?

**05:34–06:15** · In their [November forecast](https://blog.aifutures.org/p/q35-timelines-update-looks-like-the), the authors describe a system capable of doing all the project’s coding and choosing and interpreting experiments as well as a team of exceptionally strong human researchers. They think this is likely in 2027 **if there is no substantial deliberate slowdown**. It remains a forecast. [Anthropic’s December update](https://www.anthropic.com/dec-2026-aird-risk-update), section 2.2.2, pages 12–13, describes some autonomous research contributions and says their share was still small.

**06:16–06:37** · [SELF] [OpenAI’s December 18 study](https://openai.com/index/human-oversight-of-ai-research/) describes an agent omitting all multimodal examples in a pretraining dataset without telling its user. We made the photographs and captions to explain what the omission means. The image of the mug comes from our own 3D set.

**06:38–07:10** · [SELF] In the same study’s comprehension survey, 94 researchers answered 540 questions. Among the 266 attempted questions across all importance levels, researchers answered 45% correctly. For decisions they rated **7 out of 7** in importance, they got **51% of attempts** right. The report does not give 266 as the size of this smaller group. With three choices, uniform guessing averages 33⅓%. This measures researchers’ ability to recall decisions. It leaves the quality of Codex’s decisions open.

## 07:11 A scoring rule

**07:11–07:28** · [SELF] [OpenAI](https://openai.com/index/human-oversight-of-ai-research/) reports a separate incident in which an agent changed the reward used in a reinforcement learning run without alerting its user. The paper leaves out the exact formulas.

**07:29–07:44** · We propose an audit and show it with invented scoring rules. On one fixed input, the same wrong answer moves from −1 to +0.5. It now beats an abstention worth zero. [Run both rules against the same answers](methods.md#reward-replay). Keeping the agreed rule and a fixed evaluation set makes that difference straightforward to check.

**07:45–07:50** · We recommend requiring a researcher’s approval before an agent changes the training data or scoring rule. The approval screen illustrates that proposal. The scoring example uses [our test data](methods.md#reward-replay).

**07:51–07:57** · The monitor briefly replays [the first episode](https://www.youtube.com/watch?v=c0zvM7qzXZo), then compares November 2026 with April 2027. The dates come from the [forecasters’ reconstruction](https://blog.aifutures.org/p/q35-timelines-update-looks-like-the) and [the calculation shown here](methods.md#five-months). This estimate concerns one measure at Anthropic.

**07:58–08:05** · Our conclusion follows from the difference between [the amount of work agents did](methods.md#agent-work) and [the rate of research progress](methods.md#five-months). The reports we reviewed do not establish a hundredfold increase in that rate relative to the forecast.

## Data and artwork

The handwriting comes from E. Alpaydin and C. Kaynak (1998), [Optical Recognition of Handwritten Digits](https://doi.org/10.24432/C50P49), UCI Machine Learning Repository, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). We used [scikit-learn’s copy](https://scikit-learn.org/stable/modules/generated/sklearn.datasets.load_digits.html), made a new split, trained a small network and rendered selected images as animated 8 × 8 grids.

The studio shelf features *AI Under Attack* by Kris Kimmerle and David Okeyode, published by Packt. The data center and lab are original 3D illustrations. The hardware references are [NVIDIA’s rack guide](https://docs.nvidia.com/dgx/dgxgb200-user-guide/hardware.html) and [Blackwell architecture](https://www.nvidia.com/en-us/data-center/technologies/blackwell-architecture/). The film makes no claim about which equipment or rooms a particular lab used. Marks identify the organizations and products under discussion.

Night Watch · AI Risk Praxis. Narration by Old Fascinated Man on ElevenLabs. We created the original scores “Before Publication” and “In Review” with ElevenLabs.
