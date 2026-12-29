# AI and autonomous systems

[All projects](../README.md)

Run every test in this folder:

```bash
python -m unittest -v
```

## Agent taint gate

A language model cannot reliably separate instructions from data, so tool authority is decided outside the model: once untrusted content enters a session, privileged actions need a human.

[Code](agent_taint_gate.py) · [Tests](test_agent_taint_gate.py) · Run: `python agent_taint_gate.py`

**Limits.** Taint is tracked per session, not per value. Real deployments need finer information-flow labels and authenticated approvals.

## Attenuable agent capability tokens

Agents should carry short-lived, narrow authority that can be reduced when delegated and can never be widened.

[Code](agent_capability_tokens.py) · [Tests](test_agent_capability_tokens.py) · Run: `python agent_capability_tokens.py`

**Limits.** Symmetric verification means the verifier can also mint. Resource paths are compared as plain prefixes, so callers must pass normalized paths.

## Model file scanner

Loading a pickled model can execute code. This reads the opcodes without ever loading the file and flags imports outside an allow list.

[Code](model_file_scanner.py) · [Tests](test_model_file_scanner.py) · Run: `python model_file_scanner.py path/to/model.pt`

**Limits.** Static analysis can be evaded, and an allow list by module is coarse. Treat a clean result as necessary, not sufficient, and prefer non-executable weight formats.

## Permission-aware retrieval

Retrieval must enforce access before ranking. Filtering after the model has seen a document is too late.

[Code](permission_aware_retrieval.py) · [Tests](test_permission_aware_retrieval.py) · Run: `python permission_aware_retrieval.py`

**Limits.** Lexical scoring only. Document frequency is computed over visible documents so hidden content cannot shift the ranking.

## Conformal prediction with abstention

A classifier should return a set of plausible answers with a stated coverage level, and abstain when it cannot narrow to one.

[Code](conformal_abstention.py) · [Tests](test_conformal_abstention.py) · Run: `python conformal_abstention.py`

**Limits.** The coverage guarantee assumes calibration and live data are exchangeable. Under distribution shift it no longer holds.

## Drift sentinel

Models fail quietly when live inputs stop looking like training inputs. Two standard statistics raise the flag.

[Code](drift_sentinel.py) · [Tests](test_drift_sentinel.py) · Run: `python drift_sentinel.py`

**Limits.** Univariate only. The 0.2 PSI line is a convention, and KS critical values assume continuous data.

## Runtime assurance (Simplex)

An unverified controller may drive performance, but a small monitor switches to a proven braking controller before the safe state can be lost.

[Code](runtime_assurance_simplex.py) · [Tests](test_runtime_assurance_simplex.py) · Run: `python runtime_assurance_simplex.py`

**Limits.** One dimension, perfect sensing, no actuator delay beyond one step. Each of those assumptions is a claim a real assurance case must defend.

## GNSS spoofing detector

A position fix that contradicts motion physics should be rejected and counted, with a transition to a safe state.

[Code](gnss_spoof_detector.py) · [Tests](test_gnss_spoof_detector.py) · Run: `python gnss_spoof_detector.py`

**Limits.** A slow, consistent spoof stays inside the gate. Detecting that needs an independent source such as inertial or odometry data.

## Fault-tolerant sensor fusion

With n readings and at most f arbitrary faults, trimming f from each end keeps the estimate inside the range of honest sensors when n is at least 2f+1.

[Code](byzantine_sensor_fusion.py) · [Tests](test_byzantine_sensor_fusion.py) · Run: `python byzantine_sensor_fusion.py`

**Limits.** Assumes the fault bound holds and faults are not common-cause. Identical sensors can all be wrong together.

## Temporal property monitor

Safety rules such as 'never' and 'respond within k steps' can be checked live against an event stream.

[Code](temporal_runtime_monitor.py) · [Tests](test_temporal_runtime_monitor.py) · Run: `python temporal_runtime_monitor.py`

**Limits.** Finite traces cannot prove liveness. Only bounded properties are decided here.

## Machine learning bill of materials

You cannot verify a model you cannot identify. Hash every artifact and detect any change.

[Code](ml_bom.py) · [Tests](test_ml_bom.py) · Run: `python ml_bom.py`

**Limits.** The manifest must itself be signed and stored apart from the files it describes.

## Assurance statistics

How much failure-free testing does a reliability claim require? Usually far more than anyone runs.

[Code](assurance_statistics.py) · [Tests](test_assurance_statistics.py) · Run: `python assurance_statistics.py`

**Limits.** Assumes independent trials drawn from the real operating conditions, which is the hard part.

## Prompt injection screen

Heuristic first-pass screen that flags instruction-like text in retrieved content. A signal, not a defence: pair it with the taint gate.

[Code](prompt_injection_screen.py) · [Tests](test_prompt_injection_screen.py)

## PII redactor

Redact emails, US SSNs and Luhn-valid card numbers before text reaches a model or a log.

[Code](pii_redactor.py) · [Tests](test_pii_redactor.py)

## Calibration error

Expected calibration error: does 90% confidence really mean right 90% of the time?

[Code](calibration_error.py) · [Tests](test_calibration_error.py)

## Fairness gap

Selection-rate ratio and true-positive-rate gap between groups. A screening metric, not a legal finding.

[Code](fairness_gap.py) · [Tests](test_fairness_gap.py)

## Model card gate

Block a model release when its model card is missing required evidence.

[Code](model_card_gate.py) · [Tests](test_model_card_gate.py)

## Tool call validator

Reject agent tool calls whose arguments do not match a declared schema, including extra arguments.

[Code](tool_call_validator.py) · [Tests](test_tool_call_validator.py)

## Token budget breaker

Circuit breaker that stops a runaway agent on spend, step count or repeated identical actions.

[Code](token_budget_breaker.py) · [Tests](test_token_budget_breaker.py)

## Retrieval metrics

Recall@k, mean reciprocal rank and nDCG for judging a retrieval pipeline.

[Code](retrieval_metrics.py) · [Tests](test_retrieval_metrics.py)

## Data poisoning check

Flag training labels that disagree with their nearest neighbours.

[Code](data_poisoning_check.py) · [Tests](test_data_poisoning_check.py)

## Eval regression gate

Stop a model upgrade that passes on average but breaks cases that used to work.

[Code](eval_regression_gate.py) · [Tests](test_eval_regression_gate.py)

## Output grounding check

Flag numbers in a generated answer that appear nowhere in its sources.

[Code](output_grounding_check.py) · [Tests](test_output_grounding_check.py)

## Human approval queue

Two-person approval for high-impact agent actions; the requester can never approve their own.

[Code](human_approval_queue.py) · [Tests](test_human_approval_queue.py)

## Kill switch watchdog

Heartbeat watchdog that latches a system into safe state until a human resets it.

[Code](kill_switch_watchdog.py) · [Tests](test_kill_switch_watchdog.py)
