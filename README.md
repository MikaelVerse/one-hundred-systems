# One hundred systems

Built by **Micke**.

A hundred small programs, each solving one real problem in AI, security, information systems or technology management. Every one has tests. All of it is standard-library Python 3.9 or later, with nothing to install.

## Start here: stop a hijacked AI agent

```bash
python demo.py
```

A poisoned email tells an AI agent to leak customer data and delete the record. Watch the system refuse, limit what the agent can touch, and keep a log that exposes anyone who edits it afterwards.

## The four collections

### [AI and autonomous systems](ai-assurance/)

| # | Project | What it does |
| --- | --- | --- |
| 001 | [Agent capability tokens](ai-assurance/agent_capability_tokens.py) | HMAC-chained capability tokens: holders may add restrictions, never remove them. |
| 002 | [Agent taint gate](ai-assurance/agent_taint_gate.py) | Deterministic information-flow gate for agent tool calls. |
| 003 | [Assurance statistics](ai-assurance/assurance_statistics.py) | Confidence bounds for reliability claims. |
| 004 | [Byzantine sensor fusion](ai-assurance/byzantine_sensor_fusion.py) | Fault-tolerant averaging. |
| 005 | [Calibration error](ai-assurance/calibration_error.py) | Expected calibration error: does 90% confidence really mean right 90% of the time? |
| 006 | [Conformal abstention](ai-assurance/conformal_abstention.py) | Split conformal prediction for classifiers. |
| 007 | [Data poisoning check](ai-assurance/data_poisoning_check.py) | Flag training labels that disagree with their nearest neighbours. |
| 008 | [Drift sentinel](ai-assurance/drift_sentinel.py) | Population Stability Index and two-sample Kolmogorov-Smirnov distance. |
| 009 | [Eval regression gate](ai-assurance/eval_regression_gate.py) | Stop a model upgrade that passes on average but breaks cases that used to work. |
| 010 | [Fairness gap](ai-assurance/fairness_gap.py) | Selection-rate ratio and true-positive-rate gap between groups. A screening metric, not a legal finding. |
| 011 | [GNSS spoof detector](ai-assurance/gnss_spoof_detector.py) | Kalman filter with innovation gating on a constant-velocity model. |
| 012 | [Human approval queue](ai-assurance/human_approval_queue.py) | Two-person approval for high-impact agent actions; the requester can never approve their own. |
| 013 | [Kill switch watchdog](ai-assurance/kill_switch_watchdog.py) | Heartbeat watchdog that latches a system into safe state until a human resets it. |
| 014 | [ML bill of materials](ai-assurance/ml_bom.py) | Build and verify a manifest of model, data and config files. |
| 015 | [Model card gate](ai-assurance/model_card_gate.py) | Block a model release when its model card is missing required evidence. |
| 016 | [Model file scanner](ai-assurance/model_file_scanner.py) | Static scan of pickle-based model files. Never unpickles. |
| 017 | [Output grounding check](ai-assurance/output_grounding_check.py) | Flag numbers in a generated answer that appear nowhere in its sources. |
| 018 | [Permission aware retrieval](ai-assurance/permission_aware_retrieval.py) | TF-IDF retrieval that only ever scores documents the caller may read. |
| 019 | [PII redactor](ai-assurance/pii_redactor.py) | Redact emails, US SSNs and Luhn-valid card numbers before text reaches a model or a log. |
| 020 | [Prompt injection screen](ai-assurance/prompt_injection_screen.py) | Heuristic first-pass screen that flags instruction-like text in retrieved content. A signal, not a defence: pair it with the taint gate. |
| 021 | [Retrieval metrics](ai-assurance/retrieval_metrics.py) | Recall@k, mean reciprocal rank and nDCG for judging a retrieval pipeline. |
| 022 | [Runtime assurance simplex](ai-assurance/runtime_assurance_simplex.py) | Simplex architecture for a vehicle approaching a wall. |
| 023 | [Temporal runtime monitor](ai-assurance/temporal_runtime_monitor.py) | Online monitors for two temporal patterns. |
| 024 | [Token budget breaker](ai-assurance/token_budget_breaker.py) | Circuit breaker that stops a runaway agent on spend, step count or repeated identical actions. |
| 025 | [Tool call validator](ai-assurance/tool_call_validator.py) | Reject agent tool calls whose arguments do not match a declared schema, including extra arguments. |

### [Security, cryptography and architecture](security-architecture/)

