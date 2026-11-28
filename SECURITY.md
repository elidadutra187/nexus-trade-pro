# Security policy

## Reporting a vulnerability

Please report suspected security or privacy issues privately through the [project owner's GitHub profile](https://github.com/elidadutra187) or the [ELUNA Lab support channel](https://elunalab.com.br/suporte). Do not include access tokens, API keys, passwords, customer records or personal data in a public issue, pull request, commit or workflow log.

Include the affected component and version, a minimal reproduction using synthetic data, and the impact. Redact secrets before sharing evidence.

## Safe development

- Store credentials outside Git in environment variables or a secret manager.
- Use synthetic data in public examples and tests.
- Review dependency updates and scan history before changing visibility.
- Treat suspected exposed credentials as compromised until rotated; deleting a file alone does not remove historical copies.
