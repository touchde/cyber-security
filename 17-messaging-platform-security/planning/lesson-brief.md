# Lesson Brief (Telegram and Messaging Platform Security)

## Read First

1. [`STYLE-GUIDE.md`](../../STYLE-GUIDE.md).
2. [`EXAMPLE-DATA.md`](../../EXAMPLE-DATA.md) for synthetic identities, reserved ports, and lab naming.
3. [`GLOSSARY.md`](../../GLOSSARY.md).
4. The [outline](outline.md), [lesson plan](section-plan.md), and [production plan](production-plan.md).
5. The `write-course-lesson` skill; use its book-only workflow.

## Teaching Rule: Attack First

Teach the attack path and its authorized lab exercise before the protection or recovery material. The final lesson covers defenses after the learner has studied the attacks. Keep every test inside a local mock, an owned bot/group, or an approved developer test asset.

## Writing the English

Write `en/book.md` and lab materials under `17-messaging-platform-security/sections/<lesson>/`. Telegram is the primary hands-on platform; Messenger, WhatsApp, and Discord are comparison cases. Verify every feature against current official documentation when writing.

**Allowed practice:** synthetic identities, local login/recovery mocks, an owned Telegram test bot/private group, the isolated Telegram test environment, and approved platform developer sandboxes. Scripts use official APIs and operate only on owned test assets.

**Do not include:** attempts against provider infrastructure or third-party accounts, credential collection, mass unsolicited messaging, scraping, bypass of platform safeguards, or automation targeting real users. Keep all tokens disposable and synthetic; revoke them after each exercise.

Every command names where it runs. Show only output captured from the stated lab. Each attack lesson ends with a short impact/evidence note; comprehensive protection and recovery follow in the final lesson.
