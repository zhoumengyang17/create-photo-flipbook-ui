# Security Policy

## Supported Versions

| Version | Supported |
| --- | --- |
| `1.0.0.2` (current) | Yes |
| Earlier versions | No — please upgrade |

## Reporting a Vulnerability

Please **do not** open a public issue for a security vulnerability.

Report it privately using GitHub's [Security Advisories](https://github.com/zhoumengyang17/create-photo-flipbook-ui/security/advisories/new) for this repository. Include:

- a description of the issue and its potential impact;
- steps to reproduce (a proof of concept if possible);
- affected files/versions and the OS/Python version used;
- any suggested fix.

You can expect an acknowledgement within about 7 days. Please allow time for a fix and a small-version release before public disclosure.

## Scope and Notes

- The skills are local tools. They do not require credentials, do not send photos to remote servers by themselves, and do not include API keys. Do not commit secrets or personal paths.
- `photo-zine-flipbook/scripts/serve_book.ps1` binds to `127.0.0.1` only and rejects path traversal outside `-Root`. `python -m http.server` should likewise be bound to `127.0.0.1` and used only for local preview.
- `photo_library.py` imports an external `photo-search` engine from a directory you explicitly provide (`--engine-dir` / `PHOTO_SEARCH_ENGINE_DIR`). Only point it at source code you trust.
- Copyright, portrait or takedown requests for the *Mist City · Chongqing* project material are handled as described in [`NOTICE.md`](NOTICE.md).