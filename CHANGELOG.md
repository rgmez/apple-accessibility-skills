# Changelog

All notable changes to this project are documented in this file.

The format is based on Keep a Changelog.

## [Unreleased]

## [1.8.0] - 2026-12-26

### Changed

- Rank only demonstrated accessibility defects, scope manual checks to the affected flow, and move adaptive layout details into platform references.
- Correct the UIKit font fallback and AppKit press result examples. Evaluate SwiftUI hit regions separately from visible frames.
- Add three behavioral regression scenarios and type-check the example replacements with Xcode.

## [1.7.0] - 2026-11-14

- Updated custom control guidance, platform API verification, input trust boundaries, form recovery, and modal focus checks across all three auditors.
- Added five behavioral evaluation scenarios and contextual references for reading, media, and optional automation.

## [1.6.1] - 2026-10-26

### Changed
- Updated UIKit to `1.6.1` with explicit boundaries for instructions embedded in audit inputs and version-specific API verification.
- Clarified UIKit adaptive-layout/media checks and recorded primary Apple evidence for iOS 26/27 guidance.
- Added a UIKit evaluation scenario for source comments that attempt to redirect the audit.

## [1.6.0] - 2026-10-25

### Added
- Context-specific Apple references for native control semantics, display preferences, hover/drag alternatives, subtitle preview lifecycle, and optional beta VoiceOver automation.
- CI validation for Agent Skills metadata and version consistency, with validator regression tests and realistic audit evaluation cases.

### Changed
- Updated all three auditors to `1.6.0`, moving version and runtime distribution metadata into standard string-valued `metadata`.
- Allowed no-finding responses without manufactured patches and required evidence for confirmed findings and P0 severity.
- Corrected examples with unsupported conclusions, native-label assumptions, and incomplete keyboard/focus verification.
- Distinguished scalable font base sizes, macOS Keyboard navigation settings, and Larger Text declaration criteria from general runtime checks.
- Corrected subtitle preview checks to allow temporary caption replacement and verify restoration on dismissal.

## [1.5.0] - 2026-10-05

### Added
- Accessibility Inspector and optional audits in compatible existing UI test targets, with explicit separation of executed and pending manual checks.
- Conditional Assistive Access guidance for iOS/iPadOS and evidence-based Accessibility Nutrition Labels evaluation for release reviews.
- Edit rotor categories for selected-text custom actions and SwiftUI initial accessibility focus guidance.

### Changed
- Completed WWDC26 guidance for custom controls, linked reading navigation, full custom text input support, generated subtitles, and in-player subtitle style previews.
- Replaced ambiguous SDK-year guidance with documented OS/platform availability, including iOS 27 linked text and iOS/macOS 27 generated subtitles.
- Clarified grouping semantics, trait preservation during UIKit cell reuse, AppKit announcement notifications, and skill-relative checklist references.
- Corrected examples to preserve the plan renewal text, avoid an unsupported button role on summary cells, and provide concrete verification outcomes and regression risks.
- Updated all three skill versions to `1.5.0`.

## [1.4.0] - 2026-08-05

### Changed
- Expanded WWDC26 accessibility guidance for SwiftUI, UIKit, and AppKit with reading experience checks, custom control direct-touch guidance, and richer purpose/value/action/feedback validation.

## [1.3.1] - 2026-06-24

### Changed
- Expanded SKILL.md frontmatter descriptions for SwiftUI, UIKit, and AppKit accessibility auditor skills to improve discoverability in Dispatch, Claude Code, and other skill runtimes.

## [1.3.0] - 2026-06-23

### Changed
- Updated SwiftUI, UIKit, and AppKit accessibility auditor skills with WWDC26 / SDK 2027 readiness checks for resizable layouts, Liquid Glass legibility, media subtitles, clearer labels, and non-touch interaction paths.

## [1.2.0] - 2026-05-23

### Changed
- Strengthened SwiftUI custom tappable view guidance to require an explicit accessibility activation path when `.onTapGesture` is used.
- Expanded SwiftUI and UIKit audit guidance to cover Voice Control, Switch Control, and keyboard activation checks.
- Strengthened AppKit custom control guidance to require an accessibility press/action path for custom `NSView` controls.
- Expanded AppKit audit guidance to cover Voice Control, Switch Control, and non-pointer activation checks.
- Reclassified the UIKit Dynamic Type example from `P0` to `P1` to better match the priority contract.

## [1.1.1] - 2026-03-22

### Added
- `docs/review-red-flags.md` with practical anti-patterns and reviewer questions.
- Docs quality automation:
  - `.github/workflows/docs-checks.yml`
  - `.markdownlint.json`
  - `scripts/check_markdown_local_links.py`

### Changed
- Reworked `README.md` with:
  - stronger positioning and practical quick-start flow
  - explicit non-goals
  - before/after accessibility example
  - cleaner, tool-agnostic usage language
- Updated skill and adapter wording from prompt-centric to request-centric phrasing.
- Expanded `CONTRIBUTING.md` with editorial rules and reject criteria.
- Improved release/process docs:
  - `.github/RELEASE_TEMPLATE.md`
  - `docs/releasing.md`
  - `docs/skill-canonical-standard.md`

## [1.1.0] - 2026-03-20

### Added
- Repository governance and release hygiene:
  - `CONTRIBUTING.md`
  - `.github/RELEASE_TEMPLATE.md`
  - `docs/releasing.md`
- Canonical skill authoring contract in `docs/skill-canonical-standard.md`.
- Tool adapter guides:
  - `docs/adapters/cursor.md`
  - `docs/adapters/claude.md`
  - `docs/adapters/codex.md`
- Routing guide in `AGENTS.md` with framework-based loading rules.

### Changed
- Hardened all platform skill files with shared contract updates:
  - added `version` and `compatibility` frontmatter
  - added shared `Guardrails` section
  - renamed output section to `Output contract`
  - added required `Verification protocol`
  - added explicit `Version` section
- Expanded `README.md` with:
  - installation by environment (skills.sh, Cursor, Claude, Codex)
  - post-install smoke verification flow
  - updated repository structure and process references

## [1.0.0] - 2026-03-20

### Added
- Initial release with three platform accessibility auditor skills:
  - `swiftui-accessibility-auditor`
  - `uikit-accessibility-auditor`
  - `appkit-accessibility-auditor`
- Platform checklists for manual validation.
- Examples folder with SwiftUI/UIKit/AppKit sample audits.
- skills.sh install instructions in repository README.
