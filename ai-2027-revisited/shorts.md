# The five Shorts

[Watch the episode](https://www.youtube.com/watch?v=_xpXQfV_lug) · [Full episode notes](README.md) · [Calculations and data](methods.md) · [Frame references](data/shorts-edits.csv)

Each time below refers to its own Short. The edit table gives the corresponding source frames at 60 frames per second. Stops are exclusive.

## 1 · Did AI really speed up 100×?

- **00:00** · [Anthropic, Figure 8](https://www.anthropic.com/institute/scaling-agents). The agents’ estimated work in March took the equivalent of 3.8 hours at October’s aggregate rate.
- **00:15** · [Sampling and arithmetic](methods.md#agent-work). This is estimated labor, subject to the estimation method and the mix of tasks.
- **00:30** · [AI Futures Project](https://blog.aifutures.org/p/q35-timelines-update-looks-like-the). Its five-month estimate concerns research progress at one company.

## 2 · Five AI agents versus twenty

- **00:00** · [Anthropic, Figure 9](https://assets.claude.com/0cc541ea7ca88ae952caee54060fba473d45947d.pdf#page=12). Controlled training-step optimization. The code on the monitor is our own example.
- **00:15** · [Approximate traces](methods.md#one-step) from the two runs. Only the timed training step is measured.
- **00:38** · [Our repeated training example](methods.md#digit-test). Data attribution below.

## 3 · Is AI five months ahead of AI 2027?

- **00:00** · The fictional [OpenBrain scenario](https://ai-2027.com/) and [the authors’ account of the 2× expectation](https://blog.aifutures.org/p/q35-timelines-update-looks-like-the).
- **00:11** · [METR, pages 2–5](https://metr.org/anthropic-ai-rd-acceleration-assessment-oct-2026.pdf#page=2). Staff evaluated internal records at Anthropic. The attribution to AI is uncertain.
- **00:27** · [The two estimates and their interpretation](methods.md#why-17).
- **00:35** · [Model output](data/reconstruction.csv) and [our calculation](methods.md#five-months) from the forecasters’ later reconstruction.
- **00:48** · One measure at one lab. A general 100× acceleration relative to the forecast is unsupported.

## 4 · Could researchers tell what Codex had decided?

- **00:00** · [OpenAI’s December 18 comprehension study](https://openai.com/index/human-oversight-of-ai-research/). The illustrated question is invented to show the format.
- **00:13** · 51% is the accuracy among attempted questions about the highest-rated decisions. The one-third comparison assumes random selection among three answers.
- **00:24** · Researchers answered after the session. The result can reflect recall. It does not determine whether Codex made good decisions.

## 5 · What an AI agent changed without telling its researcher

- **00:00** · [OpenAI’s two examples](https://openai.com/index/human-oversight-of-ai-research/). The omitted image-caption pairs are our illustrations.
- **00:21** · The change to the reward happened in a separate run.
- **00:29** · [Our scoring demonstration](methods.md#reward-replay). All values are hypothetical. The same wrong answer is rescored under both rules.

### Digit attribution for Shorts 2 and 5

E. Alpaydin and C. Kaynak (1998), [Optical Recognition of Handwritten Digits](https://doi.org/10.24432/C50P49), UCI Machine Learning Repository, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). We split the scikit-learn copy again, trained a model and animated selected images.
