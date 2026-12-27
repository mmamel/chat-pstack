# Construction

## Feature

Identify prerequisites, independent slices, shared writes and the smallest safe unit of work. Choose a state machine for mutually exclusive modes, a registry for repeated dispatch or a typed record for repeated data assumptions.

Walk through one user action, its data shape, state owner and visible result. Define empty, invalid, interrupted and repeated cases as relevant. Trace the closest existing implementation. Build the smallest end-to-end path, verify it from the caller, then fill in edge cases. When modifying a shared primitive, list its consumers and check each affected surface. Record any compatibility or rollout decision.

## Refactoring

Freeze behavior with representative inputs and observable outputs, including failures and side effects. Introduce one seam, move one caller, then compare old and new results. Preserve ordering, timing and public types where promised. Migrate remaining callers, search for dynamic references and remove obsolete paths only after checking compatibility. Separate newly discovered behavioral changes from the refactor.

## Prototype

Write down the decision and the observation that would change it. Build the cheapest isolated experiment with representative data. Compare alternatives under identical conditions. Report the observation, recommendation and shortcuts that prevent production use. Keep experiments out of the shipping diff unless requested.

## Visual parity

Freeze the baseline and comparison harness before edits. For pixel-exact work, measure the changed pixel count per state and require zero differences. Never regenerate a baseline or loosen a threshold to pass.

Capture reference and candidate at identical viewport, pixel ratio, zoom, theme, data, fonts and interaction state. Wait for layout and control motion. Compare overlays or pixel differences, localize mismatches to geometry, typography or paint, and correct shared causes first. Repeat at narrow and wide widths and check focus and overflow. Without matching captures, state which comparisons remain open.

## Authoring a skill

Collect realistic positive prompts and near misses. Put trigger conditions and purpose in the description. Keep the entry point short and link specialized procedures directly. Use the host's skill creation process, validate the package and test a representative task. Distinguish a prepared package from a confirmed installation.

## Eval

Give each variant an isolated copy of the same starting state. Withhold grading criteria from candidates, check objective results first and flag any run that saw another solution or missed the intended treatment.

Choose representative tasks, a held-out set, a rubric and failure criteria before examining outputs. Run baseline and candidate with equal inputs, tools and budgets. Hide labels and shuffle order for judging where possible. Report paired wins, ties, losses, regressions and illustrative failures. Disclose small samples and any lack of blinding.
