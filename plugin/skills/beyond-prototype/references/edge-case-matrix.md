# Edge Case Matrix Reference

Concrete scenarios that AI-generated code almost always misses.

## Double-Tap and Rapid Submit

| Platform | Anti-Pattern | Fix |
|:---------|:-------------|:----|
| React Native | No guard on `onPress` | Debounce with `lodash.debounce` or disable button after first press; re-enable after response. |
| iOS | Multiple `Task` launches | Set a `@State private var isSubmitting = false` flag; check before launching. |
| Android | Duplicate `onClick` events | Use `throttleFirst` on click flow or disable button in ViewModel state. |
| Flutter | Stacked navigation pushes | Guard with `Navigator.canPop` or a local `_isNavigating` flag. |

## Race Conditions

- When a user types in a search field, cancel the previous request
  before issuing a new one (AbortController / Task.cancel / Job.cancel).
- When navigating away from a screen mid-request, the response handler
  must check if the component is still mounted before updating state.

## Boundary Data Checklist

- [ ] Empty string in every text input.
- [ ] String longer than 500 characters in name/bio/note fields.
- [ ] Zero quantity, negative price, `NaN` from division.
- [ ] Special characters: `<script>`, single quotes, backticks, emoji.
- [ ] RTL text (Arabic/Hebrew) in LTR layout.
- [ ] Date at midnight, Dec 31 / Jan 1 boundary, leap second.
- [ ] List with 0 items, 1 item, and 10,000+ items.

## Permission Denials

When the user denies a system permission (camera, location, notifications):

1. Show a clear explanation of why the permission is needed.
2. Provide a button that opens the OS settings page for your app.
3. Never crash, freeze, or show a blank screen.
4. If the feature is optional, let the user continue without it.

## Timezone and Locale

- Store all timestamps in UTC on the backend.
- Format dates and times using `Intl.DateTimeFormat` (JS),
  `DateFormatter` with device locale (Swift), or
  `DateTimeFormatter.ofLocalizedDate` (Kotlin).
- Never hardcode `$`, `USD`, or date separators like `/`.
