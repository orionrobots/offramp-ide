# Roadmap

## Overview

offramp-ide aims to provide a seamless off-ramp for learners transitioning from Scratch
to Python programming. The project is built incrementally, starting from a solid base
and growing towards a full bridging environment.

---

## Phase 1 – Foundation (Current)

**Starting point: [Thonny](https://thonny.org/)**

Thonny is a beginner-friendly Python IDE widely used in education. offramp-ide derives
from Thonny, inheriting its approachable interface and adding Scratch-specific
extensions.

Milestone deliverables:

- [x] Project scaffolding (pyproject.toml, uv, pre-commit, CI/CD)
- [ ] Package and distribute offramp-ide as a standalone application
  - Windows self-contained executable
  - Linux tarball
  - macOS DMG
- [ ] Basic Thonny integration verified

---

## Phase 2 – Scratch Asset Browser

**Intent: let learners reuse what they already have**

A Scratch project file (`.sb3`) is a ZIP archive containing sprites, costumes, sounds,
and scripts. This phase adds a panel inside the IDE to browse and extract those assets.

Milestone deliverables:

- [ ] `.sb3` file parser (sprites, costumes, sounds)
- [ ] Asset browser panel integrated into the Thonny UI
  - Browse sprites and costumes
  - Preview assets inline
  - Export / convert assets for use in Python projects
- [ ] Import a Scratch sprite as a [Pygame Zero](https://pygame-zero.readthedocs.io/)
  `Actor` image

---

## Phase 3 – Python Environment with Pygame Zero

**Intent: make the first Python game feel familiar**

[Pygame Zero](https://pygame-zero.readthedocs.io/) (`pgzero`) is a beginner-friendly
game library for Python that maps closely to the mental model learners already have from
Scratch.

Milestone deliverables:

- [ ] Integrated Pygame Zero support
  - Pre-configured game project template
  - Asset pipeline from the Scratch browser to a `pgzero` game directory
- [ ] Code scaffolding: generate Python / pgzero stubs from Scratch sprites and
  event handlers
- [ ] Side-by-side view: Scratch project overview and equivalent pgzero code skeleton

---

## Phase 4 – Learning Pathway

**Intent: guided, self-paced transition**

- [ ] Interactive tutorials bridging key Scratch concepts to Python equivalents
- [ ] Scratch block → Python code mapping reference panel
- [ ] Project templates for common Scratch patterns (movement, sensing, broadcasts)
- [ ] Progress tracking for learners

---

## Long-Term Vision

A complete learning environment where a student can open their existing Scratch project
and receive guided assistance converting it to a Python / Pygame Zero project, with
their existing assets, sprites, and logic preserved and clearly mapped to the new code.
