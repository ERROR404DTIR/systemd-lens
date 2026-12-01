# systemd Lens

Review service and timer units without starting or changing anything on the machine.

<p align="center"><img src="assets/banner.svg" alt="systemd Lens animated banner" width="100%"></p>

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB) ![Runtime](https://img.shields.io/badge/Runtime-stdlib-16A34A) ![License](https://img.shields.io/badge/License-MIT-8B5CF6)

## Why it exists

Unit files can contain subtle dependency and execution mistakes. A read-only report is useful before a service is installed or a deployment is changed.

## Features

- Detects duplicate directives and services with no ExecStart.
- Extracts After, Before, Wants, Requires and related dependencies.
- Exports a Mermaid dependency graph.
- Never invokes systemctl or changes unit files.

## Run

```bash
python3 main.py ./worker.service
python3 main.py ./units/ --mermaid units.mmd
python3 -m unittest discover -s tests -v
```

## Limitations

This is a static first-pass parser, not systemd itself. It does not expand specifiers, merge drop-ins or validate the full directive grammar. Use systemd-analyze verify for authoritative validation.

## License

MIT. See [LICENSE](LICENSE).

More tools: [error404dt.ir](https://error404dt.ir).
