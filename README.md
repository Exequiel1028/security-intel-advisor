# Security Intelligence Advisor

[![CI](https://github.com/Exequiel1028/security-intel-advisor/actions/workflows/ci.yml/badge.svg)](https://github.com/Exequiel1028/security-intel-advisor/actions/workflows/ci.yml)

A defensive, evidence-first assessment engine for turning synthetic
observations into a documented risk picture, prioritized controls, and an
executive brief.

This source-available portfolio repository contains only the bounded Python
engine, synthetic fixture, generated examples, tests, and approved public
documentation. It does not include a surveillance or OSINT library, a mastery
course, private case material, or the broader private research archive. See
[PUBLICATION_SCOPE.md](PUBLICATION_SCOPE.md).

## Ten-minute demo

Requires Python 3.11+ and no third-party packages.

```bash
make test
make demo
```

The demo reads `fixtures/sample_assessment.json` and writes:

- `examples/security_assessment.json`
- `examples/security_brief.md`

## What the fixture demonstrates

- 2 synthetic observations assessed
- fixture risk score of 50/100 (`elevated`)
- controls selected from the observation categories
- explicit limits against actor attribution or intent claims
- deterministic JSON and Markdown output

These are fixture-derived results, not a real security conclusion, client
outcome, legal opinion, or production deployment.

## Safety boundary

The engine does not identify targets, collect intelligence, perform
surveillance, recommend confrontation or retaliation, bypass access controls,
or contact third parties. Immediate danger belongs with emergency services;
consequential decisions require qualified professionals and human review.

## Documentation

- [Architecture](ARCHITECTURE.md)
- [Attribution](ATTRIBUTION.md)
- [Case study](CASE_STUDY.md)
- [Contributing](CONTRIBUTING.md)
- [Public-release notes](PUBLIC_RELEASE.md)
- [Publication scope](PUBLICATION_SCOPE.md)
- [Security policy](SECURITY.md)
- [License](LICENSE.md)
