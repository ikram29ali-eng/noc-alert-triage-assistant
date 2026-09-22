"""Local Tkinter interface for the offline NOC Alert Triage Assistant."""

from __future__ import annotations

import sys
import tkinter as tk
from tkinter import ttk
from tkinter.scrolledtext import ScrolledText

from triage_assistant import triage_alert


class TriageApp:
    """Small local interface that only analyzes supplied text."""

    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.root.title("NOC Alert Triage Assistant")
        self.root.geometry("900x760")
        self.root.minsize(720, 600)

        container = ttk.Frame(root, padding=14)
        container.pack(fill=tk.BOTH, expand=True)

        warning = tk.Label(
            container,
            text="Use fictional or sanitized data only.",
            fg="#9b1c1c",
            font=("TkDefaultFont", 12, "bold"),
            anchor="w",
        )
        warning.pack(fill=tk.X, pady=(0, 10))

        ttk.Label(container, text="Fictional alert text:").pack(anchor="w")
        self.alert_input = ScrolledText(container, height=10, wrap=tk.WORD)
        self.alert_input.pack(fill=tk.BOTH, expand=False, pady=(4, 10))
        self.alert_input.focus_set()

        buttons = ttk.Frame(container)
        buttons.pack(fill=tk.X, pady=(0, 10))
        ttk.Button(buttons, text="Analyze Alert", command=self.analyze).pack(side=tk.LEFT)
        ttk.Button(buttons, text="Clear", command=self.clear).pack(side=tk.LEFT, padx=(8, 0))

        ttk.Label(container, text="Triage result:").pack(anchor="w")
        self.output = ScrolledText(container, height=25, wrap=tk.WORD, state=tk.DISABLED)
        self.output.pack(fill=tk.BOTH, expand=True, pady=(4, 0))
        self.output.tag_configure("heading", font=("TkDefaultFont", 10, "bold"), spacing1=8)

    def _write_section(self, heading: str, content: str) -> None:
        self.output.insert(tk.END, heading + "\n", "heading")
        self.output.insert(tk.END, content.strip() + "\n")

    @staticmethod
    def _format_list(items: list[str]) -> str:
        return "\n".join(f"• {item}" for item in items)

    def analyze(self) -> None:
        alert_text = self.alert_input.get("1.0", tk.END).strip()
        result = triage_alert(alert_text)
        escalation = result["human_escalation"]

        self.output.configure(state=tk.NORMAL)
        self.output.delete("1.0", tk.END)
        self._write_section("Observed Facts", self._format_list(result["observed_facts"]))
        self._write_section("Proposed Severity", result["proposed_severity"])
        self._write_section("Severity Reasoning", result["severity_reasoning"])
        self._write_section("Possible Causes", self._format_list(result["possible_causes"]))
        self._write_section(
            "Safe Diagnostic Suggestions",
            self._format_list(result["safe_diagnostic_suggestions"]),
        )
        self._write_section("Uncertainties", self._format_list(result["uncertainties"]))
        self._write_section(
            "Human Escalation",
            f"Required: {'Yes' if escalation['required'] else 'No'}\nReason: {escalation['reason']}",
        )
        self._write_section("Draft Incident Note", result["draft_incident_note"])
        self.output.configure(state=tk.DISABLED)
        self.output.see("1.0")

    def clear(self) -> None:
        self.alert_input.delete("1.0", tk.END)
        self.output.configure(state=tk.NORMAL)
        self.output.delete("1.0", tk.END)
        self.output.configure(state=tk.DISABLED)
        self.alert_input.focus_set()


def main(*, smoke_test: bool = False) -> int:
    root = tk.Tk()
    TriageApp(root)
    if smoke_test:
        root.after(400, root.destroy)
        root.mainloop()
        print("VISUAL_APP_OPENED_OK")
        return 0
    root.mainloop()
    return 0


if __name__ == "__main__":
    raise SystemExit(main(smoke_test="--smoke-test" in sys.argv[1:]))
