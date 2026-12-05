
# Experiment 4: Threat Modelling (STRIDE & DREAD)

## 1. Data Flow Diagram (DFD) Element Mapping

1. User Interface (External Entity):
   Sends credentials and data payloads.

2. Login & Entry Processing (Process):
   Evaluates user sessions using shared global memory.

3. System Debug Log (Data Store):
   Stores application logs on disk.

## 2. STRIDE Threat Analysis

- Spoofing: Attacker may impersonate a user.
- Tampering: Unauthorized modification of data.
- Repudiation: Incorrect logging makes tracking difficult.
- Information Disclosure: Sensitive information may leak.
- Denial of Service: Invalid requests may disrupt services.
- Elevation of Privilege: Shared session state may allow unauthorized access.

## 3. DREAD Scoring Matrix

| Category | Score |
|---|---:|
| Damage Potential | 8 |
| Reproducibility | 7 |
| Exploitability | 9 |
| Affected Users | 10 |
| Discoverability | 8 |
| Total | 42/50 |

Risk Level: HIGH

## 4. Conclusion

The experiment demonstrates security weaknesses
caused by shared global session variables and
insecure logging.

Secure session tokens and proper authorization
checks can reduce these risks.
