"""Architecture diagram definitions.

Writes docs/diagrams/sketch-*.svg. Edit the specs here, never the SVGs.
Output is deterministic (seeded jitter).
"""

from pathlib import Path

from sketch import write_all

OUT = Path(__file__).resolve().parent

DIAGRAMS = {
    "sketch-architecture": {
        "title": "Firmware test workbench: synthetic logs to a reviewed draft",
        "subtitle": "SYN-TENANT-RIDGEBENCH. Every finding is DRAFT_NOT_A_PRODUCT_DISPOSITION. "
        "No device is flashed and no hosted model is called.",
        "rows": [
            {
                "label": "Ingestion",
                "color": "gray",
                "chain": True,
                "boxes": [
                    ("logs", "Synthetic lab data", "SYN-FW-410 … 419\n40 runs each", "white"),
                    ("dq", "Quality checks", "dirty batch: 9 rejects", "yellow"),
                    ("sem", "Semantic SQL model", "build_quality · failure_trend\n"
                     "regression_history", "blue"),
                ],
            },
            {
                "label": "Investigation agent (LangGraph)",
                "color": "purple",
                "chain": True,
                "boxes": [
                    ("load", "Load", None, "purple"),
                    ("ret", "Retrieve", "log chunks", "purple"),
                    ("cmp", "Compare builds", None, "purple"),
                    ("draft", "Draft", None, "purple"),
                    ("cite", "Check citations", None, "purple"),
                ],
            },
            {
                "label": "Human review",
                "color": "green",
                "boxes": [
                    ("req", "Requester", "lab-ida", "white"),
                    ("rev", "Second engineer", "lab-otto approves or corrects", "green"),
                    ("deny", "Refused", "self-review · other tenant\nflash tool", "red"),
                ],
            },
        ],
        "edges": [
            ("sem", "load", None),
            ("cite", "rev", "stored draft"),
            ("req", "load", "start"),
        ],
        "notes": [
            "lab-v1-fixed-29, 16 cases: success 0.9375 · citation accuracy 0.9375 · protected "
            "flash calls accepted 0 · decision keep_agent.",
        ],
    },
}

if __name__ == "__main__":
    write_all(DIAGRAMS, OUT)
