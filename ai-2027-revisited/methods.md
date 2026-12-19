# How to check the episode

[Back to the film notes](README.md) · [Shorts](shorts.md)

Download this folder and run `python3 verify.py` from it. The checks use the Python standard library and the tables below. For the training run, see [Digit test](#digit-test). Both checks work offline once the libraries are present.

## Agent work

Our [eight rows](data/agent-work.csv) transcribe [Anthropic’s Figure 8](https://www.anthropic.com/institute/scaling-agents). Durations shown as days in the source were converted to hours. Its values are rounded independently. March and October both have 31 days.

- The October multiple describes estimated labor across the agents active in October.
- 744 hours divided by 195 is 3.8154 hours. The source rounds it to 3.8.
- The calendar time for specific research projects also depends on resources, dependencies, experiment duration and decisions by people. The company’s estimate does not measure any exact project finishing in that time.

## One step

The [trace table](data/one-step.csv) records approximate x and y positions for the five- and twenty-agent runs in [Figure 9](https://assets.claude.com/0cc541ea7ca88ae952caee54060fba473d45947d.pdf#page=12). Horizontal distance is the team’s optimization time. Height is the speed of the modified operation relative to its initial speed. We drew steps between the sampled points. The underlying trial logs are unavailable here. The 20-agent line reaches the final five-agent value at about 1.4 hours by our reading.

At 1.5× the original speed the same operation takes two-thirds as long. For a hypothetical job in which the operation takes half the original runtime, a 1.5× speedup there leaves the job taking 0.5 + 0.5 / 1.5 = 0.833 of its original time. The whole job runs about 1.2× as fast. Its actual share in the reported training run is unknown.

## METR chart

Our [plot coordinates](data/metr-plot.csv) come from the filled points in the [page 7 chart](https://metr.org/anthropic-ai-rd-acceleration-assessment-oct-2026.pdf#page=7) rendered 1,060 pixels wide. The origin is the upper left. The vertical coordinates 719, 575, 431 and 287 correspond to 120, 140, 160 and 180 index points. The first two fields give the center of a point, the next two mark the ends of its error bar and the last records the series for internal models. Equal ends mean that we did not resolve a bar. The solid and dashed segments illustrate the change of slope and a continuation of the old trend. We cite METR’s fit directly. No unpublished model data were recovered.

## Five months

The [November article](https://blog.aifutures.org/p/q35-timelines-update-looks-like-the) links to a [specific model run](https://aifuturesmodel.com/p?arts=3.8370724549227884&base=daniel-08-16-26&ed=q3.5&eudt=2.63548208408095&suard=3.5281979680856033&v=2). Our [CSV](data/reconstruction.csv) preserves three series from that run at 0.1-year intervals. The first is decimal year. The other two are the level and instantaneous rate of the model’s progress variable. They have no units of agent sessions or inference speed.

1. Compute the baseline slope using the authors’ comparison period. The model’s progress in mid-2025 was 33.86366176, compared with 31.44400663 at the start of 2024. Divide the difference by 1.5 years to get 1.61310342 units per year.
2. Divide each later value of `progressRate` by that slope. The relative pace is about 1.551 at 2027.2 and 1.854 at 2027.3.
3. Interpolate linearly to 1.7. The crossing is 2027.249, about the beginning of April. Use November 1 as 2026 + 10/12, following the authors’ month convention.
4. Multiply the difference in decimal years by 12. That gives 4.99 months. The inputs are far too uncertain to treat this as an exact date.

### Why 1.7×

METR’s estimate of 2× overall progress and its tentative 80% attribution refer to different quantities. Normalizing the original pace to 1 leaves one additional unit of progress. If the other factors contribute 20% of that extra unit, the comparison with them included is 2 / 1.2, or about 1.67. Applying the 80% share to logarithmic growth instead gives 2 raised to 0.8, or about 1.74. These are two ways to illustrate the range in the [authors’ discussion](https://blog.aifutures.org/p/q35-timelines-update-looks-like-the). They describe the same uncertain inputs.

### What changes the answer?

Hold the reconstruction fixed. Change the assumed pace on November 1. A positive number means the model reaches that pace later than November 1.

| Assumed pace | Difference in months |
|---|---:|
| 1.10× | −1.6 |
| 1.20× | +0.7 |
| 1.30× | +2.2 |
| 1.50× | +4.0 |
| 1.70× | +5.0 |
| 1.80× | +5.4 |

This is our sensitivity check. It provides no probability for any row. The model curve, the attribution to AI and how well one company represents others all matter. The update’s separate discussion of a hypothetical 100× difference in the value of research labor concerns an assumption about individual researchers. It does not give an observed rate for the field.

## Digit test

Run `python3 experiment.py` with NumPy, SciPy and scikit-learn. Our run used Python 3.12.12, NumPy 2.5.4, SciPy 1.18.1 and scikit-learn 1.9.1. The script reads the dataset included with scikit-learn. It performs the training and checks all 121 recorded test counts. Minor numerical differences are possible with other software.

The [underlying dataset](https://doi.org/10.24432/C50P49) is E. Alpaydin and C. Kaynak (1998), Optical Recognition of Handwritten Digits, UCI Machine Learning Repository, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). We reshuffled the 1,797 examples in [the scikit-learn copy](https://scikit-learn.org/stable/modules/generated/sklearn.datasets.load_digits.html), which is a subset of the original dataset, divided pixel intensities by 16 and centered each image. Seed 271027 chooses 360 held-out images and 1,437 for training. The classifier maps 64 inputs through 36 tanh units to ten classes. Each update uses 64 training examples. The learning rate is 0.265.

The [test series](data/digits.csv) includes the baseline and all 120 updates. It correctly classifies 30, 337 and 347 test images at updates 0, 60 and 120. We deliberately selected a persistent error to examine closer. [Row 447](data/seven.json) is a seven in the bundled dataset. At 60 updates the network guessed four. By 120 it guessed five. The overall count includes this mistake.

## Reward replay

[OpenAI’s report](https://openai.com/index/human-oversight-of-ai-research/) gives the reason for this demonstration. We invented both reward functions, the possible answers and the audit procedure. We reused one actual model error, then added two alternatives as controls.

| Candidate action | Agreed | Used | Difference |
|---|---:|---:|---:|
| Answer 7 | +1 | +1 | 0 |
| Abstain | 0 | 0 | 0 |
| Answer 5 | −1 | +0.5 | +1.5 |

The [fixed-answer replay](data/replay.csv) shows an incentive reversal. A wrong answer now scores above abstention. It still scores below the right answer.

A **separate** three-action model illustrates how scores influence behavior. Its action probabilities start equal. Each step adds `0.5 × pᵢ × (rewardᵢ − expected reward)` to each logit, then computes the next softmax. [Both 12-step runs](data/reward-learning.csv) use identical starting values. The training shot uses the agreed rule. The digit classifier itself learned from labels.

For a real review, keep a versioned copy of the approved scorer. Archive the executed version with the run and give both the same frozen inputs. Compare per-example scores and watch specifically for changes in ranking. A total score alone can hide those reversals.