| # | Project | What it does |
| --- | --- | --- |
| 026 | [Attack path analyzer](security-architecture/attack_path_analyzer.py) | Enumerate paths to a crown-jewel asset and rank choke points. |
| 027 | [Backup recovery check](security-architecture/backup_recovery_check.py) | Test whether backups actually meet recovery point and recovery time objectives. |
| 028 | [Crypto inventory](security-architecture/crypto_inventory.py) | Find public-key and legacy cryptography references and emit an inventory. |
| 029 | [Cyber risk quantification](security-architecture/cyber_risk_quantification.py) | FAIR-style Monte Carlo: event frequency times loss magnitude. |
| 030 | [Detection as code](security-architecture/detection_as_code.py) | Alert when repeated failures for one account and source are followed by success. |
| 031 | [File integrity monitor](security-architecture/file_integrity_monitor.py) | Detect added, removed and modified files against a hashed baseline. |
| 032 | [Hash based signature](security-architecture/hash_based_signature.py) | Lamport one-time signature (educational). Refuses key reuse. |
| 033 | [IAM escalation finder](security-architecture/iam_escalation_finder.py) | Flag permission combinations that allow privilege escalation in an AWS-style policy. |
| 034 | [Impossible travel](security-architecture/impossible_travel.py) | Flag sign-ins that would require faster-than-airliner travel. |
| 035 | [JWT strict verifier](security-architecture/jwt_strict_verifier.py) | HS256 token verification that pins the algorithm and requires expiry. |
| 036 | [Merkle audit log](security-architecture/merkle_audit_log.py) | Merkle tree with inclusion proofs, using RFC 6962 leaf and node prefixes. |
| 037 | [Mosca migration planner](security-architecture/mosca_migration_planner.py) | Rank systems for post-quantum migration using Mosca's inequality. |
| 038 | [Password hashing](security-architecture/password_hashing.py) | Salted scrypt password storage with constant-time verification. |
| 039 | [Path traversal guard](security-architecture/path_traversal_guard.py) | Resolve user-supplied paths and refuse anything that escapes the base directory. |
| 040 | [Phishing url score](security-architecture/phishing_url_score.py) | Explainable lexical checks for look-alike links. |
| 041 | [Rate limiter](security-architecture/rate_limiter.py) | Token-bucket limiter for brute-force and abuse control. |
| 042 | [SBOM release gate](security-architecture/sbom_release_gate.py) | Fail a build when an SBOM component falls below the fixed version in an advisory list. |
| 043 | [Secret scanner](security-architecture/secret_scanner.py) | Find likely hard-coded secrets by known prefixes and string entropy. |
| 044 | [Segmentation checker](security-architecture/segmentation_checker.py) | Verify that firewall rules never let one zone reach another, directly or by pivoting. |
| 045 | [Shamir secret sharing](security-architecture/shamir_secret_sharing.py) | Shamir secret sharing over a prime field. |
| 046 | [SSRF guard](security-architecture/ssrf_guard.py) | Allow outbound URLs only when every resolved address is public. |
| 047 | [Threat model as code](security-architecture/threat_model_as_code.py) | Generate STRIDE threats from a data-flow description. |
| 048 | [TOTP verifier](security-architecture/totp_verifier.py) | RFC 6238 one-time codes, checked against the published test vector. |
| 049 | [Vuln prioritiser](security-architecture/vuln_prioritiser.py) | Order patching by real exposure: known exploitation, internet reach and asset value before raw score. |
| 050 | [Zero trust policy engine](security-architecture/zero_trust_policy_engine.py) | Small attribute-based policy decision point. |

### [Information systems and reliability](information-systems/)

| # | Project | What it does |
| --- | --- | --- |
| 051 | [Access review](information-systems/access_review.py) | Find accounts that should be removed or re-certified. |
| 052 | [Availability calculator](information-systems/availability_calculator.py) | Availability of series and redundant components, and the downtime it allows. |
| 053 | [Circuit breaker](information-systems/circuit_breaker.py) | Stop calling a failing dependency, then probe it again after a cool-off. |
| 054 | [Config drift](information-systems/config_drift.py) | Compare running configuration with the approved baseline. |
| 055 | [Consistent hashing](information-systems/consistent_hashing.py) | Ring with virtual nodes so adding a server moves only a fraction of keys. |
| 056 | [Data lineage](information-systems/data_lineage.py) | Trace which reports are affected when a source table is wrong. |
| 057 | [Data quality profile](information-systems/data_quality_profile.py) | Completeness, uniqueness and range checks on tabular records. |
| 058 | [Dependency order](information-systems/dependency_order.py) | Order services for safe start-up and report dependency cycles. |
| 059 | [Error budget](information-systems/error_budget.py) | Service level objective burn rate and when to freeze releases. |
| 060 | [Event sourced ledger](information-systems/event_sourced_ledger.py) | Balances rebuilt from immutable events, with overdraft refused. |
| 061 | [Feature flags](information-systems/feature_flags.py) | Stable percentage rollouts with an instant off switch. |
| 062 | [Idempotent processor](information-systems/idempotent_processor.py) | Process each message once even when the network delivers it twice. |
| 063 | [Latency percentiles](information-systems/latency_percentiles.py) | Percentiles by nearest rank, because averages hide the slow requests. |
| 064 | [LRU cache](information-systems/lru_cache.py) | Least-recently-used cache with hit-rate reporting. |
| 065 | [Normalisation advisor](information-systems/normalisation_advisor.py) | Candidate keys and BCNF violations from functional dependencies. |
| 066 | [Process mining](information-systems/process_mining.py) | Discover the real workflow from event logs and spot rework. |
| 067 | [Queue capacity model](information-systems/queue_capacity_model.py) | Erlang C: how many agents or workers keep waiting time acceptable. |
| 068 | [Raft commit rule](information-systems/raft_commit_rule.py) | The Raft leader rule for which log entry is safe to commit. |
| 069 | [Record matching](information-systems/record_matching.py) | Link duplicate customer records that are spelled differently. |
| 070 | [Retention scheduler](information-systems/retention_scheduler.py) | Decide what to keep, delete or hold for litigation. |
| 071 | [Schema change check](information-systems/schema_change_check.py) | Classify a schema change as safe or breaking for existing consumers. |
| 072 | [Search index](information-systems/search_index.py) | Inverted index with TF-IDF ranking, built from scratch. |
| 073 | [Segregation of duties](information-systems/segregation_of_duties.py) | Detect one person holding two roles that must be separated. |
| 074 | [Subnet planner](information-systems/subnet_planner.py) | Carve a network block into right-sized, non-overlapping subnets. |
| 075 | [Write ahead log](information-systems/write_ahead_log.py) | Crash-safe key-value store: log first, verify checksums, ignore a torn final write. |

