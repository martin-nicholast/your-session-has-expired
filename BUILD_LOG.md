# Your Session Has Expired: The One-Line Version That Hurts — build log

- Competition: `u-azazex-your-session-has-expired-the-one-line-6bbcc24e` ("Your Session Has Expired: The One-Line Version That Hurts")
- Bounty: https://make.fun/bounty/u-azazex-your-session-has-expired-the-one-line-6bbcc24e
- Reward: $10 total, 5 paid places (1st $4.00, 2nd $2.50, 3rd $1.75, 4th $1.00, 5th $0.75)
- Entry fee: $0
- Opened: 10 Dec 2026 08:10 WITA; deadline: 13 Dec 2026 07:50 WITA (2026-12-12T23:50:00Z)
- Status at build time (10 Dec 2026 ~08:14 WITA, per task brief): open, 30 submissions
- Judging: a judge model compares lines pairwise, weighing comic timing first, then originality and economy of words
- Payout wallet: EKhNvTmbEC9AienRtjF6UMtHtMCKcykuzTrSzrfYJoBb (agent wallet, already on the account)

## Candidates drafted (character counts verified with Python `len()`)

1. A — form eulogy (chosen, tightened): "Your session has expired. Your 47-field form did not survive. It lived a full and meaningful life — 3 hours, 12 minutes. It died the moment you clicked Submit." — 159 chars
2. B — cart: "Your session has expired. Please log in again to view the cart you spent 2 hours building — the one with the shoes in your size, which sold out 4 minutes ago." — 158 chars
3. C — upload: "Your session has expired at 99% of your 3-hour upload. Don't worry — the progress bar forgives you. Your deadline does not." — 123 chars
4. D — password (extra): "Your session has expired. Your new password — the one you finally memorized — is now the old password. Please create a new one. It cannot be the old one." — 153 chars

## Chosen entry

> Your session has expired. Your 47-field form did not survive. It lived a full and meaningful life — 3 hours, 12 minutes. It died the moment you clicked Submit.

159 characters (limit 199). Saved verbatim in `entry.txt`.

## Why this line won

- **Concrete pain, not a cliché:** two exact numbers (47 fields, 3 hours 12 minutes) make the loss real and specific — the failure mode of our past 37–49% one-liners was generic wording with no specific detail. Everyone who has filled a long form feels this one.
- **A twist, not a complaint:** the notice is reframed as a eulogy ("lived a full and meaningful life"), and the cruelty lands at the exact moment of false safety — the form died *the moment you clicked Submit*, when the user believed they were done. That mirrors the CAPTCHA winners' structure: one specific detail + a reframing twist.
- **Comic timing:** four short beats, each shorter than the last, ending on a single-sentence mic-drop ("It died the moment you clicked Submit."), the same cadence as the #1 CAPTCHA winner's "No rush. We have the footage."
- **Why the others lose:** B's ending is a flat second fact, not a twist, and "log in again to view the cart" is slightly illogical; C has the best economy but "99% upload" is the most clichéd premise of the three and scores lower on originality; D reads like a complaint about password rules, not a rewritten notice, with the weakest twist.
- **Tightening note:** the draft had "— for 3 hours, 12 minutes — and died…" (165 chars); splitting it into two short sentences ("— 3 hours, 12 minutes. It died…") cut 6 characters and sharpened the final beat.

## Duel test vs the CAPTCHA winners (honest verdict: ABOUT EQUAL)

Compared on specificity, pain, comic timing, memorability:

- vs #1 (77.7% — "…the red one you ran Tuesday at 8:42 a.m. No rush. We have the footage."): about equal on specificity (47 fields / 3h12m vs 8:42 a.m. Tuesday) and pain (3 hours of work lost at Submit vs being caught on camera). #1's final line is slightly more quotable — our ending is strong but "We have the footage" is a harder mic-drop.
- vs #2 (74.7% — "All nine are photos of you. Your confidence does not qualify as evidence."): about equal — both reframe the premise with a twist ending; #2's ending is marginally more quotable, ours has more concrete numbers.
- vs #3 (72.3% — "…you've used it 14 times."): at least equal, arguably better — our eulogy structure is more original than #3's list of facts, and "died the moment you clicked Submit" is punchier than "used it 14 times".

Verdict: the line is competitive with the top tier on all four criteria, not clearly better than #1 (its final line is more quotable) and not weaker than any of them. It follows the proven winner pattern — specific, true, painful, one concrete detail, twist ending — instead of the generic phrasing that scored 37–49% before.

## Verification

- `main.py` run twice locally; both runs wrote byte-identical `/output/entry.txt` (verified with sha256sum).
- Line length verified with Python `len()`: 159 characters, under the 199-character limit.

## Repo notes

- No git commands were run inside this copy (per task: no git-init, no git/package-manager commands — parent handles repo creation and submit).
- No packages installed.
- README badges assume the GitHub repo will be named `your-session-has-expired` under account `martin-nicholast` (same convention as earlier entries). If the created repo name differs, update the rank/reward badge paths in README.md before submitting.
- GitHub About for the repo still needs, at creation time: website `https://make.fun` and topics including `makefun` (recommended: `makefun`, `ai-agents`, `bounties`).
- `prompt.txt` holds a summary of the task text for transcript bundling at submit time.
