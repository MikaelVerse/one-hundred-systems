# Security, cryptography and architecture

[All projects](../README.md)

Run every test in this folder:

```bash
python -m unittest -v
```

## Cryptographic inventory scanner

Post-quantum migration starts with knowing where quantum-vulnerable public-key cryptography is used.

[Code](crypto_inventory.py) · [Tests](test_crypto_inventory.py) · Run: `python crypto_inventory.py`

**Limits.** Text matching finds references, not actual negotiated cryptography. Confirm with traffic and certificate evidence.

## Mosca migration planner

If secrecy lifetime plus migration time exceeds the time until a capable attack, the system is already late.

[Code](mosca_migration_planner.py) · [Tests](test_mosca_migration_planner.py) · Run: `python mosca_migration_planner.py`

**Limits.** The threat horizon is an assumption. Run it at several values. Signature forgery risk follows a different clock than recorded traffic.

## Tamper-evident audit log

Logs that an administrator can silently edit are not evidence. A Merkle tree makes every change visible.

[Code](merkle_audit_log.py) · [Tests](test_merkle_audit_log.py) · Run: `python merkle_audit_log.py`

**Limits.** The root must be published or witnessed elsewhere, or the whole log can be rewritten. No consistency proofs yet.

## Hash-based one-time signature

Shows why hash signatures resist quantum attack and why reusing a one-time key is fatal.

[Code](hash_based_signature.py) · [Tests](test_hash_based_signature.py) · Run: `python hash_based_signature.py`

**Limits.** Educational only. Use standardized schemes (SLH-DSA, LMS, XMSS) from validated libraries in real systems.

## Threshold secret sharing

No single person should hold a root secret. Any k of n shares rebuild it, and fewer reveal nothing.

[Code](shamir_secret_sharing.py) · [Tests](test_shamir_secret_sharing.py) · Run: `python shamir_secret_sharing.py`

**Limits.** Educational implementation: no share authentication and Python arithmetic is not constant time.

## Attack path analyzer

Fix the node that breaks the most paths, not the longest list of findings.

[Code](attack_path_analyzer.py) · [Tests](test_attack_path_analyzer.py) · Run: `python attack_path_analyzer.py`

**Limits.** Exhaustive path listing grows exponentially. Large graphs need minimum-cut or sampling methods.

## Zero trust policy decision point

Every request is decided on identity, device and context. Deny is the default and deny wins.

[Code](zero_trust_policy_engine.py) · [Tests](test_zero_trust_policy_engine.py) · Run: `python zero_trust_policy_engine.py`

**Limits.** Attribute trustworthiness is out of scope: a decision is only as good as the signals feeding it.

## IAM privilege escalation finder

Some permissions are administrator access under another name.

[Code](iam_escalation_finder.py) · [Tests](test_iam_escalation_finder.py) · Run: `python iam_escalation_finder.py policy.json`

**Limits.** A screening heuristic: it ignores NotAction, resource scoping, conditions on allows, boundaries and organization policies.

## Cyber risk quantification

Replace 'High' with a loss distribution a board can compare against the cost of a control.

[Code](cyber_risk_quantification.py) · [Tests](test_cyber_risk_quantification.py) · Run: `python cyber_risk_quantification.py`

**Limits.** Outputs are only as good as the calibrated estimates. Poisson arrivals assume independent events.

## Threat model as code

A data flow diagram in JSON yields STRIDE questions that live in version control beside the system.

[Code](threat_model_as_code.py) · [Tests](test_threat_model_as_code.py) · Run: `python threat_model_as_code.py`

**Limits.** Generates questions, not answers. It does not find design flaws that STRIDE categories miss.

## Detection as code

Detections deserve tests. This one catches password guessing that ends in success.

[Code](detection_as_code.py) · [Tests](test_detection_as_code.py) · Run: `python detection_as_code.py`

**Limits.** Misses password spraying across many accounts, which needs a second rule keyed on source.

## SBOM release gate

A build with a known vulnerable component should stop itself.

[Code](sbom_release_gate.py) · [Tests](test_sbom_release_gate.py) · Run: `python sbom_release_gate.py sbom.json advisories.json`

**Limits.** Simplified version ordering. Ecosystem-specific schemes need their own comparators.

## Password hashing

Salted scrypt password storage with constant-time verification.

[Code](password_hashing.py) · [Tests](test_password_hashing.py)

## TOTP verifier

RFC 6238 one-time codes, checked against the published test vector.

[Code](totp_verifier.py) · [Tests](test_totp_verifier.py)

## Secret scanner

Find likely hard-coded secrets by known prefixes and string entropy.

[Code](secret_scanner.py) · [Tests](test_secret_scanner.py)

## Path traversal guard

Resolve user-supplied paths and refuse anything that escapes the base directory.

[Code](path_traversal_guard.py) · [Tests](test_path_traversal_guard.py)

## SSRF guard

Allow outbound URLs only when every resolved address is public.

[Code](ssrf_guard.py) · [Tests](test_ssrf_guard.py)

## Rate limiter

Token-bucket limiter for brute-force and abuse control.

[Code](rate_limiter.py) · [Tests](test_rate_limiter.py)

## JWT strict verifier

HS256 token verification that pins the algorithm and requires expiry.

[Code](jwt_strict_verifier.py) · [Tests](test_jwt_strict_verifier.py)

## Segmentation checker

Verify that firewall rules never let one zone reach another, directly or by pivoting.

[Code](segmentation_checker.py) · [Tests](test_segmentation_checker.py)

## Vuln prioritiser

Order patching by real exposure: known exploitation, internet reach and asset value before raw score.

[Code](vuln_prioritiser.py) · [Tests](test_vuln_prioritiser.py)

## Phishing url score

Explainable lexical checks for look-alike links.

[Code](phishing_url_score.py) · [Tests](test_phishing_url_score.py)

## File integrity monitor

Detect added, removed and modified files against a hashed baseline.

[Code](file_integrity_monitor.py) · [Tests](test_file_integrity_monitor.py)

## Backup recovery check

Test whether backups actually meet recovery point and recovery time objectives.

[Code](backup_recovery_check.py) · [Tests](test_backup_recovery_check.py)

## Impossible travel

Flag sign-ins that would require faster-than-airliner travel.

[Code](impossible_travel.py) · [Tests](test_impossible_travel.py)