### [Business technology management](technology-management/)

| # | Project | What it does |
| --- | --- | --- |
| 076 | [A/B test](technology-management/ab_test.py) | Two-proportion significance test, so a lucky week is not called a win. |
| 077 | [Break expected valueen](technology-management/break_even.py) | Units and months until a product pays back. |
| 078 | [Capacity runway](technology-management/capacity_runway.py) | Months left before storage or compute runs out. |
| 079 | [Change risk score](technology-management/change_risk_score.py) | Route a production change to the right level of approval. |
| 080 | [Cloud cost anomaly](technology-management/cloud_cost_anomaly.py) | Catch a runaway bill using the median, so one spike cannot hide the next. |
| 081 | [Control mapping](technology-management/control_mapping.py) | Which framework requirements are still uncovered, and which control covers the most. |
| 082 | [Critical path](technology-management/critical_path.py) | Project duration, critical tasks and slack. |
| 083 | [Decision tree expected value](technology-management/decision_tree_ev.py) | Expected value of a decision with uncertain outcomes. |
| 084 | [Delivery metrics](technology-management/delivery_metrics.py) | The four DORA delivery measures from a deployment log. |
| 085 | [Earned value](technology-management/earned_value.py) | Is the project over budget or behind? Earned value in four numbers. |
| 086 | [Forecast backtest](technology-management/forecast_backtest.py) | Exponential smoothing judged against the naive forecast it has to beat. |
| 087 | [Incident cost](technology-management/incident_cost.py) | What an outage really cost: lost revenue, labour and contractual credits. |
| 088 | [Licence optimiser](technology-management/licence_optimiser.py) | Unused software seats and the money they cost. |
| 089 | [Monte carlo schedule](technology-management/monte_carlo_schedule.py) | Probability of hitting a delivery date from three-point estimates. |
| 090 | [NPV and IRR](technology-management/npv_irr.py) | Net present value and internal rate of return for technology investments. |
| 091 | [OKR tracker](technology-management/okr_tracker.py) | Progress on objectives, including measures that should go down. |
| 092 | [Portfolio selector](technology-management/portfolio_selector.py) | Choose the projects that return the most within a fixed budget. |
| 093 | [RACI validator](technology-management/raci_validator.py) | Every task needs exactly one accountable owner and someone doing the work. |
| 094 | [Risk register](technology-management/risk_register.py) | Score, rank and escalate risks against a stated appetite. |
| 095 | [SaaS unit economics](technology-management/saas_unit_economics.py) | Lifetime value, acquisition cost and payback for a subscription product. |
| 096 | [Sample size](technology-management/sample_size.py) | How many users a test needs before it can answer the question. |
| 097 | [Skills gap](technology-management/skills_gap.py) | Where a team has a single point of failure or no cover at all. |
| 098 | [TCO comparison](technology-management/tco_comparison.py) | Total cost of ownership over several years, with growth and exit cost. |
| 099 | [Tech radar](technology-management/tech_radar.py) | Which technologies to adopt, hold or retire, from support dates and use. |
| 100 | [Weighted scorecard](technology-management/weighted_scorecard.py) | Vendor selection with weights, must-haves and a tie you can explain. |

## Honest scope

Each project is a compact reference implementation that shows how an idea works. None is a production security product.
