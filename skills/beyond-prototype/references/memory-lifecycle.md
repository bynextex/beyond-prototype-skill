# Memory and Lifecycle Reference

Platform-specific guidance for the Memory and Lifecycle pillar.

## React Native / Expo

```javascript
// WRONG: listener leaks on unmount
useEffect(() => {
  const sub = AppState.addEventListener('change', handler);
  // missing cleanup
}, []);

// RIGHT: cleanup on unmount
useEffect(() => {
  const sub = AppState.addEventListener('change', handler);
  return () => sub.remove();
}, []);
```

- Cancel `AbortController` signals in every `fetch` cleanup.
- Use `useMemo` / `useCallback` to prevent unnecessary re-renders of
  heavy list items. Never create new object/array references inside
  render without memoization.
- For FlatList: set `windowSize`, `maxToRenderPerBatch`, and
  `removeClippedSubviews` to avoid holding thousands of off-screen
  views in memory.

## iOS (Swift / SwiftUI)

- Use `[weak self]` in escaping closures to break retain cycles.
- Invalidate `Timer` instances in `onDisappear` or `deinit`.
- Respond to `UIApplication.didReceiveMemoryWarningNotification` by
  purging image caches and non-essential data.
- Cancel `Task` handles in `onDisappear` using structured concurrency.

## Android (Kotlin / Compose)

- Collect flows in `Lifecycle.repeatOnLifecycle(Lifecycle.State.STARTED)`
  so collection stops when the UI is not visible.
- Cancel coroutine scopes tied to `viewModelScope` automatically;
  do not launch long-running work in `GlobalScope`.
- Release `MediaPlayer`, `Camera`, and sensor listeners in
  `onStop()` or `DisposableEffect`.
- Use `rememberSaveable` for state that must survive configuration
  changes (rotation, dark mode toggle).

## Flutter

- Cancel `StreamSubscription` instances in `dispose()`.
- Use `AutomaticKeepAliveClientMixin` only when explicitly needed;
  default to letting pages rebuild on revisit.
- Call `controller.dispose()` for every `TextEditingController`,
  `AnimationController`, and `ScrollController`.
