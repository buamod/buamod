# Ibrahim Buamod · `buamod`

**Building open-source tools for honest local AI on Apple Silicon and NPUs.**

I build practical tools for local AI on Macs and NPU laptops — helping developers answer: *what fits my machine, what actually runs, and where is it really executing?*

---

## Featured project: [`npulab`](https://github.com/buamod/npulab)

**Find local AI models for your Mac's Neural Engine + GPU — and verify what runs.**

`npulab` is an open-source Rust CLI + terminal UI for local AI model discovery and Core ML verification:

- **Hardware-aware shortlist:** 246 catalog models — 206 NPU-native entries plus 40 LLMs whose Ollama tags are verified to resolve on the official registry.
- **Honest execution states:** Core ML NPU-capable models, GPU LLM chat, `Other runtime`, and unsupported models are kept distinct.
- **Measured on M4 Max:** `FastViT-T8` ran at **0.35–0.36 ms** median with `CPU_AND_NE` allowed (GPU excluded) vs **3.14–3.40 ms** `CPU_ONLY` — 8.7–9.7× faster with the Neural Engine allowed.
- **Verification, not guesswork:** `npulab verify` queries Apple's `MLComputePlan`, saves raw timings and artifact SHA-256, and marks observed placement `not_observed` unless a real runtime trace exists. `npulab compare` compares matching runs.
- **Simple install:** one-line installer, `cargo install npulab`, or GitHub Releases.

```bash
curl -fsSL https://raw.githubusercontent.com/buamod/npulab/main/install.sh | sh
```

`v0.1.3` is live on [GitHub Releases](https://github.com/buamod/npulab/releases/tag/v0.1.3) and [crates.io](https://crates.io/crates/npulab).

---

## Latest writing

- **DEV.to:** [I Built a Rust CLI & TUI to Find AI Models That Actually Fit (and Use) My Mac's NPU + GPU](https://dev.to/buamod/i-built-a-rust-cli-tui-to-find-ai-models-that-actually-fit-and-use-my-macs-npu-gpu-4n39)
- **Medium:** [Your Mac Has a Neural Engine. Your Local Chatbot Probably Isn’t Using It.](https://buamod.medium.com/your-mac-has-a-neural-engine-your-local-chatbot-probably-isnt-using-it-e49d248769e5)

More writing:
- **DEV.to:** [dev.to/buamod](https://dev.to/buamod)
- **Medium:** [buamod.medium.com](https://buamod.medium.com/)

---

## Focus

- Local AI on Apple Silicon (M1–M4): Core ML, `MLComputePlan`, model fit, and reproducible benchmarks
- Rust CLI/TUI engineering and honest hardware reporting
- Tools that keep **planned**, **measured**, and **observed** behavior separate

---

## Links

- **npulab:** https://github.com/buamod/npulab · https://crates.io/crates/npulab
- **DEV.to:** https://dev.to/buamod
- **Medium:** https://buamod.medium.com/
- **LinkedIn:** https://ca.linkedin.com/pub/ibrahim-buamod/43/414/91b
