from textual.app import App, ComposeResult
from textual.containers import VerticalScroll
from textual.widgets import Footer, Markdown, Static, TabbedContent, TabPane

BANNER = r"""
╔═╗╔═╗╦═╗╔╦╗╦ ╦╔═╗╦╔═   ╔═╗╦ ╦╦═╗╔═╗╦ ╦╦╔╦╗
╚═╗╠═╣╠╦╝ ║ ╠═╣╠═╣╠╩╗   ╠═╝║ ║╠╦╝║ ║╠═╣║ ║ 
╚═╝╩ ╩╩╚═ ╩ ╩ ╩╩ ╩╩ ╩   ╩  ╚═╝╩╚═╚═╝╩ ╩╩ ╩ 
"""

TAGLINE = "Linux SysAdmin  •  Networking  •  Cloud Infrastructure  •  Agentic AI"

ABOUT_MD = """
## About Myself

I am a final-year Information Technology undergraduate and hands-on infrastructure builder who prefers learning by deploying real systems rather than just reading documentation. Whether it is configuring a headless Linux server, debugging a routing table, or orchestrating local AI agents without cloud lock-in, I enjoy understanding how systems behave under the hood.

My core focus sits at the intersection of **Linux system administration, computer networking, cloud infrastructure, and local-first Agentic AI**. I run a 24/7 self-hosted homelab where I treat my own hardware as a live sandbox for networking, storage, DNS, VPNs, and automated Python services. Outside the terminal, I enjoy cricket, music, creative writing, and exploring how technology can solve practical everyday problems.

* **Location:** Indore, Madhya Pradesh, India
* **GitHub:** `github.com/Sarthak-Purohit`
* **Target Roles:** DevOps, Cloud Infrastructure, Network Engineering, & Agentic AI Systems

---

## Education

* **B.Tech in Information Technology (2023 – 2027)**
  *Acropolis Institute of Technology and Research, Indore (Affiliated to RGPV)*

* **Senior Secondary — Class 12th, CBSE (2022)**
  *Bharat Mata Convent Senior Secondary School, Ganj Basoda, MP*

* **Secondary — Class 10th, CBSE (2020)**
  *Bharat Mata Convent Senior Secondary School, Ganj Basoda, MP*
"""

SKILLS_MD = """
## Technical Stack

| Domain | Tools & Technologies |
| :--- | :--- |
| **OS & SysAdmin** | Ubuntu, Debian, Bash, systemd, SSH, Samba (SMB/CIFS) |
| **Networking** | Cisco Packet Tracer, Tailscale Mesh VPN, Pi-hole DNS, DPI |
| **Cloud & DevOps** | AWS, Git, Linux Servers, Self-Hosted Infrastructure |
| **Programming & AI** | Python, Local LLMs (Ollama, Open WebUI), Multi-Agent Systems |
| **Homelab** | Raspberry Pi 5 (NVMe NAS), Ubuntu 24 LTS Headless Server |
"""

DEVSWARM_MD = """
## DevSwarm Local — Multi-Agent Autonomous Coding Orchestrator

**Overview**
DevSwarm Local is a local-first, multi-agent coding orchestrator engineered to plan, write, test, and integrate code autonomously without relying on paid cloud LLM APIs. Built to run on consumer hardware using Small Language Models (SLMs), it brings parallel agentic workflows to an air-gapped local environment.

**Architecture & How It Works**
* **Git Worktree Isolation:** Instead of heavy container overhead, each autonomous agent operates inside its own isolated Git worktree. Multiple agents can modify different branches of a repository simultaneously without file-lock conflicts.
* **Backend Orchestration:** A **Python & FastAPI** control plane manages task decomposition, agent lifecycles, prompt routing, and merge validation.
* **Local LLM Inference:** Powered by local models via Ollama, paired with a custom 15–20 task baseline evaluation suite designed to benchmark fine-tuned 3B models against base models.
* **Frontend Dashboard:** A **React** interface for dispatching tasks, monitoring live agent execution states, and reviewing diffs.

**Tech Stack:** `Python` • `FastAPI` • `React` • `Git Worktrees` • `Local LLMs / SLMs`
**Repository:** `github.com/Sarthak-Purohit/DevSwarm-Local`
"""

NETAGENT_MD = """
## Project NetAgent — AI-Powered Network Security Sentinel

**Overview**
Project NetAgent is a command-line AI network security auditor that combines traditional packet-level network diagnostics with local LLM reasoning. Instead of dumping raw logs for an administrator to parse manually, NetAgent inspects live traffic, scans active hosts, and explains anomalies in plain English.

**Architecture & How It Works**
* **Deep Packet Inspection (DPI):** Captures and analyzes live network traffic to identify unusual protocols, suspicious payloads, and unexpected outbound connections.
* **Automated Port & Service Scanning:** Maps open ports and exposed services across local subnets to flag misconfigurations or unnecessary attack surfaces.
* **ReAct Reasoning Loop:** Feeds structured scan and packet telemetry into a local **Llama 3** model running on **Ollama** using the ReAct (Reason + Act) framework—allowing the agent to decide which diagnostic tool to invoke next.
* **Edge Deployment:** Lightweight enough to run directly from a Raspberry Pi on the local network for continuous auditing.

**Tech Stack:** `Python` • `Deep Packet Inspection` • `Port Scanning` • `Ollama (Llama 3)` • `ReAct Framework` • `Raspberry Pi`
"""

