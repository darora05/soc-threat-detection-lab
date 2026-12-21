# SOC Threat Detection & Incident Investigation Lab

## Overview

This project is an independent Security Operations Center (SOC) simulation designed to replicate the process of detecting, investigating, and responding to suspicious authentication activity within an enterprise environment.

Using Splunk Enterprise as a Security Information and Event Management (SIEM) platform, I developed a containerized security monitoring environment, generated synthetic authentication telemetry, created custom detection queries, and investigated a simulated privileged account compromise.

The objective of this project was to develop practical experience in security event monitoring, alert triage, log analysis, threat detection, and incident response while bridging the gap between theoretical cybersecurity knowledge and operational security practices.

## Technologies Used

| Technology | Purpose |
|---|---|
| Splunk Enterprise | SIEM, log analysis, and security monitoring |
| Docker | Containerized SIEM deployment |
| Python | Synthetic security telemetry generation |
| SPL | Security event querying and detection engineering |
| MITRE ATT&CK | Adversary behavior classification |
| Git and GitHub | Version control and technical documentation |
| macOS | Lab hosting environment |

## Lab Architecture

```text
Python Log Generator
        |
        v
Synthetic Security Events (CSV)
        |
        v
Splunk Enterprise (Docker)
        |
        v
Security Event Index (soc_lab)
        |
        +-- Authentication Monitoring
        +-- Threat Detection Queries
        +-- Security Dashboard
        +-- Alert Triage
        |
        v
Incident Investigation
        |
        v
MITRE ATT&CK Mapping
        |
        v
Incident Report & Remediation
```

The environment is hosted locally on an Apple Silicon MacBook Pro. Splunk Enterprise runs within a Docker container with persistent storage and a locally accessible management interface.

## Project Objectives

- Deploy and configure a containerized SIEM environment.
- Generate and ingest structured security telemetry.
- Establish a baseline of normal authentication activity.
- Develop custom detection logic using Splunk Processing Language (SPL).
- Identify potential brute-force authentication attempts.
- Correlate authentication events with subsequent privileged activity.
- Reconstruct security incident timelines.
- Assess the scope and potential impact of suspicious activity.
- Map observed behavior to the MITRE ATT&CK framework.
- Document investigation findings and recommended response actions.

## Security Telemetry

A Python script generates 517 synthetic security events representing normal and suspicious activity across a fictional enterprise environment.

The dataset consists of:

- 500 baseline authentication events.
- 15 simulated failed authentication attempts associated with suspicious activity.
- 1 subsequent successful authentication event.
- 1 simulated privileged command event.

### Log Structure

| Field | Description |
|---|---|
| timestamp | Date and time of the security event |
| user | Account associated with the event |
| src_ip | Source IP address |
| dest_host | Destination system |
| action | Authentication or activity outcome |
| event_type | Classification of the security event |

The dataset is ingested into a dedicated Splunk index named `soc_lab`.

## Threat Scenario

The simulated incident involves repeated authentication failures targeting an administrative account on an internal web server.

Following the authentication failures, a successful login is recorded from the same source IP address. A subsequent privileged activity event raises concerns regarding potential unauthorized account access.

The investigation focuses on determining whether the observed activity warrants escalation as a suspected security incident.

## Detection Engineering

### Detection Rule: Potential Brute-Force Authentication

The following SPL query identifies five or more failed authentication attempts associated with the same source IP address, user account, and destination host within a rolling five-minute window.

```spl
index=soc_lab event_type=authentication action=failure
| sort 0 _time
| streamstats time_window=5m count AS failed_attempts
  by src_ip user dest_host
| where failed_attempts >= 5
| stats max(failed_attempts) AS failed_attempts
  by src_ip user dest_host
| sort - failed_attempts
```

### Detection Logic

- Filter authentication events for failed login attempts.
- Sort events chronologically.
- Calculate authentication failures within a rolling five-minute window.
- Group events by source IP address, account, and destination host.
- Identify activity exceeding the defined detection threshold.

A rolling time window reduces the likelihood of missing concentrated authentication failures that occur across fixed time boundaries.

### Potential False Positives

Repeated authentication failures do not necessarily indicate malicious activity. Potential false positives include:

- Users entering incorrect passwords.
- Applications using outdated credentials.
- Misconfigured authentication services.
- Legitimate automated processes.

Additional contextual evidence is necessary before classifying an alert as a confirmed security incident.

## Incident Investigation

### Incident INC-001: Suspected Privileged Account Compromise

| Indicator | Observed Value |
|---|---|
| Source IP | 203.0.113.45 |
| Target Account | admin |
| Destination Host | web-server-01 |
| Failed Authentication Attempts | 15 |
| Successful Authentication Events | 1 |
| Privileged Activity Events | 1 |
| Assigned Severity | High |
| Classification | Suspected Account Compromise |

### Investigation Methodology

The investigation followed a structured SOC workflow:

1. Identify suspicious authentication activity through detection queries.
2. Review the associated source IP address, account, and destination host.
3. Correlate failed and successful authentication events.
4. Investigate subsequent privileged activity.
5. Reconstruct the chronological sequence of events.
6. Assess the scope and potential impact.
7. Document findings and recommend appropriate response actions.

### Event Correlation

```spl
index=soc_lab src_ip="203.0.113.45"
| sort 0 _time
| table timestamp src_ip user dest_host action event_type
```

This query reconstructs the sequence of events associated with the suspicious source, providing additional context beyond the initial authentication failure detection.

### Scope Analysis