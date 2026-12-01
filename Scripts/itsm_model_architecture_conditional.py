"""Render the manuscript's conceptual dependencies, without numerical results."""

from pathlib import Path
import hashlib

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch


def main():
    root = Path(__file__).resolve().parents[1]
    target = root / "Assets/Figures/itsm_model_architecture_conditional_v1.pdf"
    plt.rcParams.update({"font.family": "DejaVu Sans", "pdf.fonttype": 42})
    fig, ax = plt.subplots(figsize=(10, 4.9))
    fig.patch.set_facecolor("white")
    ax.set(xlim=(0, 10), ylim=(0, 4.9))
    ax.axis("off")

    def box(x, y, w, h, title, body, face, edge):
        ax.add_patch(FancyBboxPatch(
            (x, y), w, h, boxstyle="round,pad=0.06,rounding_size=0.08",
            linewidth=1.1, edgecolor=edge, facecolor=face,
        ))
        ax.text(x+w/2, y+h-0.19, title, ha="center", va="top",
                fontsize=10.8, weight="bold", color="#182c3d")
        ax.text(x+w/2, y+h/2-0.12, body, ha="center", va="center",
                fontsize=9.4, linespacing=1.4, color="#263746")

    def arrow(start, end):
        ax.annotate("", xy=end, xytext=start,
                    arrowprops={"arrowstyle": "-|>", "color": "#70828f", "lw": 1.25})

    ax.text(5, 4.77, "Proposed ITSM architecture and the route to observables",
            ha="center", fontsize=13.5, weight="bold", color="#182c3d")
    box(0.17, 3.33, 3.0, 1.05, "Condensate",
        "Finite density and local excitations\nState and interactions to be specified",
        "#edf6f5", "#4b8d87")
    box(3.50, 3.33, 3.0, 1.05, "Compact geometry",
        "Periodic spatial identifications\nWinding and scale matching: postulates",
        "#edf6f5", "#4b8d87")
    box(6.83, 3.33, 3.0, 1.05, "Matter and reservoir",
        "Source response and subsystem exchange\nComplete-system conservation required",
        "#edf6f5", "#4b8d87")
    for x in (1.67, 5, 8.33):
        arrow((x, 3.29), (5, 2.94))
    box(2.12, 1.84, 5.76, 1.02, "Required physical bridge",
        "One normalized action, matter coupling and admissible domain\nBackground, perturbations and metric response",
        "#f1f3f6", "#7c8795")
    arrow((5, 1.80), (5, 1.46))
    box(1.08, 0.36, 7.84, 1.02, "Observable tests",
        "Galaxy dynamics  |  Expansion and growth  |  Lensing and clusters\nEarly assembly  |  Pulsar timing",
        "#f7f2e8", "#b0955e")
    ax.text(5, 0.05,
            "R4C1 supplies scoped mathematical controls; the complete physical bridge remains open.",
            ha="center", va="bottom", fontsize=9.4, color="#526674")
    fig.subplots_adjust(left=0.01, right=0.99, bottom=0.025, top=0.99)
    fig.savefig(target, metadata={
        "Title": "Proposed ITSM architecture and the route to observables",
        "Author": "Brendon Boyd",
        "Subject": "Conceptual dependencies; no fitted or simulated results",
        "CreationDate": None,
        "ModDate": None,
    })
    plt.close(fig)
    digest = hashlib.sha256(target.read_bytes()).hexdigest()
    target.with_suffix(".pdf.sha256").write_text(
        digest + "  " + target.name + "\n", encoding="ascii")
    script = Path(__file__).resolve()
    script.with_suffix(".py.sha256").write_text(
        hashlib.sha256(script.read_bytes()).hexdigest() + "  " + script.name + "\n",
        encoding="ascii")
    print(target)
    print(digest)


if __name__ == "__main__":
    main()
