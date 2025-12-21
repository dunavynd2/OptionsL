# OptionsL
Enterprise CLI Options Analysis Platform

## Features
- Modular CLI for options analysis (Black-Scholes, Monte Carlo, IV, Vega, etc.)
- Dockerized for reproducible builds
- Web Application Firewall (WAF) with OWASP ModSecurity
- Automated security scans (OWASP ZAP, Bandit, Snyk)
- SHA-256 API key hash validation
- Logging, error handling, and extensibility

## Setup

1. Clone/download the repo.
2. Set your API key hash in `docker-compose.yml` (`API_KEY_HASH`).
3. (Optional) Set your Snyk token for dependency scanning.
4. Run `bash setup.sh` to build and start everything.
5. Access the CLI with `docker-compose run app`.
6. View logs in `./logs/app.log`.
7. Security scan reports in `zap_report/zap_report.html`.

## Security
- All API keys are validated using SHA-256 hashes.
- WAF blocks common attacks.
- Automated scans run on every build.

## Extending
- Add new models in `models/`.
- Add new data sources in `data/`.
- Update Dockerfile and requirements as needed.

## License
MIT
