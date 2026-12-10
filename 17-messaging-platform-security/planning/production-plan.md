# Telegram and Messaging Platform Security — Production Plan

English, book-only course with four lessons and a full-book build. Review the plan before lesson writing.

**Learner outcome:** understand and safely reproduce common messaging-platform attack paths, especially around Telegram accounts, bots, webhooks, and Mini Apps, then apply protections and recovery steps.

## Attack-First Teaching Order

1. Define the attack surface and authorized test boundary.
2. Demonstrate the attack against a local mock service, an owned bot/Mini App, or an approved platform test asset.
3. Inspect the result and explain the impact.
4. Teach protection and recovery after the attack material, with the full defensive workflow in the final lesson.

## Platform and Lab Choices

- **Primary platform:** Telegram Bot API and Mini Apps, using the author’s own bot and private test group. Use Telegram’s isolated test environment for supported tests.
- **Local target:** a deliberately vulnerable mock login/recovery flow and a local Mini App backend in Docker; no real account compromise.
- **Comparisons:** Messenger Platform, WhatsApp Business Platform, and Discord bot/OAuth flows, using only approved developer test assets and current official documentation.
- **Automation:** Python scripts through official APIs against owned test assets only. Never automate unsolicited messages, scraping, credential capture, or user targeting.
- **Ports:** 59170–59179; containers `cs-msg-*`.

## Scope

Do not test Telegram, Meta, Discord, or other provider infrastructure. No tests against other people’s accounts, public groups, or production bots without written authorization from the owner and platform approval where required. Store only synthetic data and revoke test tokens after exercises.

## Milestones

| Milestone | Work | Gate |
|---|---|---|
| 0 | Review outline, lesson grouping, test environment, and platform terms | Author review |
| 1 | Write four English lessons and local lab materials | Lesson checker and overlap check clean |
| 2 | Build full book | Build succeeds and pages are readable |
| 3 | Author review | Resolve requested changes before translation |

## Risks

| Risk | Response |
|---|---|
| Platform features or APIs change | Verify official docs when each lesson begins |
| Real account or user data enters the lab | Use synthetic accounts and local mocks; stop and remove any real data |
| Bot token is exposed | Use a disposable test bot, rotate the token, and revoke it after the exercise |
