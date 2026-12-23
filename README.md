<div align="center">

<img src="assets/logo.svg" width="110" alt="SUI Hunter logo">

<img src="assets/banner.gif" width="900" alt="Animated SUI Hunter V3.0 banner">

# ⚡ SUI HUNTER V3.0

### Cyberpunk CLI + Browser Security Review Framework

**Developed & maintained by [@surjsing26-hub](https://github.com/surjsing26-hub)**

[![Developer](https://img.shields.io/badge/Developer-surjsing26--hub-00ffc3?style=for-the-badge&logo=github&logoColor=white)](https://github.com/surjsing26-hub)
![Version](https://img.shields.io/badge/Version-3.0-b38aff?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3-55cfff?style=for-the-badge&logo=python&logoColor=white)
![Modes](https://img.shields.io/badge/Mode-CLI%20%2B%20Browser-00ffc3?style=for-the-badge)

*Authorized local security research • Analyze • Review • Report*

</div>

## 🖥️ Interfaces

- **CLI:** Rich-powered colorful text interface and title animation.
- **Browser:** Dark cyberpunk dashboard with a decorative animated radar and Matrix effect, backed by the same Python engine and SQLite database.

### Browser demo

![Browser dashboard preview](assets/browser-demo.png)

Static render of the dashboard with sample empty state.

### CLI demo

![Animated CLI walkthrough](assets/cli-demo.gif)

Illustrative animation of the menu, not a recorded live assessment.

## 🚀 Installation

Prerequisites: Python 3 and python3-venv (Kali Linux).

### 1. Clone the repository

```bash
git clone https://github.com/surjsing26-hub/SUI-HUNTER.git
```

### 2. Enter the project directory

```bash
cd SUI-HUNTER
```

### 3. Start SUI HUNTER

```bash
chmod +x sui-hunter.sh
./sui-hunter.sh
```

The launcher installs dependencies on first run in an internal environment. No manual activation is needed.

### Browser or combined mode

```bash
./sui-hunter.sh --web
./sui-hunter.sh --all
```

Browser dashboard: http://127.0.0.1:8080

## 🛡️ Actual capabilities

| Capability | Implementation |
|---|---|
| Local HTTP security review | Non-destructive HTTP `HEAD` checks to loopback targets only, with explicit authorization acknowledgement and no redirects |
| Evidence import | Import JSON findings and remove exact duplicates |
| Review database | Store report history locally in SQLite |
| Reporting | Export stored reports as JSON |
| AI review | Optional Ollama-based draft interpretation; manual verification required |
| User interface | CLI and localhost browser dashboard share report history |

**Not included:** scanning external targets, autonomous exploitation, confirmed vulnerability detection, bug bounty submissions, or guaranteed bounty findings. This is a local security review starter, not a fully autonomous bug bounty scanner. The radar is a visual effect, not a live network map.

## 🧪 Safe local demo

Run a disposable demo HTTP service in another terminal, from a directory with no private files:

```bash
python3 -m http.server 8000 --bind 127.0.0.1
```

Open the CLI or web interface and review `http://127.0.0.1:8000` after affirming your authorization.

Example import document:

```json
{
  "target": "lab",
  "findings": [
    {"title": "Example", "severity": "review", "evidence": "Example evidence"}
  ]
}
```

## 🤖 Optional AI

If you have Ollama installed separately, obtain the `qwen2.5:3b` model for optional local report interpretation. Do not supply secrets or treat AI output as a verified vulnerability.

## ✅ Tests

```bash
python3 -m unittest discover -s tests
```

## 🔐 Security notes

- The browser service is intended for `127.0.0.1` only. Do **not** make it public or expose reports through a tunnel.
- Reports are stored **unencrypted** on the local machine.
- Imported findings must be independently validated and assessed against the applicable program policy.
- Only test systems for which you have explicit authorization.
- **License:** No license has been selected. Add one deliberately before public distribution.

---

<div align="center">

**SUI HUNTER V3.0 — Created and maintained by [surjsing26-hub](https://github.com/surjsing26-hub)**

[GitHub Profile](https://github.com/surjsing26-hub)

</div>
