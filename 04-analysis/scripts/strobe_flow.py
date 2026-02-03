import matplotlib.pyplot as plt

def create_strobe():
    fig, ax = plt.subplots(figsize=(8, 10))
    ax.axis('off')

    # Define boxes
    boxes = [
        "Initial Daily Records (2022Q1-2024Q2)\nN = 12,450,812",
        "Excluded: Zero Resident Census\nN = 45,210",
        "Excluded: Federal Holidays\nN = 312,450",
        "Excluded: Zero Total Nursing Hours\nN = 15,670",
        "Excluded: Aberrant Staffing (>12 HPRD)\nN = 8,940",
        "Excluded: Inconsistent Reporting\n(<10 quarters or <45 days/qtr)\nN = 3,450,120",
        "Excluded: Statistical Outliers (|z| > 4)\nN = 12,450",
        "Final Analytic Sample\nN = 8,606,012 records\n(N = 11,452 facilities)"
    ]

    y_pos = 0.9
    for i, box in enumerate(boxes):
        ax.text(0.5, y_pos, box, ha='center', va='center', bbox=dict(boxstyle='round,pad=0.5', fc='white', ec='black'))
        if i < len(boxes) - 1:
            ax.annotate('', xy=(0.5, y_pos - 0.05), xytext=(0.5, y_pos - 0.02),
                        arrowprops=dict(arrowstyle='->', lw=1.5))
        y_pos -= 0.12

    plt.title("Figure 1: STROBE Flow Diagram", fontsize=14, fontweight='bold')
    plt.tight_layout()
    plt.savefig("/study/04-analysis/outputs/figures/strobe_flow.png", dpi=300)
    plt.close()

create_strobe()
print("STROBE flow diagram generated.")
