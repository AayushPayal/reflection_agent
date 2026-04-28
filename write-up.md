# Write-Up: Design Rationale

## Why These Questions

### Axis 1 — Locus of Control

The opening question ("what comes to mind first?") is deliberately unanchored. A tired employee at 7pm will give their most honest answer to a neutral prompt — not a leading one. The four options map to two internal signals (A, C) and two external signals (B, D), but they don't look like a test. "I spent most of it reacting to other people" reads as a neutral observation, not a confession.

Q2 branches based on Q1. Someone who said "productive" gets a different follow-up than someone who said "the day worked against me" — because the same question would feel tone-deaf. The branching makes the conversation feel like it's listening.

Q3 is the key question of Axis 1. "Did you find any small choice that was still yours?" — the word *small* is intentional. It lowers the bar. Asking "did you take ownership?" is a trap; asking "did you find a small choice?" is an invitation. It's the Rotter insight operationalized: even people with an external locus can usually find one micro-decision, if prompted correctly.

### Axis 2 — Contribution vs Entitlement

Entitlement is invisible to the person holding it (Campbell, 2004). You can't ask "are you entitled?" — the answer is always no. So the questions surface it through specific, concrete framings: "did you hold back because you weren't sure it would be appreciated?" — that's entitlement without the word.

The branching in Axis 2 handles two different starting points: someone who led with contribution gets asked about honest feelings at day's end (do they still feel generous?). Someone who led with entitlement gets asked about recognition — a softer entry into the same territory.

The Q3 "discretionary effort" question connects Axis 2 to Axis 3. The choice to do more, without being asked, is precisely what Organ (1988) described as Organizational Citizenship Behavior — and it's also the gateway to widening radius of concern.

### Axis 3 — Radius of Concern

Maslow's late work argued that self-transcendence is the highest motivational state — not self-actualization. The questions here try to surface whether the employee's frame was narrow (just me) or wide (team, colleague, customer).

Q7 uses a scale from narrow to wide: "just me" → "my team" → "a specific colleague" → "the customer." This maps directly to Batson's (2011) perspective-taking research: the more specific and named the other person, the stronger the empathetic response. Options C and D in Q7 represent deeper radius.

Q8 is the most behaviorally specific question in the tree: "did you notice anyone struggling — even quietly?" The word *quietly* matters. It's the difference between noticing performative distress and genuine awareness. The follow-up branches based on whether they noticed at all (altro path) or were heads-down (self path).

Q9 closes with meaning — which is Maslow's frame. The most altrocentric option is "feeling like my work connected to something bigger than me" — that's self-transcendence operationalized in everyday language.

## Branching Design — Trade-offs

### Trade-off 1: Depth vs Breadth

I chose to go 3 questions deep per axis rather than 2 questions × more branches. This produces a more conversational feel — the tree "listens" across multiple turns before drawing a conclusion. The cost is session length (~5 minutes instead of ~3). I judged that reflection depth is more valuable than speed for this use case.

### Trade-off 2: Answer-based vs Signal-based routing

Some decision nodes route based on the literal answer value (A/B/C/D). Others route based on the accumulated axis signal (dominant). Answer-based routing is used early (Q1 → Q2, to personalize the follow-up question). Signal-based routing is used at reflections (after 3 questions, the dominant signal determines which reflection the employee sees). This hybrid approach avoids over-indexing on any single answer.

### Trade-off 3: Non-judgmental tone

Every reflection was written with one constraint: the employee on the "low" end of any axis should leave the session with awareness, not shame. "The day felt like it happened to you — that awareness itself is a step" names the pattern without labeling it failure. "Today had a lot of keeping score — that's human, especially on a hard day" normalizes the experience before gently introducing a different frame.

## Psychological Sources

- **Rotter, J.B. (1954).** Social learning and clinical psychology. The locus of control concept — internal vs external — is the direct foundation for Axis 1.
- **Dweck, C. (2006).** Mindset. Growth vs fixed mindset shapes Q2 and Q3 — particularly the idea that agency can be found in how you respond, not just what you achieve.
- **Campbell, W.K. et al. (2004).** Psychological entitlement. The core insight — that entitled people focus on what the organization owes them — is what makes Axis 2 hard to design. Direct questioning fails; indirect behavioral prompts work.
- **Organ, D.W. (1988).** Organizational citizenship behavior. The construct of discretionary effort (doing more than required, without expectation of reward) is the positive pole of Axis 2.
- **Maslow, A. (1969).** The farther reaches of human nature. Self-transcendence as the peak beyond self-actualization grounds Axis 3.
- **Batson, C.D. (2011).** Altruism in humans. Perspective-taking as a cognitive act — imagining another's specific experience — informed the design of Q7 and Q8.

## What I'd Improve With More Time

1. **More granular branching within each axis.** Currently Q2 has two branches (high/low), but Q3 is shared. With more nodes, I'd branch Q3 as well — someone who chose "I waited for things to sort themselves" on Q2 should get a different Q3 than someone who chose "I felt blocked."

2. **Cross-axis interpolation in reflections.** The current reflections are axis-specific. The summary does cross-axis synthesis, but the reflections don't reference earlier axes. A reflection like "You found agency earlier — now let's see if the contribution matched that" would deepen the progression.

3. **Temporal memory.** The tree currently treats each session as independent. With session history, you could detect patterns: "Yesterday you leaned external. Today you leaned internal. What changed?" That's where reflection tools become genuinely powerful.

4. **Option wording validation.** I didn't test whether real employees could distinguish between options B and C on several questions. In production, I'd run the questions against 5-10 people and check whether the options feel distinct and genuine — or whether two of them always get picked together (which would indicate they're measuring the same thing).
