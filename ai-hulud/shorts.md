# AI Hulud · Sources for the five Night Watch Shorts

[Full episode notes and artwork credits](https://github.com/kriskimmerle/night-watch/tree/main/ai-hulud) · [Watch on YouTube](https://youtu.be/zLvxlNUehJQ) · AI Risk Praxis

Times are rounded to the nearest second. The first column starts at the beginning of each Short. The second follows the same passage in the full episode. The payroll story is an illustration. AIR Security and GitGuardian sell security products. The product documentation describes the controls and their limits.

## 1. What Claude Code can run before your first prompt

| Short | Episode | What the evidence supports | Sources |
| --- | --- | --- | --- |
| 00:00 | [00:06](https://youtu.be/zLvxlNUehJQ?t=6) | In this illustration, the developer already trusts the project. Its settings allow a program to run as the session starts. | [Claude Code workspace trust](https://code.claude.com/docs/en/hooks#workspace-trust) · [Claude Code session hooks](https://code.claude.com/docs/en/hooks#sessionstart) |
| 00:22 | [01:04](https://youtu.be/zLvxlNUehJQ?t=64) | GitGuardian found a change with files for four development tools and a fifth file containing the program they all pointed to. | [GitGuardian](https://blog.gitguardian.com/ai-hulud-reused-github-accounts/) |

## 2. Why a Claude Code attack can leave the chat history empty

| Short | Episode | What the evidence supports | Sources |
| --- | --- | --- | --- |
| 00:00 | [01:34](https://youtu.be/zLvxlNUehJQ?t=94) | The payroll review is fictional. GitGuardian observed the pair of files on which the example is based. | [GitGuardian](https://blog.gitguardian.com/ai-hulud-reused-github-accounts/) · [GitHub token permissions](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/managing-your-personal-access-tokens) |
| 00:21 | [02:24](https://youtu.be/zLvxlNUehJQ?t=144) | The application can start the program before the model receives a message. | [Claude Code session hooks](https://code.claude.com/docs/en/hooks#sessionstart) · [Claude Code workspace trust](https://code.claude.com/docs/en/hooks#workspace-trust) |
| 00:36 | [02:46](https://youtu.be/zLvxlNUehJQ?t=166) | If process creation is logged, investigators can look for the application that started the program. | [Microsoft Defender process records](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-deviceprocessevents-table) |

## 3. How AI Hulud could spread from one GitHub project to another

| Short | Episode | What the evidence supports | Sources |
| --- | --- | --- | --- |
| 00:00 | [00:18](https://youtu.be/zLvxlNUehJQ?t=18) | AIR Security reported malicious changes in 345 repositories over 44 minutes on December 7, 2026. The count measures repositories. | [AIR Security](https://www.air.security/blog-posts/ai-hulud) |
| 00:12 | [00:42](https://youtu.be/zLvxlNUehJQ?t=42) | AIR Security named this variant of the Shai-Hulud worm AI Hulud. | [AIR Security](https://www.air.security/blog-posts/ai-hulud) |
| 00:23 | [03:06](https://youtu.be/zLvxlNUehJQ?t=186) | The program could spread using access to other projects. GitGuardian found timing consistent with automated changes using existing keys. The number of developers who ran the program is unknown. | [AIR Security](https://www.air.security/blog-posts/ai-hulud) · [GitGuardian](https://blog.gitguardian.com/ai-hulud-reused-github-accounts/) |

## 4. One stolen GitHub key reached 14 repositories in 2½ minutes

| Short | Episode | What the evidence supports | Sources |
| --- | --- | --- | --- |
| 00:00 | [04:28](https://youtu.be/zLvxlNUehJQ?t=268) | AIR Security traced activity linked to one key across 14 repositories belonging to four owners in two and a half minutes. | [AIR Security](https://www.air.security/blog-posts/ai-hulud) · [GitHub token permissions](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/managing-your-personal-access-tokens) |
| 00:17 | [04:45](https://youtu.be/zLvxlNUehJQ?t=285) | An automated job may have access to publishing credentials. GitGuardian recovered an encrypted file. Its contents and originating machine remain unknown. | [AIR Security](https://www.air.security/blog-posts/ai-hulud) · [GitGuardian](https://blog.gitguardian.com/ai-hulud-reused-github-accounts/) · [Secrets in GitHub Actions](https://docs.github.com/en/actions/concepts/security/secrets) |

## 5. The approved Claude Code hook that could run the wrong program

| Short | Episode | What the evidence supports | Sources |
| --- | --- | --- | --- |
| 00:00 | [01:28](https://youtu.be/zLvxlNUehJQ?t=88) | The leading zero, payroll system and bank are fictional. We use them to illustrate a review where production credentials would serve no purpose. | [GitHub’s guidance on workflow security](https://docs.github.com/en/actions/reference/security/secure-use) |
| 00:05 | [05:12](https://youtu.be/zLvxlNUehJQ?t=312) | A version check is an example of a legitimate use for a startup hook. | [Claude Code session hooks](https://code.claude.com/docs/en/hooks#sessionstart) |
| 00:14 | [05:15](https://youtu.be/zLvxlNUehJQ?t=315) | In this example, the approved hook points to a program that someone else can change. The recommendation to protect both files is our analysis. | [Claude Code session hooks](https://code.claude.com/docs/en/hooks#sessionstart) · [Anthropic’s managed hooks setting](https://code.claude.com/docs/en/settings-reference#allowmanagedhooksonly) |
| 00:33 | [05:35](https://youtu.be/zLvxlNUehJQ?t=335) | The example bank restricts which hooks may run, protects the program they call and separates its tests from production secrets. | [Anthropic’s managed hooks setting](https://code.claude.com/docs/en/settings-reference#allowmanagedhooksonly) · [GitHub’s guidance on workflow security](https://docs.github.com/en/actions/reference/security/secure-use) |
