# Architecture

```text
Assessment JSON
    -> boundary validation
    -> evidence scoring
    -> risk aggregation
    -> defensive-control selection
    -> JSON assessment + Markdown executive brief
```

The package uses only the Python standard library. Inputs remain local and outputs are deterministic, making the demo auditable and safe to run without credentials.

## Trust boundaries

1. User observations are unverified claims, not facts.
2. Interpretations never increase evidence quality.
3. Controls are defensive and legitimacy-first.
4. High-risk results recommend qualified human review; they do not authorize action.
