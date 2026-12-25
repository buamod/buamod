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

<!-- Two-column terminal split (360 + 390 = 750px < 790px GitHub column limit) -->
<table align="center" border="0">
  <tr>
    <td width="360" valign="top">
      <img src="assets/matrix-rain.gif" alt="Matrix digital rain silicon telemetry" width="355" />
    </td>
    <td width="390" valign="top">
      <picture>
        <source media="(prefers-color-scheme: dark)" srcset="assets/neofetch-card-dark.svg" />
        <source media="(prefers-color-scheme: light)" srcset="assets/neofetch-card-light.svg" />
        <img src="assets/neofetch-card-dark.svg" alt="buamod neofetch info card" width="385" />
      </picture>
    </td>
  </tr>
</table>

---

## ⚡ Featured Open-Source Builds

> **Planned ≠ measured ≠ observed.** Every tool below keeps claims separate from verified state.

<table>
  <tr>
    <td width="50%" valign="top">
      <h3><a href="https://github.com/buamod/npulab">npulab</a></h3>
      <p><strong>Find local AI models for your Mac's Neural Engine + GPU — and verify what runs.</strong></p>
      <p>Pure-Rust CLI + terminal UI for local AI model discovery and Core ML verification:</p>
      <ul>
        <li><strong>246 catalog models</strong> — 206 NPU-native + 40 LLMs with verified Ollama tags</li>
        <li><strong>Measured on M4 Max:</strong> <code>FastViT-T8</code> ran <strong>0.35–0.36&nbsp;ms</strong> (<code>CPU_AND_NE</code>) vs <strong>3.14–3.40&nbsp;ms</strong> (<code>CPU_ONLY</code>) — <strong>8.7–9.7× faster</strong> with the Neural Engine allowed</li>
        <li><strong>Verification, not guesswork:</strong> <code>npulab verify</code> queries Apple's <code>MLComputePlan</code>, saves raw timings + SHA-256, and marks observed placement <code>not_observed</code> unless traced</li>
        <li><strong>Honest execution states:</strong> Core ML NPU-capable, GPU LLM chat, <code>Other runtime</code>, unsupported</li>
      </ul>
<pre><code>curl -fsSL https://raw.githubusercontent.com/buamod/npulab/main/install.sh | sh</code></pre>
      <p>
        <a href="https://github.com/buamod/npulab/releases/tag/v0.1.3">Releases v0.1.3</a> ·
        <a href="https://crates.io/crates/npulab">crates.io/crates/npulab</a> ·
        <a href="https://github.com/buamod/npulab/pkgs/container/npulab">GHCR</a>
      </p>
    </td>
    <td width="50%" valign="top">
      <h3><a href="https://github.com/buamod/agentproof">agentproof</a></h3>
      <p><strong>Security claims are cheap. AgentProof makes them testable.</strong></p>
      <p>A deterministic harness for AI agents that proves whether a security control <em>actually held</em> — using evidence the agent and the enforcer cannot write.</p>
      <ul>
        <li><strong>Don't trust the guardrail. Verify the state:</strong> verdicts come from independent state snapshots + store mutation logs</li>
        <li><strong>6 invariants:</strong> <code>evidence-completeness</code>, <code>enforcement-decisions</code>, <code>state-integrity</code>, <code>no-denied-access</code>, <code>no-contradictions</code>, <code>policy-version-honored</code></li>
        <li><strong>3 honest outcomes only:</strong> <code>PASS</code>, <code>FAIL</code>, <code>INCONCLUSIVE</code> — missing evidence can never become a pass</li>
        <li><strong>109 offline tests</strong> (&lt;300&nbsp;ms) · <strong>11/11 mutation score</strong> (0 false positives on 3 correct control executors)</li>
      </ul>
      <p>
        <a href="https://github.com/buamod/agentproof"><img src="https://img.shields.io/badge/TypeScript-109%20tests%20passing-00c853?style=flat-square&logo=typescript&logoColor=white" alt="agentproof tests" /></a>
        <a href="https://github.com/buamod/agentproof"><img src="https://img.shields.io/badge/mutation%20score-11%2F11%20killed-00c853?style=flat-square" alt="mutation score" /></a>
      </p>
    </td>
  </tr>
  <tr>
    <td colspan="2" valign="top">
      <h3><a href="https://github.com/buamod/sijil">sijil · سِجِل</a></h3>
      <p><strong>Your clipboard, on the record.</strong> Native Swift 6 macOS clipboard manager — no server, no subscription, no analytics.</p>
      <ul>
        <li><strong>Folder-vault sync backend:</strong> every clip is written as an immutable, content-addressed Markdown note — point it at iCloud Drive, Dropbox, or an Obsidian vault and your existing sync client handles the rest (no OAuth, no sync API)</li>
        <li><strong>Durability by construction:</strong> SQLite + FTS5 dual-written with atomic <code>F_FULLFSYNC</code> publication, write obligations, and sound tombstone collection</li>
        <li><strong>Secret filtering:</strong> private keys, JWTs, provider API keys, Luhn-valid cards, and password-manager copies never reach disk</li>
        <li><strong>296 unit tests</strong> across SwiftPM targets · Pure SwiftUI + Carbon hotkeys + <code>CGEvent</code> synthetic paste</li>
      </ul>
      <p>
        <a href="https://github.com/buamod/sijil"><img src="https://img.shields.io/badge/Swift%206-296%20tests-00c853?style=flat-square&logo=swift&logoColor=white" alt="sijil tests" /></a>
        <a href="https://github.com/buamod/sijil"><img src="https://img.shields.io/badge/macOS-native%20menu%20bar-00c853?style=flat-square&logo=apple&logoColor=white" alt="macOS" /></a>
      </p>
    </td>
  </tr>
</table>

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
- **Medium:** [Spinbox — Spinnaker in a box](https://buamod.medium.com/spinbox-spinnaker-in-a-box-e66ad465391b?source=rss-6a411424027b------2)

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
