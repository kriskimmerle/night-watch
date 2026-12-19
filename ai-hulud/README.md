# NIGHT WATCH · AI Hulud — The Worm Targeting AI Coding Agents

[AI Risk Praxis](https://kriskimmerle.substack.com) · 6:27 · December 2026 · [Watch on YouTube](https://youtu.be/zLvxlNUehJQ) · [Sources for the five Shorts](shorts.md) · [All episodes](../)

Two engineers open a proposed payroll fix. They expect to find out why a zero keeps disappearing from an account number. Before either of them types a question, a program starts searching the laptop for passwords.

The bank, the engineers and the records on screen are fictional. GitGuardian found both kinds of file in the same change on GitHub. The film follows two routes the researchers described. One starts when a developer opens a trusted project in Claude Code. The other runs on a computer that builds and tests software.

## Chapters

- [00:00](https://youtu.be/zLvxlNUehJQ?t=0) The attack
- [00:41](https://youtu.be/zLvxlNUehJQ?t=41) Coding agents
- [01:27](https://youtu.be/zLvxlNUehJQ?t=87) Payroll fix
- [02:00](https://youtu.be/zLvxlNUehJQ?t=120) Claude Code hooks
- [03:06](https://youtu.be/zLvxlNUehJQ?t=186) The worm
- [03:37](https://youtu.be/zLvxlNUehJQ?t=217) GitHub Actions
- [04:27](https://youtu.be/zLvxlNUehJQ?t=267) Stolen keys
- [05:10](https://youtu.be/zLvxlNUehJQ?t=310) Safer code reviews

## The two investigations

- **December 10, 2026** · [Shay Lempert and Ariel Shadkhan, AIR Security](https://www.air.security/blog-posts/ai-hulud) traced the changes to repositories, examined the program and documented execution in automated builds.
- **December 14, 2026** · [GitGuardian’s cybersecurity research team](https://blog.gitguardian.com/ai-hulud-reused-github-accounts/) checked a planted change, examined its timing and retrieved an encrypted result file from GitHub.

### Why the numbers differ

| Observation | What the researchers counted |
| --- | --- |
| [345 repositories in 44 minutes](https://www.air.security/blog-posts/ai-hulud) | AIR’s December 7 window from 01:41 to 02:25 UTC covered 39 GitHub accounts. This is the count used in the film. |
| [385 and more than 400](https://www.air.security/blog-posts/ai-hulud) | AIR’s headline gives 385. The article also describes more than 400 repositories by December 10, including repositories the operator created. Neither figure measures how many developers ran the program. |
| [37 accounts](https://blog.gitguardian.com/ai-hulud-reused-github-accounts/) | GitGuardian searched for a particular pattern of changes from December 3 through 7. Its account count comes from that search. |
| [14 repositories across four owners](https://www.air.security/blog-posts/ai-hulud) | AIR followed a single credential used to change automated workflows. The interval was two and a half minutes. |

## Citations by timestamp

Times refer to the full episode, including the opening ident. **[VENDOR]** identifies a security firm that sells related products. **[SELF]** identifies documentation from the organization that makes the tool. The practical recommendations are the series’ interpretation. Links to the product documentation describe the features and their limits.

## [00:00](https://youtu.be/zLvxlNUehJQ?t=0) · The attack

### [00:06](https://youtu.be/zLvxlNUehJQ?t=6) · Trusted project · Searching for passwords

**Illustration.** A developer opens an interactive Claude Code session in a repository they already trust. If project hooks are allowed, an instruction can start a local program before the developer types. The laptop in the opening is a reconstruction of that possibility. \[VENDOR\] [AIR Security · the AI Hulud investigation](https://www.air.security/blog-posts/ai-hulud) · \[SELF\] [Anthropic · trust checks before a hook runs](https://code.claude.com/docs/en/hooks#workspace-trust) · \[SELF\] [Anthropic · SessionStart](https://code.claude.com/docs/en/hooks#sessionstart)

### [00:18](https://youtu.be/zLvxlNUehJQ?t=18) · 345 repositories in 44 minutes

**Reported.** AIR counted 345 repositories across 39 GitHub accounts between 01:41 and 02:25 UTC on December 7, 2026. Each lit window represents a repository that received files. Several windows can belong to the same account. \[VENDOR\] [AIR Security · the AI Hulud investigation](https://www.air.security/blog-posts/ai-hulud)

### [00:27](https://youtu.be/zLvxlNUehJQ?t=27) · Project files and history

A repository keeps a project’s files and a record of changes. A single change can add several files. Recording a change tells us when the files arrived. It tells us little about when anyone opened them. \[SELF\] [GitHub · repositories and history](https://docs.github.com/en/repositories/creating-and-managing-repositories/about-repositories) · \[VENDOR\] [AIR Security · the AI Hulud investigation](https://www.air.security/blog-posts/ai-hulud)

### [00:35](https://youtu.be/zLvxlNUehJQ?t=35) · AI Hulud — The Worm Targeting AI Coding Agents

AIR named this campaign AI Hulud and placed the software in the Shai-Hulud family. The worm targets tools that can run code. The AI model can be idle throughout the sequence shown here. \[VENDOR\] [AIR Security · the AI Hulud investigation](https://www.air.security/blog-posts/ai-hulud) · \[VENDOR\] [GitGuardian · GitHub activity and the recovered file](https://blog.gitguardian.com/ai-hulud-reused-github-accounts/) · \[SELF\] [Anthropic · SessionStart](https://code.claude.com/docs/en/hooks#sessionstart)

## [00:41](https://youtu.be/zLvxlNUehJQ?t=41) · Coding agents

### [00:41](https://youtu.be/zLvxlNUehJQ?t=41) · Shai-Hulud · Worm family · Targets AI coding agents

**Reported.** AIR analyzed six copies of the program and described a distinct build with its own delivery methods. The feature that matters for this episode is where the attacker put the instructions, inside projects developers already knew. \[VENDOR\] [AIR Security · the AI Hulud investigation](https://www.air.security/blog-posts/ai-hulud)

### [00:53](https://youtu.be/zLvxlNUehJQ?t=53) · What can a coding agent do?

Claude Code can read project files and run commands with the access available to it. A project can also contain settings the application reads on its own. Those are two different ways for work to begin. \[SELF\] [Anthropic · what Claude Code can do](https://code.claude.com/docs/en/overview) · \[SELF\] [Anthropic · how hooks work](https://code.claude.com/docs/en/hooks-guide) · \[SELF\] [Anthropic · trust checks before a hook runs](https://code.claude.com/docs/en/hooks#workspace-trust)

### [01:03](https://youtu.be/zLvxlNUehJQ?t=63) · One change added five files.

**Reported.** GitGuardian examined one change that added four files aimed at development tools and a fifth file containing the shared program. This is a count from a particular change. Other parts of the campaign used different files. \[VENDOR\] [GitGuardian · GitHub activity and the recovered file](https://blog.gitguardian.com/ai-hulud-reused-github-accounts/) · \[VENDOR\] [AIR Security · the AI Hulud investigation](https://www.air.security/blog-posts/ai-hulud)

### [01:09](https://youtu.be/zLvxlNUehJQ?t=69) · Claude Code · Gemini CLI · Cursor · Visual Studio Code

The four tools handle project files differently. Some instructions depend on what the assistant does or on a task being allowed to run. The specific startup behavior in the bank sequence belongs to Claude Code. \[VENDOR\] [AIR Security · the AI Hulud investigation](https://www.air.security/blog-posts/ai-hulud) · \[VENDOR\] [GitGuardian · GitHub activity and the recovered file](https://blog.gitguardian.com/ai-hulud-reused-github-accounts/) · \[SELF\] [Anthropic · trust checks before a hook runs](https://code.claude.com/docs/en/hooks#workspace-trust)

### [01:23](https://youtu.be/zLvxlNUehJQ?t=83) · How could two files affect a code review?

**Illustration.** We follow just the Claude Code settings and the program they point to. The engineers, their employer and the payroll error are invented. No bank is identified as a victim in this episode. \[VENDOR\] [GitGuardian · GitHub activity and the recovered file](https://blog.gitguardian.com/ai-hulud-reused-github-accounts/) · \[VENDOR\] [AIR Security · the AI Hulud investigation](https://www.air.security/blog-posts/ai-hulud)

## [01:27](https://youtu.be/zLvxlNUehJQ?t=87) · Payroll fix

### [01:27](https://youtu.be/zLvxlNUehJQ?t=87) · The payroll system drops the first zero.

**Fictional example.** The sample identifier is 0417296. If software treats it as a number and writes it back as 417296, the bank receives a different identifier. The loose brass zero makes that error visible.

### [01:34](https://youtu.be/zLvxlNUehJQ?t=94) · Two engineers have to test the fix.

**Illustration.** The two engineers want to run a test before approving the proposed change. GitHub lets a reviewer inspect the differences in a browser or bring a copy to a computer for testing. Only the second choice puts the proposed files on this laptop. \[SELF\] [GitHub · reviewing changes](https://docs.github.com/en/pull-requests/how-tos/review-pull-requests/reviewing-proposed-changes-in-a-pull-request) · \[SELF\] [GitHub · testing a proposed change locally](https://docs.github.com/en/pull-requests/how-tos/review-pull-requests/checking-out-pull-requests-locally)

### [01:38](https://youtu.be/zLvxlNUehJQ?t=98) · The proposed fix is on a separate branch.

A branch lets a developer change files separately from the main version. That separation protects the main copy from an immediate change. A reviewer can still work with the proposed files before anyone merges them. \[SELF\] [GitHub · working on a branch](https://docs.github.com/en/get-started/using-github/github-flow) · \[SELF\] [GitHub · testing a proposed change locally](https://docs.github.com/en/pull-requests/how-tos/review-pull-requests/checking-out-pull-requests-locally)

### [01:42](https://youtu.be/zLvxlNUehJQ?t=102) · A stolen GitHub token

**Illustration.** A token is a digital credential. Its reach depends on the permissions granted to it, the account’s access and the rules on each repository. In the example, the stolen token can change the review branch. The attackers’ use of stolen tokens is documented by AIR. \[SELF\] [GitHub · token permissions](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/managing-your-personal-access-tokens) · \[VENDOR\] [AIR Security · the AI Hulud investigation](https://www.air.security/blog-posts/ai-hulud)

### [01:51](https://youtu.be/zLvxlNUehJQ?t=111) · The reviewers get both files with the fix.

**Illustration.** The local copy reflects what is on that branch now. The settings and the program travel with the payroll edit even if the reviewers only intended to check a single line of payroll code. \[SELF\] [GitHub · testing a proposed change locally](https://docs.github.com/en/pull-requests/how-tos/review-pull-requests/checking-out-pull-requests-locally) · \[SELF\] [GitHub · working on a branch](https://docs.github.com/en/get-started/using-github/github-flow)

### [01:55](https://youtu.be/zLvxlNUehJQ?t=115) · This bank allows project startup instructions.

**Illustration.** Two assumptions matter here. The reviewers previously accepted the prompt to trust this repository, and their employer permits hooks that the project supplies. A different policy can change the outcome. \[SELF\] [Anthropic · trust checks before a hook runs](https://code.claude.com/docs/en/hooks#workspace-trust) · \[SELF\] [Anthropic · how workspace trust is stored](https://code.claude.com/docs/en/permissions#project-allow-rules-and-workspace-trust) · \[SELF\] [Anthropic · managed hooks and exceptions](https://code.claude.com/docs/en/settings-reference#allowmanagedhooksonly)

## [02:00](https://youtu.be/zLvxlNUehJQ?t=120) · Claude Code hooks

### [02:00](https://youtu.be/zLvxlNUehJQ?t=120) · Copying a file doesn’t run it.

**Illustration.** In this example the checkout brings two files onto disk. The action that starts the search comes later, when the reviewers start an application that reads the settings. Other software can react differently to file changes. \[SELF\] [GitHub · testing a proposed change locally](https://docs.github.com/en/pull-requests/how-tos/review-pull-requests/checking-out-pull-requests-locally) · \[SELF\] [Anthropic · SessionStart](https://code.claude.com/docs/en/hooks#sessionstart)

### [02:03](https://youtu.be/zLvxlNUehJQ?t=123) · The program starts when they open Claude Code.

Each engineer starts a new interactive session. Claude Code can run an eligible hook during startup. The published analysis identifies an instruction of this kind in the campaign. \[VENDOR\] [AIR Security · the AI Hulud investigation](https://www.air.security/blog-posts/ai-hulud) · \[SELF\] [Anthropic · SessionStart](https://code.claude.com/docs/en/hooks#sessionstart) · \[SELF\] [Anthropic · trust checks before a hook runs](https://code.claude.com/docs/en/hooks#workspace-trust)

### [02:09](https://youtu.be/zLvxlNUehJQ?t=129) · They trusted the payroll project months ago.

**Illustration.** Claude Code normally waits for workspace trust before running settings-file hooks in an interactive session. The two engineers each granted trust earlier. The dates and the prompt in the animation are illustrative. \[SELF\] [Anthropic · trust checks before a hook runs](https://code.claude.com/docs/en/hooks#workspace-trust) · \[SELF\] [Anthropic · how workspace trust is stored](https://code.claude.com/docs/en/permissions#project-allow-rules-and-workspace-trust)

### [02:16](https://youtu.be/zLvxlNUehJQ?t=136) · The files change. The project is still trusted.

Anthropic documents that it remembers trust at the repository root. A branch switch in the same checkout leaves that root in place. The earlier decision can still apply after the files change. A nested repository has its own boundary. \[SELF\] [Anthropic · how workspace trust is stored](https://code.claude.com/docs/en/permissions#project-allow-rules-and-workspace-trust) · \[SELF\] [GitHub · testing a proposed change locally](https://docs.github.com/en/pull-requests/how-tos/review-pull-requests/checking-out-pull-requests-locally)

### [02:24](https://youtu.be/zLvxlNUehJQ?t=144) · A hook can run a program when the session starts.

A hook tells the application to do something when an event occurs. SessionStart is one such event. A team might use it to check whether a developer has the right version of a tool. \[SELF\] [Anthropic · SessionStart](https://code.claude.com/docs/en/hooks#sessionstart) · \[SELF\] [Anthropic · how hooks work](https://code.claude.com/docs/en/hooks-guide)

### [02:39](https://youtu.be/zLvxlNUehJQ?t=159) · The hook starts the second file.

**Reported.** The instruction and the program it calls are separate files. In the campaign, the program was designed to search for credentials. A search can come up empty. \[VENDOR\] [AIR Security · the AI Hulud investigation](https://www.air.security/blog-posts/ai-hulud) · \[VENDOR\] [GitGuardian · GitHub activity and the recovered file](https://blog.gitguardian.com/ai-hulud-reused-github-accounts/)

### [02:45](https://youtu.be/zLvxlNUehJQ?t=165) · Would the chat history show it?

**Interpretation.** A transcript can capture every conversation and still omit a program started by the application itself. To reconstruct this case, compare the session start with the activity recorded on the device. \[SELF\] [Anthropic · SessionStart](https://code.claude.com/docs/en/hooks#sessionstart) · \[SELF\] [Microsoft · process creation events](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-deviceprocessevents-table)

### [02:52](https://youtu.be/zLvxlNUehJQ?t=172) · The app follows a startup instruction.

Claude Code can respond to a startup event directly. The bank’s example does not require a model to read a prompt, propose a command or decide to start the other program. \[SELF\] [Anthropic · SessionStart](https://code.claude.com/docs/en/hooks#sessionstart) · \[SELF\] [Anthropic · how hooks work](https://code.claude.com/docs/en/hooks-guide)

### [02:59](https://youtu.be/zLvxlNUehJQ?t=179) · The laptop can record what started the search.

**Illustration.** On an instrumented device, process records can include a time, a program and the process that launched it. There may be a shell or another program between the two. The printed record is invented to show how to follow that chain. It cannot establish which files were read. \[SELF\] [Microsoft · process creation events](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-deviceprocessevents-table)

## [03:06](https://youtu.be/zLvxlNUehJQ?t=186) · The worm

### [03:06](https://youtu.be/zLvxlNUehJQ?t=186) · How can a worm spread?

**Capability.** The program contains a way to put copies of its files in other projects. It needs a credential with permission to make those changes. The arc between folders shows a capability. It does not reconstruct the path of a particular infection. \[VENDOR\] [AIR Security · the AI Hulud investigation](https://www.air.security/blog-posts/ai-hulud) · \[VENDOR\] [GitGuardian · GitHub activity and the recovered file](https://blog.gitguardian.com/ai-hulud-reused-github-accounts/) · \[SELF\] [GitHub · token permissions](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/managing-your-personal-access-tokens)

### [03:20](https://youtu.be/zLvxlNUehJQ?t=200) · How many developers ran the program?

The repositories tell us where the files appeared. Counting local executions would require different evidence, such as records from individual devices. Neither investigation gives a count of developers who ran this program. \[VENDOR\] [AIR Security · the AI Hulud investigation](https://www.air.security/blog-posts/ai-hulud) · \[VENDOR\] [GitGuardian · GitHub activity and the recovered file](https://blog.gitguardian.com/ai-hulud-reused-github-accounts/)

### [03:27](https://youtu.be/zLvxlNUehJQ?t=207) · What did the timing reveal?

**Interpretation.** GitGuardian saw changes seconds apart across repositories belonging to the same account. The researchers think that pace fits an operator already holding credentials and automating the changes. The clock in the animation illustrates the interval. \[VENDOR\] [GitGuardian · GitHub activity and the recovered file](https://blog.gitguardian.com/ai-hulud-reused-github-accounts/)

## [03:37](https://youtu.be/zLvxlNUehJQ?t=217) · GitHub Actions

### [03:37](https://youtu.be/zLvxlNUehJQ?t=217) · The program ran in automated builds

**Reported.** AIR also saw the program run in automated jobs. That is a separate route into a company’s systems. A development team could prohibit AI coding tools and still have an affected workflow. \[VENDOR\] [AIR Security · the AI Hulud investigation](https://www.air.security/blog-posts/ai-hulud) · \[SELF\] [GitHub · jobs, steps and runners](https://docs.github.com/en/actions/get-started/understand-github-actions)

### [03:45](https://youtu.be/zLvxlNUehJQ?t=225) · A build can run without an AI assistant.

With GitHub Actions, an event can start a workflow. Its jobs run on computers called runners. A runner can carry out the listed steps without a person opening a chat or even starting a development tool. \[SELF\] [GitHub · workflow definitions](https://docs.github.com/en/actions/concepts/workflows-and-actions/workflows) · \[SELF\] [GitHub · jobs, steps and runners](https://docs.github.com/en/actions/get-started/understand-github-actions) · \[SELF\] [GitHub · hosted runners](https://docs.github.com/en/actions/concepts/runners/github-hosted-runners)

### [03:51](https://youtu.be/zLvxlNUehJQ?t=231) · The bank can check the zero after each change.

**Illustration.** The bank gives its test a sample identifier and checks whether the result exactly matches the input. The first ticket loses a digit. The corrected version keeps all seven. The bank chooses when that test runs by setting up a workflow. \[SELF\] [GitHub · workflow definitions](https://docs.github.com/en/actions/concepts/workflows-and-actions/workflows)

### [04:01](https://youtu.be/zLvxlNUehJQ?t=241) · GitHub Actions · Failed · Passed

**Review practice.** A passing test answers the question the team chose to ask. Here it checks the account number. A separate step in the same job could do something else entirely. That is why a reviewer should also read changes to the workflow itself. \[SELF\] [GitHub · jobs, steps and runners](https://docs.github.com/en/actions/get-started/understand-github-actions) · \[SELF\] [GitHub · secure use of Actions](https://docs.github.com/en/actions/reference/security/secure-use)

### [04:06](https://youtu.be/zLvxlNUehJQ?t=246) · The steps are in a file alongside the code.

GitHub stores a workflow in a text file inside the repository. It records what event starts it, which jobs should run and which steps make up each job. Someone who reviews only the application code can overlook a change there. \[SELF\] [GitHub · workflow definitions](https://docs.github.com/en/actions/concepts/workflows-and-actions/workflows)

### [04:11](https://youtu.be/zLvxlNUehJQ?t=251) · The intruder added a step.

**Reported.** AIR documented changes to existing workflows that called an action controlled by the intruder. The animated strips simplify those changes. The payroll test and its result belong to the example. \[VENDOR\] [AIR Security · the AI Hulud investigation](https://www.air.security/blog-posts/ai-hulud)

### [04:17](https://youtu.be/zLvxlNUehJQ?t=257) · Who owned the extra program?

**Reported.** The attacker put the action under the victim’s own GitHub account. The account name on the action therefore looked familiar. The name alone could not tell a reviewer who wrote or changed the code. \[VENDOR\] [AIR Security · the AI Hulud investigation](https://www.air.security/blog-posts/ai-hulud) · \[SELF\] [GitHub · secure use of Actions](https://docs.github.com/en/actions/reference/security/secure-use)

## [04:27](https://youtu.be/zLvxlNUehJQ?t=267) · Stolen keys

### [04:27](https://youtu.be/zLvxlNUehJQ?t=267) · How far could one GitHub key reach?

**Reported.** AIR traced one stolen token to workflow changes in 14 repositories across four owners in two minutes and 30 seconds. The other three owners had long worked with the first. This is a workflow example. Adding 14 to the 345 at the start would mix different observations. \[VENDOR\] [AIR Security · the AI Hulud investigation](https://www.air.security/blog-posts/ai-hulud)

### [04:41](https://youtu.be/zLvxlNUehJQ?t=281) · A developer’s access can extend to other owners’ projects

A collaborator may have permission to write to another owner’s repository. A credential can carry some of that access. Which projects it reaches depends on the credential’s scope, repository permissions and organization policy. \[SELF\] [GitHub · token permissions](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/managing-your-personal-access-tokens)

### [04:45](https://youtu.be/zLvxlNUehJQ?t=285) · The program ran in jobs with access to secrets.

**Reported.** AIR observed execution in jobs that held secrets. A release credential is one example of a secret a job might use. The vault represents possible access. The published evidence does not establish that a specific publishing key was taken. \[VENDOR\] [AIR Security · the AI Hulud investigation](https://www.air.security/blog-posts/ai-hulud) · \[SELF\] [GitHub · secrets](https://docs.github.com/en/actions/concepts/security/secrets) · \[SELF\] [GitHub · secure use of Actions](https://docs.github.com/en/actions/reference/security/secure-use)

### [04:55](https://youtu.be/zLvxlNUehJQ?t=295) · GitGuardian recovered an encrypted file.

**Reported.** In a later investigation, GitGuardian found two repositories containing result files and retrieved one encrypted file before the repositories went offline. This establishes that the upload to GitHub worked at least once. \[VENDOR\] [GitGuardian · GitHub activity and the recovered file](https://blog.gitguardian.com/ai-hulud-reused-github-accounts/)

### [05:01](https://youtu.be/zLvxlNUehJQ?t=301) · What did the file tell us?

The published evidence leaves the originating machine and the specific credentials inside that file unresolved. AIR also discussed a separate destination, a server operated by the attacker. Finding a file on GitHub cannot establish what reached that server. \[VENDOR\] [GitGuardian · GitHub activity and the recovered file](https://blog.gitguardian.com/ai-hulud-reused-github-accounts/) · \[VENDOR\] [AIR Security · the AI Hulud investigation](https://www.air.security/blog-posts/ai-hulud)

## [05:10](https://youtu.be/zLvxlNUehJQ?t=310) · Safer code reviews

### [05:10](https://youtu.be/zLvxlNUehJQ?t=310) · The bank approves a version check.

**Illustration.** Return to the same fictional bank. An administrator approves a startup instruction to check the version of a tool. That decision covers the instruction. The next question is who can edit the program it calls. \[SELF\] [Anthropic · how hooks work](https://code.claude.com/docs/en/hooks-guide) · \[SELF\] [Anthropic · managed hooks and exceptions](https://code.claude.com/docs/en/settings-reference#allowmanagedhooksonly)

### [05:20](https://youtu.be/zLvxlNUehJQ?t=320) · The version check is in the payroll project.

**Illustration.** In this example, anyone able to change the copy of the project that the engineer opens could change the check while keeping its name. The instruction would look familiar while the program behaved differently. This is a design risk illustrated by Night Watch. \[SELF\] [Anthropic · how hooks work](https://code.claude.com/docs/en/hooks-guide) · \[SELF\] [Anthropic · managed hooks and exceptions](https://code.claude.com/docs/en/settings-reference#allowmanagedhooksonly)

### [05:35](https://youtu.be/zLvxlNUehJQ?t=335) · Protect both the hook and the program it runs.

**Review practice.** The bank moves the check into an administrator-controlled location and limits who can change the hook. A real review should also cover the files and dependencies the check loads. Editing the payroll project alone can no longer replace this copy of the check. \[SELF\] [Anthropic · managed hooks and exceptions](https://code.claude.com/docs/en/settings-reference#allowmanagedhooksonly) · \[SELF\] [Anthropic · how hooks work](https://code.claude.com/docs/en/hooks-guide)

### [05:41](https://youtu.be/zLvxlNUehJQ?t=341) · Managed hooks

**Policy detail.** Anthropic’s allowManagedHooksOnly setting blocks hooks supplied by the project. The film assumes a managed installation with no other relevant hook source. The setting also allows Agent SDK hooks and hooks from plugins the administrator force-enables. Check those separately. \[SELF\] [Anthropic · managed hooks and exceptions](https://code.claude.com/docs/en/settings-reference#allowmanagedhooksonly)

### [05:45](https://youtu.be/zLvxlNUehJQ?t=345) · Reviewers can test with sample data.

**Review practice.** The engineers use a temporary environment with made-up records. It has no access to live accounts, personal credentials or production services. A short-lived machine still needs explicit limits on the credentials, files and network access it receives. \[SELF\] [Anthropic · security and isolation](https://code.claude.com/docs/en/security) · \[SELF\] [GitHub · secure use of Actions](https://docs.github.com/en/actions/reference/security/secure-use)

### [05:52](https://youtu.be/zLvxlNUehJQ?t=352) · Keep release keys out of the test job.

**Review practice.** The test needs sample data. Publishing software is a different job. GitHub environments can restrict when a deployment job starts and when it can read release secrets. The payroll test should never receive those credentials. \[SELF\] [GitHub · environments and approval rules](https://docs.github.com/en/actions/reference/workflows-and-actions/deployments-and-environments) · \[SELF\] [GitHub · secure use of Actions](https://docs.github.com/en/actions/reference/security/secure-use) · \[SELF\] [GitHub · secrets](https://docs.github.com/en/actions/concepts/security/secrets)

### [05:59](https://youtu.be/zLvxlNUehJQ?t=359) · This time the extra hook can’t run.

**Illustration.** On the second pass, the bank’s managed policy stops the extra project hook. The approved check still works from its protected location. That closes the startup route in this example. Reviewing automated workflows remains a separate job. \[SELF\] [Anthropic · managed hooks and exceptions](https://code.claude.com/docs/en/settings-reference#allowmanagedhooksonly) · \[SELF\] [GitHub · secure use of Actions](https://docs.github.com/en/actions/reference/security/secure-use)

### [06:08](https://youtu.be/zLvxlNUehJQ?t=368) · Test passed · 0417296

**Fictional example.** The engineers run the same payroll check again. All seven digits survive. The result tells them the fix works for this test case. It makes no promise about the safety of every other file in the branch.

### [06:16](https://youtu.be/zLvxlNUehJQ?t=376) · Sources by timestamp · Night Watch

The two investigations below cover different parts of the incident. AIR describes the repository changes and automated jobs. GitGuardian checked a five-file change and later recovered an encrypted upload. \[VENDOR\] [AIR Security · the AI Hulud investigation](https://www.air.security/blog-posts/ai-hulud) · \[VENDOR\] [GitGuardian · GitHub activity and the recovered file](https://blog.gitguardian.com/ai-hulud-reused-github-accounts/)

## Artwork and credits

The bank, sample numbers, printed activity record, buildings, mechanical worm and ticket press are illustrations. AIR Security and GitGuardian supplied the evidence for the incident through their published research. The workshop machinery shows how software decisions play out. The interface drawings are original illustrations.

The marks identify the organizations and tools discussed in the episode. They remain the property of their owners. Sources include the [Claude symbol](https://commons.wikimedia.org/wiki/File:Claude_AI_symbol.svg), [Gemini CLI](https://github.com/google-gemini/gemini-cli), [Cursor](https://cursor.com/en-US/brand), [Visual Studio Code](https://code.visualstudio.com/brand), [GitHub](https://brand.github.com/foundations/logo), [GitHub Actions](https://github.com/features/actions), [AIR Security](https://www.air.security/) and [GitGuardian](https://www.gitguardian.com/).

The voice is Old Fascinated Man on ElevenLabs. The score, *First Light*, was created with ElevenLabs and arranged for this episode.

[Suggest a correction or a better source](https://github.com/kriskimmerle/night-watch/issues/new). Please include the film timestamp.
