# WEB APPLICATION SECURITY — TABLE OF CONTENTS

Finding and fixing web vulnerabilities on deliberately vulnerable lab apps, following the OWASP Top 10: how web apps work, testing with an intercepting proxy, the main classes of web flaws, and how each is recognised, fixed, and reported.

**Before this course:** OSINT.

## Chapter 1: How Web Apps Work

1. Browsers, servers, and HTTP
2. Front ends, back ends, and APIs
3. Cookies and state
4. The same-origin policy
5. Where web flaws come from

## Chapter 2: Burp Suite and Intercepting Proxies

1. What an intercepting proxy does
2. Setting up Burp with a browser
3. Proxy, Repeater, and Comparer
4. Scope and the site map
5. OWASP ZAP as a free alternative

## Chapter 3: The OWASP Top 10

1. What the Top 10 is
2. The 2025 list in short
3. ASVS
4. The Web Security Testing Guide
5. Using the list without being limited by it

## Chapter 4: Reconnaissance and Content Discovery

1. Mapping an application
2. Forgotten files and paths
3. Endpoints in JavaScript
4. Fingerprinting technology
5. robots.txt, sitemaps, and source maps

## Chapter 5: Authentication Flaws

1. Weak login and registration
2. Username enumeration
3. Rate limits and lockouts
4. Password reset flaws
5. Remember-me tokens
6. Multi-factor authentication done well

## Chapter 6: Session Management

1. Cookies and session IDs
2. Cookie flags: Secure, HttpOnly, SameSite
3. Session fixation
4. Logout and timeouts
5. Defending sessions

## Chapter 7: Access Control and IDOR

1. Horizontal and vertical access
2. Insecure direct object references
3. Missing function-level checks
4. Testing access with two accounts
5. Central authorisation checks

## Chapter 8: SQL Injection

1. How queries are built from input
2. Recognising injection
3. Why it is serious
4. Parameterised queries
5. ORMs and their raw-query traps
6. Detecting attempts in logs

## Chapter 9: Cross-Site Scripting (XSS)

1. Reflected XSS
2. Stored XSS
3. DOM XSS
4. Contexts and output encoding
5. Why XSS is serious
6. Content Security Policy
7. Framework protections

## Chapter 10: Cross-Site Request Forgery (CSRF)

1. How CSRF works
2. SameSite cookies
3. Anti-CSRF tokens
4. Testing that defences hold

## Chapter 11: Server-Side Request Forgery (SSRF)

1. How SSRF works
2. Why internal services are at risk
3. Cloud metadata endpoints and IMDSv2
4. Allow lists
5. Network-level defences

## Chapter 12: Command Injection and Path Traversal

1. Command injection explained
2. Path traversal explained
3. Safe APIs instead of shells
4. Canonical paths and validation
5. Least privilege for the app

## Chapter 13: File Upload Vulnerabilities

1. Why uploads are risky
2. Type checks that fail
3. Storing uploads outside the web root
4. Scanning and serving files safely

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
3. Property-level authorisation and mass assignment
4. Rate limits and resource use
5. Excessive data exposure
6. API inventories

## Chapter 17: GraphQL Security

1. How GraphQL works
2. Introspection in production
3. Query depth and cost limits
4. Batching
5. Authorisation in resolvers

## Chapter 18: JWT and OAuth Attacks

1. JWT structure
2. JWT validation mistakes
3. Key handling for JWTs
4. OAuth and OpenID Connect flows
5. Redirect URI and state checks
6. PKCE

## Chapter 19: Business Logic Flaws and Race Conditions

1. What logic flaws are
2. Price and quantity checks
3. Workflow and step skipping
4. Race conditions
5. Designing against them

## Chapter 20: Security Headers and CORS

1. The security headers that matter
2. CSP in depth
3. CORS and its misconfigurations
4. Clickjacking and frame protection
5. HSTS

## Chapter 21: Writing a Pentest Report

1. Report structure
2. Rating severity with CVSS 4.0
3. Evidence
4. Findings developers can fix
5. Retesting

## Chapter 22: Practical Project: Test Juice Shop

1. Scope and plan
2. Testing
3. Findings and fixes
4. The report
