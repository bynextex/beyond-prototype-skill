# Security Audit Reference

Concrete checks to run before any app reaches production.

## Secret Management

| Platform | WRONG | RIGHT |
|:---------|:------|:------|
| React Native | Hardcoded in source: `const API_KEY = "sk-..."` | Use `react-native-config` or Expo SecureStore; load from `.env` excluded in `.gitignore`. |
| iOS | Stored in `UserDefaults` | Store in Keychain via `Security` framework or a wrapper like KeychainAccess. |
| Android | Stored in `SharedPreferences` | Store in EncryptedSharedPreferences or Android Keystore. |
| Flutter | Hardcoded in Dart files | Use `flutter_secure_storage` backed by Keychain/Keystore. |

**Scan command:**
```bash
grep -rn --include="*.{ts,tsx,js,jsx,swift,kt,dart,py}" \
  -E "(sk-|api_key|secret|password|token)\s*[:=]" .
```

## Deep Link / URI Scheme Validation

- Validate every parameter extracted from a deep link URL before using
  it for navigation, API calls, or database queries.
- Reject unexpected schemes, hosts, and path components.
- Never construct SQL, shell commands, or file paths from unvalidated
  deep link parameters.

```swift
// WRONG: blindly trusting deep link input
func handle(url: URL) {
    let userId = url.pathComponents[1]
    fetchUser(id: userId) // SQL injection risk if userId is unsanitized
}

// RIGHT: validate before use
func handle(url: URL) {
    guard let userId = url.pathComponents.dropFirst().first,
          userId.allSatisfy(\.isNumber),
          userId.count <= 20 else { return }
    fetchUser(id: userId)
}
```

## PII Log Redaction

Before shipping, audit every `print`, `console.log`, `Log.d`, and
`debugPrint` statement:

- [ ] No email addresses in logs.
- [ ] No phone numbers in logs.
- [ ] No auth tokens, session IDs, or refresh tokens in logs.
- [ ] No full names or physical addresses in logs.
- [ ] Crash reporting SDKs (Sentry, Crashlytics) have PII scrubbing
      enabled in their configuration.

## Network Security

- Use HTTPS for every endpoint. No exceptions.
- For sensitive endpoints (banking, health data), consider TLS
  certificate pinning with backup pins to avoid lockout.
- Set reasonable request timeouts (10-30 seconds) so the app does not
  hang indefinitely on unresponsive servers.
- Validate TLS certificates. Never disable certificate validation in
  production builds, even for testing convenience.

## Dependency Auditing

Run dependency vulnerability scans before every release:

```bash
# JavaScript / React Native
npm audit --audit-level=high

# iOS
# Review advisories on Swift Package Index or CocoaPods changelogs

# Android
./gradlew dependencyCheckAnalyze

# Flutter
dart pub outdated
```

Remove unused dependencies. Each dependency is an attack surface.