HOMELAB_MD = """
## 24/7 Self-Hosted NAS & Homelab Infrastructure

**Overview**
My homelab is a continuously running personal cloud and networking testbed. Rather than only simulating topologies in software, I maintain real Linux servers and network hardware to practice uptime management, storage architecture, remote access security, and self-hosted AI deployment.

**Hardware Topology**
* **Primary Node:** Raspberry Pi 5 (8 GB RAM) booted from an Official 256 GB M.2 2230 NVMe SSD.
* **Compute & Secondary Nodes:** Older Lenovo laptop repurposed as a headless **Ubuntu 24 LTS** server (256 GB SSD), alongside Raspberry Pi 3 Model B and Raspberry Pi 2 nodes.
* **Storage & Networking:** 1 TB SATA hard drive for bulk NAS storage, TP-Link TL-WR845N configured as a wireless bridge router, running over JioFiber broadband.

**Running Services & Stack**
* **Samba (SMB/CIFS) NAS:** Centralized, authenticated file sharing across Linux, Windows, and mobile devices on the LAN.
* **Pi-hole DNS:** Network-wide DNS sinkhole for ad-blocking, local DNS resolution, and query monitoring.
* **Tailscale Mesh VPN:** Zero-config WireGuard-based mesh VPN providing encrypted SSH and service access from outside the home network without exposing raw ports.
* **Self-Hosted AI & Automation:** Runs local **Ollama**, **Open WebUI**, **Hermes Agent** (with a private Telegram bot interface), and automated background Python workers.
"""

LEARNING_MD = """
## Active Learning & Engineering Roadmap

1. **Production-Grade Linux & Networking**
   Bridging networking and system administration theory (CCNA + RHCSA) with real-world troubleshooting—systemd unit hardening, SSH key management, DNS, and packet-level debugging.
2. **Fine-Tuning & Evaluating Local SLMs**
   Building reproducible datasets and evaluation suites to fine-tune lightweight GGUF models (e.g., Llama 3.2) for specialized local tasks on constrained hardware.
3. **DevOps & Cloud-Native Workflows**
   Automating deployments, static site pipelines (Hugo + Markdown), and hybrid infrastructure that connects local homelab nodes with cloud services.
4. **Building in Public**
   Documenting weekly progress, architecture decisions, and technical lessons through open-source tooling and terminal-native interfaces.
"""


class PortfolioApp(App):
    CSS = """
    Screen {
        background: #0a0a0a;
    }
    #banner {
        width: 100%;
        text-align: center;
        color: #00ff41;
        text-style: bold;
        padding: 1 0 0 0;
        background: #0a0a0a;
    }
    #tagline {
        width: 100%;
        text-align: center;
        color: #ffb000;
        padding: 0 0 1 0;
        background: #0a0a0a;
    }
    Footer {
        background: #111111;
        color: #ffb000;
    }
    #main-tabs {
        height: 1fr;
    }
    #project-tabs {
        height: 1fr;
    }
    TabPane {
        padding: 1 2;
    }
    Markdown {
        margin: 0;
    }
    """

    BINDINGS = [
        ("1", "show_tab('about')", "About"),
        ("2", "show_tab('skills')", "Skills"),
        ("3", "show_tab('projects')", "Projects"),
        ("4", "show_tab('learning')", "Learning"),
        ("q", "quit", "Quit"),
    ]

    def compose(self) -> ComposeResult:
        yield Static(BANNER.strip("\n"), id="banner")
        yield Static(TAGLINE, id="tagline")
        with TabbedContent(initial="about", id="main-tabs"):
            with TabPane("1. About & Education", id="about"):
                yield VerticalScroll(Markdown(ABOUT_MD))
            with TabPane("2. Skills", id="skills"):
                yield VerticalScroll(Markdown(SKILLS_MD))
            with TabPane("3. Projects", id="projects"):
                with TabbedContent(initial="devswarm", id="project-tabs"):
                    with TabPane("DevSwarm Local", id="devswarm"):
                        yield VerticalScroll(Markdown(DEVSWARM_MD))
                    with TabPane("Project NetAgent", id="netagent"):
                        yield VerticalScroll(Markdown(NETAGENT_MD))
                    with TabPane("NAS & Homelab", id="homelab"):
                        yield VerticalScroll(Markdown(HOMELAB_MD))
            with TabPane("4. Learning", id="learning"):
                yield VerticalScroll(Markdown(LEARNING_MD))
        yield Footer()

    def action_show_tab(self, tab_id: str) -> None:
        self.query_one("#main-tabs", TabbedContent).active = tab_id


def main() -> None:
    PortfolioApp().run()
