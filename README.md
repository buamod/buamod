<!-- Hero Banner (Camo-safe SMIL, dark/light auto-switch) -->
<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/matrix-hero-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="assets/matrix-hero-light.svg" />
    <img src="assets/matrix-hero-dark.svg" alt="Ibrahim Buamod — buamod" width="800" />
  </picture>
</p>

<p align="center">
  <a href="https://crates.io/crates/npulab"><img src="https://img.shields.io/crates/v/npulab?style=flat-square&label=npulab&color=00c853" alt="crates.io npulab" /></a>
  <a href="https://github.com/buamod/npulab/releases"><img src="https://img.shields.io/github/v/release/buamod/npulab?style=flat-square&color=00c853" alt="npulab release" /></a>
  <a href="https://dev.to/buamod"><img src="https://img.shields.io/badge/DEV.to-buamod-0a0a0a?style=flat-square&logo=devdotto" alt="DEV.to" /></a>
  <a href="https://buamod.medium.com/"><img src="https://img.shields.io/badge/Medium-buamod-0a0a0a?style=flat-square&logo=medium" alt="Medium" /></a>
  <a href="https://ca.linkedin.com/pub/ibrahim-buamod/43/414/91b"><img src="https://img.shields.io/badge/LinkedIn-Ibrahim%20Buamod-0a66c2?style=flat-square&logo=linkedin&logoColor=white" alt="LinkedIn" /></a>
</p>

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/neofetch-card-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="assets/neofetch-card-light.svg" />
    <img src="assets/neofetch-card-dark.svg" alt="buamod neofetch info card" width="385" />
  </picture>
</p>

---

## Featured Open-Source Builds

> **Planned ≠ measured ≠ observed.** Every tool below keeps claims separate from verified state.

### [`npulab`](https://github.com/buamod/npulab)

**Find local AI models for your Mac's Neural Engine + GPU — and verify what runs.**

`npulab` is a pure-Rust CLI + terminal UI for local AI model discovery and Core ML verification:

- **246 catalog models** — 206 NPU-native + 40 LLMs with verified Ollama tags
- **Measured on M4 Max:** `FastViT-T8` ran **0.35–0.36 ms** (`CPU_AND_NE`) vs **3.14–3.40 ms** (`CPU_ONLY`) — **8.7–9.7× faster** with the Neural Engine allowed
- **Verification, not guesswork:** `npulab verify` queries Apple's `MLComputePlan`, saves raw timings + SHA-256, and marks observed placement `not_observed` unless traced
- **Honest execution states:** Core ML NPU-capable, GPU LLM chat, `Other runtime`, unsupported

```bash
curl -fsSL https://raw.githubusercontent.com/buamod/npulab/main/install.sh | sh
```

