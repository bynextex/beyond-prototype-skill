# Beyond Prototype

[![Validate Skill](https://github.com/bynextex/beyond-prototype-skill/actions/workflows/ci.yml/badge.svg)](https://github.com/bynextex/beyond-prototype-skill/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-green?style=flat-square)](LICENSE)

Production engineering gates for mobile and app development. Prevents AI-generated prototypes from shipping as finished products by enforcing memory lifecycle cleanup, edge-case coverage, accessibility, design-system consistency, security audits, and UX state completeness.

AI ile uretilmis prototiplerin urun olarak gonderilmesini engelleyen mobil ve uygulama gelistirme icin uretim muhendisligi kontrol noktalari. Bellek yasam dongusu temizligi, uc durum kapsamasi, erisilebilirlik, tasarim sistemi tutarliligi, guvenlik denetimleri ve kullanici deneyimi durum butunlugunu zorunlu kilar.

## English Overview

### The Problem

Most AI-generated apps look complete during a quick simulator walkthrough, then fall apart the moment real users open them on slow networks, low-end phones, or screen readers. Unclosed listeners drain memory, unguarded taps trigger duplicate submissions, tokens end up in plain storage, and screens freeze whenever an API stalls. Writing syntax is cheap now; shipping software that holds up under real traffic and real hands is the actual craft.

### What This Skill Does

Installs a 3-phase production gate into your AI coding agent (Claude Desktop, Claude Code, Cursor, Antigravity, Codex) that runs automatically on mobile, web app, and UI-heavy tasks:

**Phase 1: UX State Matrix** - Forces every screen to define Loading, Empty, Error, Offline, and Success states before any UI code is written. Enforces design tokens over magic numbers.

**Phase 2: Five-Pillar Audit** - Runs five deterministic checks after the happy path works:

| Pillar | What it catches |
|:-------|:----------------|
| Memory & Lifecycle | Leaked timers, listeners, subscriptions, retain cycles, unbounded lists |
| Edge Cases | Double-tap bugs, race conditions, boundary data, permission denials, timezone issues |
| Accessibility | Small touch targets, missing screen reader labels, low contrast, broken Dynamic Type |
| Security & Privacy | Hardcoded secrets, insecure token storage, unvalidated deep links, PII in logs |
| Architecture Hygiene | Business logic in views, silent catch blocks, missing error boundaries |

**Phase 3: Verification Loop** - Runs typechecker, linter, tests, and the included static audit scanner before marking anything complete.

### Platform Support

Deep reference guides with concrete anti-patterns and fixes for:
- React Native / Expo
- iOS (Swift / SwiftUI)
- Android (Kotlin / Jetpack Compose)
- Flutter

### Install

Choose your tool below. Each command works standalone.

#### 1. Claude Desktop (Plugins UI)

Open **Plugins -> Add -> Add Marketplace** and enter:

```text
bynextex/beyond-prototype-skill
```

*(If your client requires a full URL, use `https://github.com/bynextex/beyond-prototype-skill.git`)*

Then install **beyond-prototype-skill** from the marketplace list.

#### 2. Claude Code

**Option A: Plugin Marketplace (recommended)**

Run inside Claude Code:
```text
/plugin marketplace add bynextex/beyond-prototype-skill
```

Then install the plugin:
```text
/plugin install beyond-prototype-skill@beyond-prototype
```

**Option B: Project `CLAUDE.md`**
```bash
curl -fsSL https://raw.githubusercontent.com/bynextex/beyond-prototype-skill/main/CLAUDE.md -o CLAUDE.md
```

#### 3. Cursor

Add as a project rule (`.cursor/rules/beyond-prototype.mdc`):
```bash
mkdir -p .cursor/rules && curl -fsSL https://raw.githubusercontent.com/bynextex/beyond-prototype-skill/main/.cursor/rules/beyond-prototype.mdc -o .cursor/rules/beyond-prototype.mdc
```

Or install as a personal skill:
```bash
curl -fsSL https://raw.githubusercontent.com/bynextex/beyond-prototype-skill/main/install.sh | bash -s -- "$HOME/.cursor/skills"
```

#### 4. Antigravity

**macOS / Linux:**
```bash
curl -fsSL https://raw.githubusercontent.com/bynextex/beyond-prototype-skill/main/install.sh | bash
```

**Windows (PowerShell):**
```powershell
irm https://raw.githubusercontent.com/bynextex/beyond-prototype-skill/main/install.ps1 | iex
```

#### 5. Codex (OpenAI Codex CLI)

**Global skill (`~/.codex/skills`):**
```bash
curl -fsSL https://raw.githubusercontent.com/bynextex/beyond-prototype-skill/main/install.sh | bash -s -- "$HOME/.codex/skills"
```

**Per-project `AGENTS.md`:**
```bash
curl -fsSL https://raw.githubusercontent.com/bynextex/beyond-prototype-skill/main/AGENTS.md -o AGENTS.md
```

### Static Audit Scanner

The repo includes `scripts/audit_prototype.py`, a deterministic scanner that flags common vibe-coding red flags:

```bash
python scripts/audit_prototype.py ./my-app
```

Detects: hardcoded secrets, empty catch blocks, magic color values, potential listener leaks, and missing accessibility attributes.

### Validation

```bash
python scripts/validate_skill.py
python -m unittest discover -s tests -v
```

---

## Turkce Ozet

### Sorun

Yapay zekanin cikardigi kodlar gelistirici ekraninda sorunsuz gorunse de gercek kullanici cihazinda, yavas aglarda veya ekran okuyucularda ilk dakikadan acik verir. Temizlenmeyen dinleyiciler bellegi sisirir, cift tiklama korumasi olmayan formlar mukerrer kayit uretir, gizli anahtarlar duz metin depolamada kalir ve internet koptugunda arayuz kilitlenir. Artik kod satiri yazdirmak kolay; asil farki yaratan sey, uygulamayi gercek dunya kosullarinda saglam tutan muhendislik refleksleri ve tasarim butunlugudur.

### Ne Yapar

AI kodlama ajaniniza (Claude Desktop, Claude Code, Cursor, Antigravity, Codex) 3 fazli bir uretim kontrol noktasi kurar:

1. **Faz 1: UX Durum Matrisi** - Her ekranin Yukleniyor, Bos, Hata, Cevrimdisi ve Basarili durumlarini UI kodu yazilmadan once tanimlamasini zorunlu kilar.
2. **Faz 2: Bes Sutun Denetimi** - Bellek yasam dongusu, uc durumlar, erisilebilirlik, guvenlik ve mimari hijyeni deterministik olarak kontrol eder.
3. **Faz 3: Dogrulama Dongusu** - Tip denetleyici, linter, testler ve dahili statik tarayiciyi calistirarak sonucu onaylar.

### Kurulum

Kullandiginiz araca gore asagidaki tek satirlik komutu calistirin veya kopyalayin:

#### 1. Claude Desktop (Masaustu Uygulamasi)

**Eklentiler -> Ekle -> Pazar yeri ekle** penceresini acip asagidaki degeri yapistirin:

```text
bynextex/beyond-prototype-skill
```

*(Tam URL gerekirse `https://github.com/bynextex/beyond-prototype-skill.git` adresini girin.)*

#### 2. Claude Code

Pazar yerini ekleyin:
```text
/plugin marketplace add bynextex/beyond-prototype-skill
```

Ardindan eklentiyi kurun:
```text
/plugin install beyond-prototype-skill@beyond-prototype
```

#### 3. Cursor

Proje kurali olarak eklemek icin:
```bash
mkdir -p .cursor/rules && curl -fsSL https://raw.githubusercontent.com/bynextex/beyond-prototype-skill/main/.cursor/rules/beyond-prototype.mdc -o .cursor/rules/beyond-prototype.mdc
```

#### 4. Antigravity

**macOS / Linux:**
```bash
curl -fsSL https://raw.githubusercontent.com/bynextex/beyond-prototype-skill/main/install.sh | bash
```

**Windows (PowerShell):**
```powershell
irm https://raw.githubusercontent.com/bynextex/beyond-prototype-skill/main/install.ps1 | iex
```

#### 5. Codex (OpenAI Codex CLI)

```bash
curl -fsSL https://raw.githubusercontent.com/bynextex/beyond-prototype-skill/main/install.sh | bash -s -- "$HOME/.codex/skills"
```

### Statik Denetim Tarayicisi

```bash
python scripts/audit_prototype.py ./benim-uygulamam
```

Tespit eder: Sabit kodlanmis gizli anahtarlar, bos catch bloklari, sihirli renk degerleri, temizlenmemis dinleyiciler ve eksik erisilebilirlik nitelikleri.

## Structure / Proje Yapisi

```text
beyond-prototype-skill/
├── .claude-plugin/           # Claude Desktop & Claude Code marketplace/plugin manifests
├── .cursor/rules/            # Cursor alwaysApply rule (.mdc)
├── .github/workflows/ci.yml  # GitHub Actions CI
├── skills/beyond-prototype/
│   ├── SKILL.md              # Core 3-phase production gate (<160 lines)
│   └── references/
│       ├── memory-lifecycle.md
│       ├── edge-case-matrix.md
│       ├── a11y-ux-design.md
│       └── security-audit.md
├── scripts/
│   ├── audit_prototype.py    # Static scanner for vibe-coding red flags
│   └── validate_skill.py     # SKILL.md & plugin manifest validator
├── tests/
│   └── test_audit_prototype.py
├── AGENTS.md / CLAUDE.md     # Root instruction files for Codex & Claude Code
├── install.sh / install.ps1  # Cross-platform installers
├── LICENSE
└── README.md
```

## License / Lisans

MIT License. See [LICENSE](LICENSE) for details.

Author: [bynextex](https://github.com/bynextex) | X: [@kuntekul](https://x.com/kuntekul)
