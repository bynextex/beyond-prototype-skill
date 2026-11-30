# Beyond Prototype

[![Validate Skill](https://github.com/bynextex/beyond-prototype-skill/actions/workflows/ci.yml/badge.svg)](https://github.com/bynextex/beyond-prototype-skill/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-green?style=flat-square)](LICENSE)

Production engineering gates for mobile and app development. Prevents AI-generated prototypes from shipping as finished products by enforcing memory lifecycle cleanup, edge-case coverage, accessibility, design-system consistency, security audits, and UX state completeness.

AI ile üretilmiş prototiplerin ürün olarak gönderilmesini engelleyen mobil ve uygulama geliştirme için üretim mühendisliği kontrol noktaları. Bellek yaşam döngüsü temizliği, uç durum kapsaması, erişilebilirlik, tasarım sistemi tutarlılığı, güvenlik denetimleri ve kullanıcı deneyimi durum bütünlüğünü zorunlu kılar.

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

Choose your tool below.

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

#### 4. Antigravity

**macOS / Linux:**
```bash
git clone --depth 1 https://github.com/bynextex/beyond-prototype-skill.git /tmp/bp-skill && bash /tmp/bp-skill/install.sh && rm -rf /tmp/bp-skill
```

**Windows (PowerShell):**
```powershell
git clone --depth 1 https://github.com/bynextex/beyond-prototype-skill.git "$env:TEMP\bp-skill"; & "$env:TEMP\bp-skill\install.ps1"; Remove-Item -Recurse -Force "$env:TEMP\bp-skill"
```

#### 5. Codex (OpenAI Codex CLI)

**Global skill (`~/.codex/skills`):**
```bash
git clone --depth 1 https://github.com/bynextex/beyond-prototype-skill.git /tmp/bp-skill && bash /tmp/bp-skill/install.sh "$HOME/.codex/skills" && rm -rf /tmp/bp-skill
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

## Türkçe Özet

### Sorun

Yapay zekanın çıkardığı kodlar geliştirici ekranında sorunsuz görünse de gerçek kullanıcı cihazında, yavaş ağlarda veya ekran okuyucularda ilk dakikadan açık verir. Temizlenmeyen dinleyiciler belleği şişirir, çift tıklama koruması olmayan formlar mükerrer kayıt üretir, gizli anahtarlar düz metin depolamada kalır ve internet koptuğunda arayüz kilitlenir. Artık kod satırı yazdırmak kolay; asıl farkı yaratan şey, uygulamayı gerçek dünya koşullarında sağlam tutan mühendislik refleksleri ve tasarım bütünlüğüdür.

### Ne Yapar

AI kodlama ajanınıza (Claude Desktop, Claude Code, Cursor, Antigravity, Codex) 3 fazlı bir üretim kontrol noktası kurar:

1. **Faz 1: UX Durum Matrisi** - Her ekranın Yükleniyor, Boş, Hata, Çevrimdışı ve Başarılı durumlarını UI kodu yazılmadan önce tanımlamasını zorunlu kılar.
2. **Faz 2: Beş Sütun Denetimi** - Bellek yaşam döngüsü, uç durumlar, erişilebilirlik, güvenlik ve mimari hijyeni deterministik olarak kontrol eder.
3. **Faz 3: Doğrulama Döngüsü** - Tip denetleyici, linter, testler ve dahili statik tarayıcıyı çalıştırarak sonucu onaylar.

### Kurulum

#### 1. Claude Desktop (Masaüstü Uygulaması)

**Eklentiler -> Ekle -> Pazar yeri ekle** penceresini açıp şu değeri yapıştırın:

```text
bynextex/beyond-prototype-skill
```

*(Tam URL gerekirse `https://github.com/bynextex/beyond-prototype-skill.git` adresini kullanın.)*

#### 2. Claude Code

```text
/plugin marketplace add bynextex/beyond-prototype-skill
/plugin install beyond-prototype-skill@beyond-prototype
```

#### 3. Cursor

```bash
mkdir -p .cursor/rules && curl -fsSL https://raw.githubusercontent.com/bynextex/beyond-prototype-skill/main/.cursor/rules/beyond-prototype.mdc -o .cursor/rules/beyond-prototype.mdc
```

#### 4. Antigravity

**macOS / Linux:**
```bash
git clone --depth 1 https://github.com/bynextex/beyond-prototype-skill.git /tmp/bp-skill && bash /tmp/bp-skill/install.sh && rm -rf /tmp/bp-skill
```

**Windows (PowerShell):**
```powershell
git clone --depth 1 https://github.com/bynextex/beyond-prototype-skill.git "$env:TEMP\bp-skill"; & "$env:TEMP\bp-skill\install.ps1"; Remove-Item -Recurse -Force "$env:TEMP\bp-skill"
```

#### 5. Codex (OpenAI Codex CLI)

```bash
git clone --depth 1 https://github.com/bynextex/beyond-prototype-skill.git /tmp/bp-skill && bash /tmp/bp-skill/install.sh "$HOME/.codex/skills" && rm -rf /tmp/bp-skill
```

### Statik Denetim Tarayıcısı

```bash
python scripts/audit_prototype.py ./benim-uygulamam
```

Tespit eder: Sabit kodlanmış gizli anahtarlar, boş catch blokları, sihirli renk değerleri, temizlenmemiş dinleyiciler ve eksik erişilebilirlik nitelikleri.

## Structure / Proje Yapısı

```text
beyond-prototype-skill/
├── .claude-plugin/
│   └── marketplace.json      # Marketplace manifest (points to ./plugin)
├── plugin/                   # Clean directory-compliant Claude plugin root
│   ├── .claude-plugin/
│   │   ├── plugin.json
│   │   └── icon.png          # 512x512 square PNG icon
│   ├── skills/beyond-prototype/
│   │   ├── SKILL.md
│   │   └── references/
│   ├── LICENSE
│   └── README.md
├── .cursor/rules/            # Cursor alwaysApply rule (.mdc)
├── .github/workflows/ci.yml  # GitHub Actions CI
├── scripts/                  # Audit scanner and repo validator
├── tests/                    # Unit tests
├── AGENTS.md / CLAUDE.md     # Root instruction files
├── install.sh / install.ps1  # Cross-platform installers
├── LICENSE
└── README.md
```

## License / Lisans

MIT License. See [LICENSE](LICENSE) for details.

Author: [bynextex](https://github.com/bynextex) | X: [@kuntekul](https://x.com/kuntekul)
