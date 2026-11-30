---
name: beyond-prototype
description: >-
  Production engineering gates for mobile and app development.
  Enforces memory lifecycle cleanup, edge-case coverage, accessibility,
  design-system consistency, security audits, and UX state completeness
  before any feature ships. Use when building, reviewing, or refactoring
  any mobile app, web app, or UI-heavy project to prevent vibe-coded
  prototypes from reaching production.
---

# Beyond Prototype

Stop shipping prototypes disguised as products. This skill enforces three
engineering gates before any mobile or app feature is marked complete.

## Phase 1: UX State Matrix

Before writing any UI component or async flow, explicitly define all five
visual states. Do not code a screen that only handles the success path.

| State | Requirement |
|:------|:------------|
| **Loading** | Skeleton shimmer or spinner with a deterministic timeout fallback. Never show a blank screen while data loads. |
| **Empty** | Actionable empty state with a clear CTA (not just "No data"). Tell the user what to do next. |
| **Error** | User-safe message with a retry action. Never expose raw stack traces, HTTP codes, or technical jargon to end users. |
| **Offline / Stale** | Show cached or last-known data with a visible staleness indicator. Degrade gracefully when connectivity drops. |
| **Success** | The intended happy-path rendering with real-world data lengths and edge values verified. |

**Design system check:** Every color, spacing value, corner radius, and
font size must come from shared design tokens or theme constants. If you
are typing a raw hex color (`#3B82F6`), a magic number (`padding: 17px`),
or an ad-hoc font size, stop and extract it into the design system first.

## Phase 2: Five-Pillar Production Audit

After the feature works on the happy path, run through each pillar. Skip
none of them.

### Pillar 1: Memory and Lifecycle

- Clean up every timer, event listener, subscription, and stream when
  the component unmounts or the screen disappears.
- Never accumulate unbounded in-memory lists (paginate or window them).
- Handle app background/foreground transitions: pause expensive work on
  background, resume on foreground, release caches under memory pressure.
- Watch for retain cycles (Swift closures capturing `self`, Android
  `Activity` references in long-lived callbacks).

> Reference: [memory-lifecycle.md](references/memory-lifecycle.md)

### Pillar 2: Edge Cases

- **Double-tap / rapid submit**: Debounce or disable the button after
  the first tap. Ensure backend mutations are idempotent.
- **Race conditions**: Cancel stale network requests when the user
  navigates away or triggers a new request.
- **Boundary data**: Test with empty strings, 0 and negative numbers,
  extremely long text (500+ chars), special characters, and RTL content.
- **Permissions**: Handle denied camera, location, notification, and
  storage permissions with a clear settings redirect.
- **Timezone and locale**: Format all dates and currencies using the
  device locale. Never hardcode date formats or currency symbols.

> Reference: [edge-case-matrix.md](references/edge-case-matrix.md)

### Pillar 3: Accessibility and UX Craft

- Minimum touch target: 44x44pt (iOS) / 48x48dp (Android).
- Every interactive element needs a semantic label for screen readers.
- Verify screen reader navigation order matches visual reading order.
- Color contrast must pass WCAG AA (4.5:1 for body text, 3:1 for large
  text and UI components).
- Support Dynamic Type (iOS) / font scale (Android) without layout
  breakage or text truncation.

> Reference: [a11y-ux-design.md](references/a11y-ux-design.md)

### Pillar 4: Security and Privacy

- Zero hardcoded API keys, tokens, or secrets anywhere in the codebase.
- Store sensitive tokens in Keychain (iOS), Keystore (Android), or
  encrypted secure storage. Never use plain UserDefaults,
  SharedPreferences, or AsyncStorage for auth tokens.
- Validate and sanitize all deep-link / URI scheme inputs before routing.
- Redact PII (emails, phone numbers, auth tokens) from all log output.
- Pin TLS certificates for sensitive API endpoints where feasible.

> Reference: [security-audit.md](references/security-audit.md)

### Pillar 5: Architecture Hygiene

- Keep business logic out of view/component files. Extract it into
  services, repositories, or use-case layers.
- No silent `catch {}` or `catch (_) {}` blocks. Log the error context
  or propagate it to an error boundary.
- Wrap major UI sections in error boundaries so a single component crash
  does not take down the entire screen.

## Phase 3: Verification Loop

Before reporting any feature complete, run all four checks in order:

```
1. Project typechecker (tsc / swiftc / kotlinc / dart analyze)
2. Linter (eslint / swiftlint / ktlint / dart fix)
3. Unit and widget tests
4. python scripts/audit_prototype.py <project_root>
```

If any check fails, fix the root cause. Do not suppress warnings or skip
failing tests to meet a deadline.
