# Information systems and reliability

[All projects](../README.md)

Run every test in this folder:

```bash
python -m unittest -v
```

These are compact reference models of one idea each, not production systems.

## Access review

Find accounts that should be removed or re-certified.

[Code](access_review.py) · [Tests](test_access_review.py)

## Availability calculator

Availability of series and redundant components, and the downtime it allows.

[Code](availability_calculator.py) · [Tests](test_availability_calculator.py)

## Circuit breaker

Stop calling a failing dependency, then probe it again after a cool-off.

[Code](circuit_breaker.py) · [Tests](test_circuit_breaker.py)

## Config drift

Compare running configuration with the approved baseline.

[Code](config_drift.py) · [Tests](test_config_drift.py)

## Consistent hashing

Ring with virtual nodes so adding a server moves only a fraction of keys.

[Code](consistent_hashing.py) · [Tests](test_consistent_hashing.py)

## Data lineage

Trace which reports are affected when a source table is wrong.

[Code](data_lineage.py) · [Tests](test_data_lineage.py)

## Data quality profile

Completeness, uniqueness and range checks on tabular records.

[Code](data_quality_profile.py) · [Tests](test_data_quality_profile.py)

## Dependency order

Order services for safe start-up and report dependency cycles.

[Code](dependency_order.py) · [Tests](test_dependency_order.py)

## Error budget

Service level objective burn rate and when to freeze releases.

[Code](error_budget.py) · [Tests](test_error_budget.py)

## Event sourced ledger

Balances rebuilt from immutable events, with overdraft refused.

[Code](event_sourced_ledger.py) · [Tests](test_event_sourced_ledger.py)

## Feature flags

Stable percentage rollouts with an instant off switch.

[Code](feature_flags.py) · [Tests](test_feature_flags.py)

## Idempotent processor

Process each message once even when the network delivers it twice.

[Code](idempotent_processor.py) · [Tests](test_idempotent_processor.py)

## Latency percentiles

Percentiles by nearest rank, because averages hide the slow requests.

[Code](latency_percentiles.py) · [Tests](test_latency_percentiles.py)

## LRU cache

Least-recently-used cache with hit-rate reporting.

[Code](lru_cache.py) · [Tests](test_lru_cache.py)

## Normalisation advisor

Candidate keys and BCNF violations from functional dependencies.

[Code](normalisation_advisor.py) · [Tests](test_normalisation_advisor.py)

## Process mining

Discover the real workflow from event logs and spot rework.

[Code](process_mining.py) · [Tests](test_process_mining.py)

## Queue capacity model

Erlang C: how many agents or workers keep waiting time acceptable.

[Code](queue_capacity_model.py) · [Tests](test_queue_capacity_model.py)

## Raft commit rule

The Raft leader rule for which log entry is safe to commit.

[Code](raft_commit_rule.py) · [Tests](test_raft_commit_rule.py)

## Record matching

Link duplicate customer records that are spelled differently.

[Code](record_matching.py) · [Tests](test_record_matching.py)

## Retention scheduler

Decide what to keep, delete or hold for litigation.

[Code](retention_scheduler.py) · [Tests](test_retention_scheduler.py)

## Schema change check

Classify a schema change as safe or breaking for existing consumers.

[Code](schema_change_check.py) · [Tests](test_schema_change_check.py)

## Search index

Inverted index with TF-IDF ranking, built from scratch.

[Code](search_index.py) · [Tests](test_search_index.py)

## Segregation of duties

Detect one person holding two roles that must be separated.

[Code](segregation_of_duties.py) · [Tests](test_segregation_of_duties.py)

## Subnet planner

Carve a network block into right-sized, non-overlapping subnets.

[Code](subnet_planner.py) · [Tests](test_subnet_planner.py)

## Write ahead log

Crash-safe key-value store: log first, verify checksums, ignore a torn final write.

[Code](write_ahead_log.py) · [Tests](test_write_ahead_log.py)
