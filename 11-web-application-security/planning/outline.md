# WEB APPLICATION SECURITY — TABLE OF CONTENTS

Finding and fixing web vulnerabilities on deliberately vulnerable lab apps, following the OWASP Top 10: how web apps work, testing with an intercepting proxy, the main classes of web flaws, and how each is recognised, fixed, and reported.

**Before this course:** OSINT.

## Chapter 1: How Web Apps Work

1. Browsers, servers, and HTTP
2. Front ends, back ends, and APIs
3. The same-origin policy
4. Where web flaws come from

## Chapter 2: Burp Suite and Intercepting Proxies

1. What an intercepting proxy does
2. Burp Suite Community basics
3. Scope and the site map
4. OWASP ZAP as a free alternative

## Chapter 3: The OWASP Top 10

1. What the Top 10 is
2. The 2025 list in short
3. ASVS and the Web Security Testing Guide
4. Using the list without being limited by it

## Chapter 4: Reconnaissance and Content Discovery

1. Mapping an application
2. Finding forgotten files and paths
3. Endpoints in JavaScript
4. Fingerprinting technology

## Chapter 5: Authentication Flaws

1. Weak login and registration
2. Rate limits and lockouts
3. Password reset flaws
4. Multi-factor authentication done well

## Chapter 6: Session Management

1. Cookies and session IDs
2. Cookie flags
3. Session fixation and logout
4. Defending sessions

## Chapter 7: Access Control and IDOR

1. Horizontal and vertical access
2. Insecure direct object references
3. Missing function-level checks
4. Testing access with two accounts

## Chapter 8: SQL Injection

1. How queries are built from input
2. Recognising injection
3. Parameterised queries and ORMs
4. Detecting injection attempts in logs

## Chapter 9: Cross-Site Scripting (XSS)

1. Reflected, stored, and DOM XSS
2. Contexts and output encoding
3. Why XSS is serious
4. Content Security Policy

## Chapter 10: Cross-Site Request Forgery (CSRF)

1. How CSRF works
2. SameSite cookies
3. Anti-CSRF tokens
4. Testing that defences hold

## Chapter 11: Server-Side Request Forgery (SSRF)

1. How SSRF works
2. Why internal services and cloud metadata are at risk
3. Allow lists
4. Network-level defences

## Chapter 12: Command Injection and Path Traversal

1. Command injection explained
2. Path traversal explained
3. Safe APIs instead of shells
4. Validation and canonical paths

## Chapter 13: File Upload Vulnerabilities

1. Why uploads are risky
2. Type checks that fail
3. Storing uploads safely
4. Scanning and serving files

## Chapter 14: XXE and Insecure Deserialization

1. XML external entities
2. Deserialization risks
3. Recognising them in code reviews
4. Safe parsers and data formats

## Chapter 15: Server-Side Template Injection

1. Templates and how they render
2. Recognising SSTI
3. Why it can be critical
4. Safe templating

## Chapter 16: API Security

1. The OWASP API Security Top 10
2. Object-level authorisation
3. Mass assignment
4. Rate limits and data exposure

## Chapter 17: GraphQL Security

1. How GraphQL works
2. Introspection in production
3. Query depth and cost limits
4. Authorisation in resolvers

## Chapter 18: JWT and OAuth Attacks

1. JWT structure
2. JWT validation mistakes
3. OAuth and OpenID Connect flows
4. Redirect URI and state checks

## Chapter 19: Business Logic Flaws and Race Conditions

1. What logic flaws are
2. Price and quantity checks
3. Race conditions
4. Designing against them

## Chapter 20: Security Headers and CORS

1. The security headers that matter
2. CSP in depth
3. CORS and its misconfigurations
4. Clickjacking and frame protection

## Chapter 21: Writing a Pentest Report

1. Report structure
2. Rating severity with CVSS 4.0
3. Findings developers can fix
4. Retesting

## Chapter 22: Practical Project: Test Juice Shop

1. Scope and plan
2. Testing
3. Findings and fixes
4. The report
