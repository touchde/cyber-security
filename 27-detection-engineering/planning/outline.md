# DETECTION ENGINEERING AND THREAT HUNTING — TABLE OF CONTENTS

Writing, testing, and tuning detections as code, and hunting for attackers that alerts missed: data sources and coverage, Sigma rules, testing with Atomic Red Team, tuning, hypothesis-driven hunting on endpoints, networks, and clouds, and measuring coverage with ATT&CK.

**Before this course:** Security Operations.

## Chapter 1: What Detection Engineering Is

1. From alerts to engineering
2. The detection lifecycle
3. Good detections: precise, explained, tested
4. Who writes detections

## Chapter 2: Detection as Code

1. Rules in Git
2. Rule metadata and documentation
3. Reviews and pull requests
4. CI for detections
5. Deploying to a SIEM
6. Versioning and rollback

## Chapter 3: Data Sources and Coverage

1. What each source can show
2. ATT&CK data sources and components
3. Data quality and gaps
4. Choosing what to collect
5. Cost and retention trade-offs

## Chapter 4: Writing Sigma Rules

1. Sigma's format
2. Log sources
3. Selections and conditions
4. Modifiers
5. Converting with sigma-cli and pySigma
6. Correlation rules
7. Rule quality and the SigmaHQ conventions

## Chapter 5: Testing Detections With Atomic Red Team

1. What Atomic Red Team is
2. Choosing safe tests
3. Running a test after a snapshot
4. Finding its events
5. Automating detection tests

## Chapter 6: Tuning and False Positives

1. Why false positives matter
2. Exclusions done carefully
3. Thresholds and baselines
4. Allow lists that age
5. Retiring rules

## Chapter 7: Hypothesis-Driven Threat Hunting

1. What hunting is
2. Hypotheses from intelligence and ATT&CK
3. The PEAK and TaHiTI models
4. Recording a hunt
5. From hunt to detection

## Chapter 8: Hunting on Endpoints

1. Process trees
2. Persistence locations
3. Living-off-the-land binaries
4. Stacking and rare values
5. Velociraptor hunts

## Chapter 9: Hunting on the Network

1. Beaconing
2. Unusual DNS
3. Long connections and data leaving
4. Zeek and RITA
5. JA4 fingerprints

## Chapter 10: Hunting in the Cloud

1. Cloud audit logs
2. Identity anomalies
3. Unusual API calls
4. Cloud detection rules

## Chapter 11: Measuring Coverage With ATT&CK

1. Coverage maps
2. DeTT&CT and Navigator layers
3. Coverage is not protection
4. Planning the next detections

## Chapter 12: Practical Project: Build and Test a Detection Set

1. Choosing techniques
2. Writing rules
3. Testing and tuning
4. Coverage report
