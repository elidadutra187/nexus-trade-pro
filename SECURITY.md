# Security policy

## Reporting a vulnerability

Please report suspected security or privacy issues privately through the [project owner's GitHub profile](https://github.com/elidadutra187) or the [ELUNA Lab support channel](https://elunalab.com.br/suporte). Do not include access tokens, API keys, passwords, customer records or personal data in a public issue, pull request, commit or workflow log.

Include the affected component and version, a minimal reproduction using synthetic data, and the impact. Redact secrets before sharing evidence.

## Safe development

- Store credentials outside Git in environment variables or a secret manager.
- Use synthetic data in public examples and tests.
- Review dependency updates and scan history before changing visibility.
- Treat suspected exposed credentials as compromised until rotated; deleting a file alone does not remove historical copies.

## Checks before committing

Install the optional `pre-commit` developer tool, then run `pre-commit install`
inside this repository. The checked-in hook pins the official Gitleaks source
to a commit and scans staged changes with full secret redaction. It does not
install a production service, run a recurring job or replace provider-side
credential revocation. The first local hook setup may download/build its tools.

Run `pre-commit run --all-files` to inspect the current tracked files. For full
reachable history, use `gitleaks git --redact=100 --log-opts="--all" .`.
Investigate findings privately; a scanner execution error is not proof of a
credential leak. Keep exact, reviewed false-positive exceptions narrowly scoped.

Use ignored local environment/configuration files for credentials. Examples must
contain empty values or clearly fictional placeholders. Do not commit customer
exports, database dumps, authenticated webhook URLs or screenshots with secrets.
