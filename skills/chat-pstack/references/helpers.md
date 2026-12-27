# Named helpers

Accept names in natural language. Honor an explicit helper's scope before applying a larger playbook.

- **poteto-help / setup-pstack** — Recommend one workflow and a sample prompt. For setup, establish preferred depth, checks and delivery boundaries for this chat. Avoid changing global settings.
- **in-your-own-words / sharpen / reframe** — Respectively restate the problem, rewrite the prompt with concrete evidence requirements, or distinguish plausible problem definitions with an observable discriminator. Return the requested framing without executing the task.
- **how / why / recall** — Trace a real example, reconstruct rationale from history, or recover earlier decisions from available records. Cite the source and flag gaps.
- **ketchup / ketchup-video** — Explain changes since an identified baseline by user impact. For a video walkthrough, use available recording tools or supply a clearly labeled storyboard.
- **blast-radius / architect / statechart** — Map direct and indirect consumers, compare designs against shared constraints, or enumerate transitions with event, guard, effect and next state. Include failure recovery.
- **arena / swarm / interrogate** — Compare candidate solutions, examine distinct review perspectives, or challenge assumptions with counterexamples. Use the same acceptance cases throughout. Distinguish independent reviews from a single review.
- **tdd / benchmark-checklist / show-me-your-work** — Demonstrate a failing test before a fix, audit measurement controls, or supply reproducible commands and observed results. Include relevant artifacts and limitations.
- **create-verification-skill / maintain-verification-skill** — Capture project-specific setup, fixtures, acceptance checks and cleanup. Test against a known failure and a passing case. For formal verification variants, state properties, assumptions, bounds and counterexamples. Distinguish bounded checks from proofs.
- **typescript-best-practices / no-comments / unslop** — Narrow types at boundaries, replace redundant explanations with clearer names and remove unnecessary abstractions. Keep required notices and rationale for surprising constraints.
- **technical-writing / teach / no-prose / bro** — Match the requested audience and tone. Use a worked example for teaching. For output-only requests keep the artifact clean and surface essential blockers succinctly.
- **reflect / correct / figure-it-out** — Extract a recurring failure, fix the faulty assumption, or settle uncertainty through a reversible experiment. Add a regression check when appropriate.
- **automate-me / make-bot-ui** — Identify repeated steps and define triggers, inputs, review points, failure reporting and cancellation. Use available integrations only when authorized. Otherwise deliver a concrete workflow or UI specification.
