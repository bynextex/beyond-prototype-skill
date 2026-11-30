# Accessibility and UX Design Reference

Concrete rules to pass a11y audits and deliver polished UX craft.

## Touch Targets

| Platform | Minimum Size | Notes |
|:---------|:-------------|:------|
| iOS (HIG) | 44x44 pt | Applies to buttons, icons, and interactive list rows. |
| Android (Material) | 48x48 dp | Padding counts toward the target; the visual icon can be smaller. |
| Web (WCAG 2.5.8) | 24x24 CSS px minimum, 44x44 recommended | Interactive targets should not overlap. |

If a visual element is smaller than the minimum, expand its tappable
area with transparent padding rather than making the icon larger.

## Screen Reader Essentials

1. **Labels**: Every `Image`, `Icon`, and `IconButton` needs a text
   label (`accessibilityLabel` / `contentDescription` / `aria-label`).
   Decorative images get `accessibilityElementsHidden` / `importantForAccessibility="no"`.
2. **Roles**: Use `Button`, `Link`, `Header`, `Tab` roles explicitly.
   Never rely on a bare `<div onClick>` or `Modifier.clickable` without
   a role annotation.
3. **State**: Toggles must announce `selected` / `expanded` /
   `disabled` states to assistive technology.
4. **Order**: Reading order must follow visual top-to-bottom, left-to-right
   (or right-to-left for RTL locales). Test by swiping through the
   screen with VoiceOver / TalkBack enabled.

## Color Contrast (WCAG AA)

- Body text (< 18pt): minimum **4.5:1** contrast ratio.
- Large text (>= 18pt or >= 14pt bold): minimum **3:1**.
- UI components and graphical objects: minimum **3:1**.
- Never convey information through color alone. Add an icon, pattern,
  or text label as a secondary indicator.

Tools: Stark (Figma), Accessibility Inspector (Xcode),
Accessibility Scanner (Android), axe DevTools (web).

## Dynamic Type / Font Scale

- Test your app at the smallest and largest system font sizes.
- Layouts must reflow rather than clip or overlap text.
- Do not cap `maxFontSizeMultiplier` unless absolutely necessary
  (and document why).
- Use relative units (`sp` on Android, Dynamic Type styles on iOS,
  `rem` on web) instead of fixed pixel sizes.

## UX State Completeness

Every async screen should ship with these five states designed and
implemented. A missing state is a bug, not a "nice to have":

```
[ Loading ] -> [ Success ]
           -> [ Empty   ]
           -> [ Error   ] -> [ Retry -> Loading ]
           -> [ Offline ] -> [ Reconnect -> Loading ]
```

For each state, ask:
- Is there a visual design for it?
- Does it have a clear user action (CTA, retry, go-back)?
- Has it been tested with real device conditions (slow 3G, airplane mode)?
