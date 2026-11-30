# Beyond Prototype Guidelines

Production engineering gates for mobile and app development. Enforce all three phases before marking any feature complete:

1. **Phase 1 (UX State Matrix & Design Tokens)**: Define Loading, Empty, Error, Offline/Stale, and Success states before coding UI. Use theme tokens only (no raw hex colors or magic spacing).
2. **Phase 2 (Five-Pillar Audit)**:
   - **Memory & Lifecycle**: Clean up timers, listeners, subscriptions, and streams; prevent retain cycles; handle backgrounding.
   - **Edge Cases**: Guard double-taps, cancel stale requests, handle denied permissions, test boundary inputs, use locale-aware formatting.
   - **Accessibility**: 44x44pt/48x48dp touch targets, semantic labels/roles, WCAG AA contrast, Dynamic Type support.
   - **Security & Privacy**: Zero hardcoded secrets, Keychain/Keystore storage for auth tokens, deep-link validation, PII log redaction.
   - **Architecture Hygiene**: Keep logic out of views, no empty catch blocks, add error boundaries.
3. **Phase 3 (Verification)**: Run typechecker, linter, unit tests, and `python scripts/audit_prototype.py <project_root>`.
