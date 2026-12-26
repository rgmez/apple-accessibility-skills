#!/usr/bin/env python3
"""Type-check the suggested Swift replacements using the local Xcode SDKs."""
import platform
import re
import subprocess
from pathlib import Path

EXAMPLES = Path(__file__).resolve().parents[1] / "examples"


def replacement(framework: str, number: int) -> str:
    source = (EXAMPLES / f"{framework}.md").read_text()
    sections = re.split(r"^## Example (\d+) .*$", source, flags=re.M)
    example = dict(zip(sections[1::2], sections[2::2]))[str(number)]
    answer = example.split("### Expected output", 1)[1]
    matches = re.findall(r"^```(diff|swift)\n(.*?)^```$", answer, re.M | re.S)
    if len(matches) != 1:
        raise ValueError(f"Expected one replacement in {framework} example {number}")
    language, code = matches[0]
    if language == "swift":
        return code
    lines = code.splitlines()
    if any(line and line[0] not in " +-" for line in lines):
        raise ValueError(f"Unexpected diff line in {framework} example {number}")
    return "\n".join(line[1:] for line in lines if not line.startswith("-"))


def check(sdk: str, target: str, source: str) -> None:
    sdk_path = subprocess.check_output(["xcrun", "--sdk", sdk, "--show-sdk-path"], text=True).strip()
    subprocess.run(
        ["xcrun", "swiftc", "-typecheck", "-sdk", sdk_path, "-target",
         f"{platform.machine()}-apple-{target}", "-"],
        input=source, text=True, check=True,
    )
    print(f"Swift examples type-checked for {target}")


if __name__ == "__main__":
    swiftui = """
import SwiftUI
struct Sample: View {
    func save() {}
    func openPlanDetails() {}
    var body: some View {
""" + "\n".join(replacement("swiftui", n) for n in (1, 2, 3)) + "\n}\n}\n"
    appkit = """
import AppKit
class Settings: NSViewController {
    @objc func openSettings() {}
    func configure() {
""" + replacement("appkit", 1) + "\n_ = button\n}\n}\n" + replacement("appkit", 2)
    uikit = """
import UIKit
class Share: UIViewController {
    @objc func share() {}
    func configure() {
""" + replacement("uikit", 1) + """
    }
}
class Invoice: UITableViewCell {
    let titleLabel = UILabel(), subtitleLabel = UILabel(), amountLabel = UILabel()
    func configure() {
""" + "\n".join(replacement("uikit", n) for n in (2, 3)) + "\n}\n}\n"
    check("macosx", "macos14.0", swiftui + appkit)
    check("iphonesimulator", "ios17.0-simulator", swiftui + uikit)
