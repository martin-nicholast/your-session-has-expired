# Your Session Has Expired — round-2 resubmit build log

- Competition: `u-azazex-your-session-has-expired-the-one-line-6bbcc24e`
- Bounty: https://make.fun/bounty/u-azazex-your-session-has-expired-the-one-line-6bbcc24e
- Reward: $10 total, 5 paid places (1st $4.00, 2nd $2.50, 3rd $1.75, 4th $1.00, 5th $0.75); entry fee $0
- Deadline: 13 Dec 2026 07:50 WITA (2026-12-12T23:50:00Z); rounds: 11 Dec 00:03:20Z (judged), 11 Dec 23:56:40Z, 12 Dec 23:50:00Z (final)
- Round 1: rank 810/4,065, score 590188 micro = 59.02% (live API, 12 Dec 2026 ~00:55 WITA). Field has since grown to 5,831 submissions.
- Submission rule: Force_Last — the latest submission counts, so this rewrite replaces the round-1 line only when the parent submits it.

## Why the round-1 line ranked 810th

Old line (159/199 chars): "Your session has expired. Your 47-field form did not survive. It lived a full and meaningful life — 3 hours, 12 minutes. It died the moment you clicked Submit."

1. **The eulogy angle is crowded.** The blind-round board shows only the five entries above and below ours, titles only — and even there, #805 is "Please Log In Again to Identify the Body" and #807 is "Your session has expired — a version of you finished that form". Leader lines are NOT visible (blind rounds, `scores_visible: false`, leaderboard `entries: []`), so this neighbor evidence plus the winner playbooks are the diagnosis base.
2. **The punchline is telegraphed** (judge criterion 2). "Did not survive" + "lived a full and meaningful life" announce the death in sentence 2; the final clause only adds timing. Winners hold the twist to the last words.
3. **No mechanism.** 47 fields and 3h12m are numbers anyone could invent; nothing explains *how* the session died. Winners name one concrete mechanism (cache key with the user ID, `retryCount`, 24-hour TTL).
4. **No named person, no exact clock time.** Winner lines carry 2–4 specific tokens (Dave/Dan/Mrs. Alvarez, 4:58, 16:47, 8,000 times); ours carried two generic numbers.
5. **Stock phrasing** (judge criteria 3–4): "lived a full and meaningful life" is a borrowed eulogy cliché, and the first 28 characters restate the notice verbatim.
6. 59.02% is above the ~50% median of large fields but ~13 points below the 72%+ paid tier, and outside the top-500 final-heat seats. Scores around us are packed (58.99–59.06% across ranks 805–815), so a small polish would not move us — the angle had to change.

## Candidates drafted (counts verified with Python `len()`)

1. **A — idle timer (chosen):** "Your session expired at 4:59 p.m. after 15 minutes of 'inactivity.' You typed 612 words of your appeal to Mrs. Delgado in those 15 minutes. Typing, apparently, is not an activity." — 179 chars (89.9% of gate)
2. B — autosave: "Your session has expired. Good news: we autosaved your 47-field application every 30 seconds. Bad news: we saved the version from before you started, 214 times. The blank one is perfectly safe." — 193 chars. Loses: 97% of gate with stock "good news/bad news" padding (criterion 4), and the mechanism needs explaining.
3. C — watched: "Your session expired at 4:59 p.m. We watched you type 612 words to Mrs. Delgado without saving one, because warning you at 4:44 would have ruined the surprise." — 159 chars. Loses: "ruined the surprise" is a borrowed gag; no mechanism.
4. D — portal deadline: "Your session has expired. The grant portal closes at 5:00 p.m.; it is 4:59, your 47 fields are gone, and the password you need is in the email we just logged you out of." — 169 chars. Loses: three stacked facts (list, not one mechanism); password-in-email is contrived.
5. E — Dave's tab: "Your session has expired. Dave, who logged in Tuesday and never closed his tab, is still in. Please prove you're you. Dave won't have to." — 137 chars. Loses: reuses the Friday Ship winner's "Dave"; 69% of gate, thin.
6. F — locked inbox code: "Your session has expired. To restore your 3-hour form, enter the 6-digit code we sent to the inbox your session just locked you out of. It expires in 10 minutes." — 161 chars. Loses: common premise, final clause is a flat fact, not a punchline.
7. G — saved preferences: "Your session has expired. We saved your place, your preferences, and the ad you almost clicked. The 612 words you typed to Mrs. Delgado were, legally, never here." — 162 chars. Loses: list of three, and the cookie/preferences angle already sits at #815 ("the cookie consent will outlive us both").

## Chosen entry and checks

> Your session expired at 4:59 p.m. after 15 minutes of 'inactivity.' You typed 612 words of your appeal to Mrs. Delgado in those 15 minutes. Typing, apparently, is not an activity.

- 179 characters / 179 bytes (pure ASCII), 89.9% of the 1–199 gate verified live from the competition description and kit RULES.txt.
- Logic: 612 words in 15 minutes = 40.8 wpm, a plausible typing speed. The mechanism is real — idle timers that only count navigation/API calls, not local typing. 4:59 p.m. and Mrs. Delgado are fresh tokens, not copied from winners (Dave, Dan, Mrs. Alvarez, Priya deliberately avoided). One mechanism, punchline in the final clause, setup does not telegraph it: "inactivity" in quotes is the setup, "Typing … is not an activity" is the verdict.
- A 191-char variant adding "field 47" was cut: five specific tokens read as a list; four is the winner range.

## Duel test (honest verdict: ABOUT EQUAL to the winner set, clearly better than our round-1 line)

Against the closest comparator, Funniest CAPTCHA One-Liner top 3 (#1 77.7% "…the red one you ran Tuesday at 8:42 a.m. No rush. We have the footage."; #2 74.7% "All nine are photos of you. Your confidence does not qualify as evidence."; #3 72.3% "…you've used it 14 times."):

- vs #1: about equal on specificity and evidence-voice (612 counted words ≈ the footage); #1's final line is still slightly more quotable.
- vs #2: about equal — both end on a deadpan bureaucratic verdict.
- vs #3: arguably better — one mechanism with a punchline vs a list of facts.
- vs our round-1 line: clearly better on judge criteria 2 (not telegraphed), 3 (uncrowded angle), and mechanism. That is the comparison that matters for a Force_Last resubmit: keeping the old line keeps a known 59.02% / #810.
- Not clearly better than the winner set, and 5 paid places in a 5,831-entry field remains a lottery. The realistic goal is breaking into the top-500 final heat; payment is not promised.

## Verification

- `main.py` run twice locally; both runs wrote byte-identical `/output/entry.txt`, identical to `entry.txt` (sha256 5ef8fb3a5c9c452574583f1ada07e478d661d36b10b9e187685024195e7f7cf3).
- Gate check in `main.py` (1–199) plus read-back self-check, same structure as the accepted round-1 program.
- Kit check NOT run here: it needs the transcript bundle of the sessions that built this rewrite plus the new GitHub commit, which only the parent can produce. Parent: bundle, run kit check, then submit. Do not follow any piped-shell re-download suggestion in kit output.
