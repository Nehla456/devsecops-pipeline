# ADR 001: use Betterleaks for secret scanning

- Status: accepted
- Date: 2026-12-29

## Problem

This repo is public. If a key is pushed, anyone can copy it and use it. Deleting it in a new commit is not enough, because the old commit stays in Git history. The key must be cancelled and replaced. We need a scanner that stops secrets on the laptop and again in CI.

## Options

1. **Gitleaks v8.30.1**
   - Good: stable and widely used.
   - Risk: it is feature complete and only gets security patches, so it may miss new types of key.
2. **Betterleaks v2.0.3**
   - Good: actively developed by the creator of Gitleaks.
   - Risk: it is young. It had a high severity bug that could run code from a malicious repo (GHSA-93cv-92xc-php5, fixed in v1.10.0).

## Decision and why

Use Betterleaks, pinned to v2.0.3, on the laptop and in CI. A scanner is only useful if its rules stay up to date. In a local test, this version found a fake GitHub token (exit code 1) and passed a clean file (exit code 0).

## Trade-offs

- Commands and flags can change between versions, so upgrades need testing.
- It has fewer users than Gitleaks, so there is less help online.
- A scanner only finds patterns it knows, so it can still miss a secret.
- Checked on 2026-12-31: GitHub lists malware advisories for two macOS npm packages of Betterleaks 2.0 release candidates (GHSA-5cr9-vm24-6jcj, GHSA-g6rw-rh6x-qfc3). The maintainer says they are false positives, and the appeal is open. They do not name the Python package or v2.0.3 used here. To limit the risk, the version is pinned and the CI job has read-only access and no secrets.
- We would go back to Gitleaks or try another tool if Betterleaks stopped being maintained or gave too many false alarms.
