"""Plotting functions for common analytical instrument datasets."""
import matplotlib.pyplot as plt


def plot_spectrum(x, y, xlabel, ylabel, title, output_path=None):
    """Plot a spectrum and optionally save it to a file."""
    fig, ax = plt.subplots(figsize=(8, 5))
    ax.plot(x, y, linewidth=1.5)
    ax.set_xlabel(xlabel)
    ax.set_ylabel(ylabel)
    ax.set_title(title)
    ax.grid(alpha=0.25)
    fig.tight_layout()
    if output_path:
        fig.savefig(output_path, dpi=300, bbox_inches="tight")
    return fig, ax
