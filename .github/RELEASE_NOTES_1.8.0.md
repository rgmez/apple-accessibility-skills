# Apple Accessibility Skills 1.8.0

## Summary

- Rank confirmed defects by demonstrated impact and keep unresolved risks and optional suggestions separate.
- Check effective touch targets, scale custom fonts once and report AppKit activation accurately when a callback is unavailable.
- Load adaptive layout checks on demand and limit verification steps to the affected flow.

## Compatibility and validation

The three package names and installation commands are unchanged. Xcode is required for the repository’s Swift example checks only. The new cases cover missing fonts, disconnected actions and unmeasured touch targets.

Local checks included VoiceOver interaction on macOS, automated bidirectional VoiceOver navigation on iOS 27 Simulator and Dynamic Type on iOS 18.6 Simulator. On an iPhone 13 with iOS 27.2, both automated VoiceOver tests passed. They covered speech and navigation across seven elements in both directions and single activation of each focused button by double-tap. See the [scope and evidence](https://github.com/rgmez/apple-accessibility-skills/blob/v1.8.0/docs/audit/evidence/1.8.0.md).
