# Diagnosis

## Investigation

Keep it read-only. Start at the public entry point and follow one representative input through state changes and outputs. Cite files and symbols. For historical intent, check the introducing change and discussion. Separate evidence, inference and the missing observation that could overturn the answer.

## Bug fix

Bisect the path with probes at intermediate boundaries and remove speculative edits when the evidence refutes them. When making separate commits, put the reproduction before the fix.

Record expected and actual behavior, revision, inputs and timing. Shrink the failure to a repeatable example. Locate the first point where state diverges. Predict what a competing explanation would produce and check it. Capture the failing behavior in a regression test when practical. Fix the owning layer, rerun the reproduction unchanged, and exercise a nearby unaffected case. If reproduction fails, report the uncertainty and avoid claiming a confirmed cause.

## Runtime forensics

For a live leak, stall or periodic glitch, compare idle, active and recovery intervals. Track creation and disposal counts or timestamps around the suspected boundary. Vary one trigger. Check that instrumentation itself does not account for the effect. Remove probes and repeat the original scenario.

## Trace forensics

Identify the artifact type, process, units, capture window and sampling limits. Align the symptom with events. Separate self time from inclusive time, retained from allocated memory, and blocked time from CPU work. Follow the dominant stack or retaining path to source. Cite the interval and magnitude. Suggest a live check to distinguish correlation from cause.

## Perf

Fix the workload, environment, warmup and metric before changing code. Repeat the baseline to estimate noise. Profile the dominant cost and predict a measurable effect. Alternate old and new runs under equal conditions. Report absolute values, spread and relative change with units. Check correctness and a competing cost such as peak memory.

## Hillclimb

Confirm the workload reproduces the complaint. Test the harness with a controlled change that should move the metric. If it cannot distinguish that change, repair the measurement before optimizing.

Set a target, budget, guardrail and stopping rule. Keep a ledger of revision, hypothesis, intervention, result and keep/reject decision. Change one variable per trial. Isolate each repeatable improvement and discard only your own rejected changes. Stop at target, exhausted budget or plateau. Retest the final combination against the original baseline on a held-out workload.
