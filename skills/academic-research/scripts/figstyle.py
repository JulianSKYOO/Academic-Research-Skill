"""Shared figure style: ink for text, grey for context, orange for the one thing to see."""
import matplotlib.pyplot as plt
from matplotlib import font_manager
from matplotlib.colors import LinearSegmentedColormap

PAPER = '#FFFFFF'
INK = '#333333'          # text, axes, means
GREY = '#BFBFBF'         # everything that is context
MUTED = '#8C8C8C'        # error bars and grey labels
NAVY = '#1F3A5F'         # second key line, only if unavoidable
ACCENT = '#F28C28'       # the one highlight
ACCENT_TEXT = '#B45F06'  # same hue, dark enough to read at 8 pt

TONES = LinearSegmentedColormap.from_list('tones', [PAPER, ACCENT, ACCENT_TEXT])
SIGNED = LinearSegmentedColormap.from_list('signed', [NAVY, PAPER, ACCENT])  # use with vmin=-1, vmax=1

FONTS = ['Helvetica', 'Helvetica Neue', 'TeX Gyre Heros', 'Nimbus Sans', 'Arial', 'DejaVu Sans']


def use_style(size=8):
    installed = set(font_manager.get_font_names())
    font = next(f for f in FONTS if f in installed)
    plt.rcParams.update({
        'font.family': font, 'font.size': size, 'axes.titlesize': size, 'axes.titlelocation': 'left',
        'text.color': INK, 'axes.labelcolor': INK, 'axes.edgecolor': INK, 'xtick.color': INK, 'ytick.color': INK,
        'axes.spines.top': False, 'axes.spines.right': False, 'axes.linewidth': 0.6,
        'xtick.major.width': 0.6, 'ytick.major.width': 0.6, 'xtick.major.size': 3, 'ytick.major.size': 3,
        'mathtext.fontset': 'custom', **{f'mathtext.{k}': font for k in ['rm', 'it', 'bf', 'cal']},
        'figure.facecolor': PAPER, 'figure.dpi': 160, 'figure.constrained_layout.use': True,
    })


def error_bars(ax, x, mean, spread, highlight=False):
    """Dotted grey by default. Set highlight=True only when the uncertainty is the point."""
    _, _, bars = ax.errorbar(x, mean, spread, fmt='none', ecolor=ACCENT if highlight else MUTED, elinewidth=0.9)
    for bar in bars:
        bar.set_linestyle((0, (1, 1.2)))


def clean_heatmap(ax):
    """Remove ticks and outlines so only the cells remain."""
    ax.tick_params(length=0, rotation=0)
    ax.collections[0].colorbar.outline.set_visible(False)
