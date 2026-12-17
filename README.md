# sarthak-purohit

An interactive terminal user interface (TUI) portfolio built with Python and [Textual](https://textual.textualize.io/).

## Quick Start

Run it directly in an isolated environment without installing anything permanently (no local Python installation required):

```bash
uvx sarthak-purohit
```

To pull the latest version if you have run it before:

```bash
uvx --refresh sarthak-purohit
```

## Installing `uv` (One-Time Setup)

If you don't have `uv` installed yet, run the command for your OS, then reopen your terminal:

**Linux & macOS**
```bash
curl -LsSf [https://astral.sh/uv/install.sh](https://astral.sh/uv/install.sh) | sh
```

**Windows (PowerShell)**
```powershell
powershell -ExecutionPolicy ByPass -c "irm [https://astral.sh/uv/install.ps1](https://astral.sh/uv/install.ps1) | iex"
```

**Windows (`winget`)**
```powershell
winget install --id=astral-sh.uv -e
```

> **Windows Tip:** Run `uvx sarthak-purohit` inside **Windows Terminal** (default on Windows 11) rather than legacy `cmd.exe` for full 24-bit color, mouse support, and crisp Unicode rendering.

## Navigation

| Key | Section |
| :--- | :--- |
| `1` | About & Education |
| `2` | Technical Skills |
| `3` | Projects (DevSwarm Local, Project NetAgent, NAS & Homelab) |
| `4` | Active Learning & Engineering Roadmap |
| `q` | Quit |

## Local Development

```bash
git clone [https://github.com/Sarthak-Purohit/sarthak-purohit.git](https://github.com/Sarthak-Purohit/sarthak-purohit.git)
cd sarthak-purohit
uv run sarthak-purohit
```
