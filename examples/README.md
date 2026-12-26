# Examples

Pick the examples file you need:

- SwiftUI: `swiftui.md`
- UIKit: `uikit.md`
- AppKit: `appkit.md`

These are small, realistic snippets showing:
- the input UI code
- an example prompt
- how to separate confirmed P0/P1/P2 findings from pending checks, with patches only where justified

For repeatable reasoning checks, use [the auditor evaluation cases](audit-evaluation.md). These assess recommendations, not runtime accessibility.

## Check the suggested code

On macOS with Xcode and the iOS Simulator SDK, run `python3 scripts/check_swift_examples.py` from the repository root. It type-checks eight replacement snippets in small host views. The AppKit table example contains prose only. Compilation cannot establish interaction behavior or accessibility support.
