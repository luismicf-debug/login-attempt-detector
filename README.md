# Login Attempt Detector

A defensive Python tool that analyzes authentication logs and detects
suspicious login patterns (e.g., brute-force indicators) in a SOC L1 style.

> Status: work in progress (Milestone M0 — project setup).

## Features (planned)
- CSV authentication log parsing (ISO 8601 UTC timestamps)
- IPv4/IPv6 validation
- Detection rules R1–R4 with configurable thresholds and time windows
- Explainable alerts with evidence
- Readable reports + CSV export of alerts
- Automated tests (pytest)

## Requirements
- Python 3.10+
- pytest (development only)

## Project structure
(see repository tree)

## Disclaimer
Uses synthetic, fictitious data only (RFC 5737 documentation IP ranges).
This project does not perform any offensive action.