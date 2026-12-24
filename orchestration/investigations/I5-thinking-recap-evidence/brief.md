# I5: Thinking/Recap Schema → Evidence Tiers

## Best-Fitting Model
- **Primary**: gem-4 (HELIUM T1) — Q01 evidence tiers at claim level
- **Secondary**: gpt docs (Existence as Boundary) — thinking blocks (113/106) and reasoning_recap blocks (72/65)
- **Tertiary**: gem-1 through gem-4 — Gemini "Finished thinking" summaries (16 in HELIUM, 0 in others)

## Hypothesis
ChatGPT's thinking/recap structure (distinguishing raw model reasoning from compressed summaries) can be formalized as a meta-schema that maps onto HELIUM's "evidence tiers" (Q01). Gemini's "Finished thinking" summaries serve a similar but coarser function. The three systems (ChatGPT thinking/recap, Gemini thinking summaries, HELIUM evidence tiers) form a hierarchy of evidence granularity.

## Browser Context
- gpt tabs: ChatGPT 3902cfa7 / 6b2d48b4
- gem-4 tab: https://gemini.google.com/app/121a1efea03cc607?pli=1
- All gem tabs for "Finished thinking" summaries

## Key Passages to Trace
1. gpt docs: thinking blocks vs. reasoning_recap blocks (counts: 113/106 thinking, 72/65 recaps)
2. gem-4 Q01: "Evidence tiers must be assignable at claim level. Candidate-wide summaries must not elevate unsupported claims."
3. gem-4: 16 "Finished thinking" summaries (coarser than ChatGPT's full thinking blocks)

## Investigation Steps
- [ ] Count and classify thinking vs. recap blocks in gpt docs
- [ ] Map thinking→evidence tier, recap→candidate summary
- [ ] Check if Gemini's "Finished thinking" summaries fit as a third tier
- [ ] Write synthesis to synthesis.md