[Releases v0.1.3](https://github.com/buamod/npulab/releases/tag/v0.1.3) · [crates.io/crates/npulab](https://crates.io/crates/npulab) · [GHCR](https://github.com/buamod/npulab/pkgs/container/npulab)

---

### [`agentproof`](https://github.com/buamod/agentproof)

**Security claims are cheap. AgentProof makes them testable.**

A deterministic harness for AI agents that proves whether a security control *actually held* — using evidence the agent and the enforcer cannot write.

- **Don't trust the guardrail. Verify the state:** verdicts come from independent state snapshots + store mutation logs
- **6 invariants:** `evidence-completeness`, `enforcement-decisions`, `state-integrity`, `no-denied-access`, `no-contradictions`, `policy-version-honored`
- **3 honest outcomes only:** `PASS`, `FAIL`, `INCONCLUSIVE` — missing evidence can never become a pass
- **109 offline tests** (<300 ms) · **11/11 mutation score** (0 false positives on 3 correct control executors)

<a href="https://github.com/buamod/agentproof"><img src="https://img.shields.io/badge/TypeScript-109%20tests%20passing-00c853?style=flat-square&logo=typescript&logoColor=white" alt="agentproof tests" /></a>
<a href="https://github.com/buamod/agentproof"><img src="https://img.shields.io/badge/mutation%20score-11%2F11%20killed-00c853?style=flat-square" alt="mutation score" /></a>

---

### [`sijil` · سِجِل](https://github.com/buamod/sijil)

**Your clipboard, on the record.** Native Swift 6 macOS clipboard manager — no server, no subscription, no analytics.

- **Folder-vault sync backend:** every clip is written as an immutable, content-addressed Markdown note — point it at iCloud Drive, Dropbox, or an Obsidian vault and your existing sync client handles the rest (no OAuth, no sync API)
- **Durability by construction:** SQLite + FTS5 dual-written with atomic `F_FULLFSYNC` publication, write obligations, and sound tombstone collection
- **Secret filtering:** private keys, JWTs, provider API keys, Luhn-valid cards, and password-manager copies never reach disk
- **296 unit tests** across SwiftPM targets · Pure SwiftUI + Carbon hotkeys + `CGEvent` synthetic paste

<a href="https://github.com/buamod/sijil"><img src="https://img.shields.io/badge/Swift%206-296%20tests-00c853?style=flat-square&logo=swift&logoColor=white" alt="sijil tests" /></a>
<a href="https://github.com/buamod/sijil"><img src="https://img.shields.io/badge/macOS-native%20menu%20bar-00c853?style=flat-square&logo=apple&logoColor=white" alt="macOS" /></a>

---

## 📊 Contribution Matrix

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/contrib-matrix-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="assets/contrib-matrix-light.svg" />
    <img src="assets/contrib-matrix-dark.svg" alt="Animated Matrix contribution heatmap" width="800" />
  </picture>
  <br />
  <sub>Auto-synced daily from GitHub's public contribution calendar via <a href=".github/workflows/update-profile.yml">GitHub Actions</a></sub>
</p>

---

## ✍️ Latest Writing

<!-- WRITING:START -->
- **DEV.to:** [I Built a Rust CLI & TUI to Find AI Models That Actually Fit (and Use) My Mac's NPU + GPU](https://dev.to/buamod/i-built-a-rust-cli-tui-to-find-ai-models-that-actually-fit-and-use-my-macs-npu-gpu-4n39)
- **Medium:** [Your Mac Has a Neural Engine. Your Local Chatbot Probably Isn’t Using It.](https://buamod.medium.com/your-mac-has-a-neural-engine-your-local-chatbot-probably-isnt-using-it-e49d248769e5?source=rss-6a411424027b------2)
- **Medium:** [Spinbox — Spinnaker in a box](https://buamod.medium.com/spinbox-spinnaker-in-a-box-e66ad465391b?source=rss-6a411424027b------2)

More writing: **DEV.to** [dev.to/buamod](https://dev.to/buamod) · **Medium** [buamod.medium.com](https://buamod.medium.com/)
<!-- WRITING:END -->

---

## 🔬 Focus

- **Local AI on Apple Silicon & NPUs:** Core ML, `MLComputePlan`, hardware-aware model fitting, reproducible benchmarks
- **Systems & security verification:** deterministic agent guardrails (`agentproof`), native macOS systems (`sijil`), Rust CLI/TUI engineering (`npulab`)
- **Honest reporting:** keeping **planned**, **measured**, and **observed** behavior strictly separate

---

## 🔗 Links

- **GitHub:** [github.com/buamod](https://github.com/buamod) · **npulab:** [github.com/buamod/npulab](https://github.com/buamod/npulab) · **crates.io:** [crates.io/crates/npulab](https://crates.io/crates/npulab)
- **DEV.to:** [dev.to/buamod](https://dev.to/buamod) · **Medium:** [buamod.medium.com](https://buamod.medium.com/) · **LinkedIn:** [Ibrahim Buamod](https://ca.linkedin.com/pub/ibrahim-buamod/43/414/91b)
