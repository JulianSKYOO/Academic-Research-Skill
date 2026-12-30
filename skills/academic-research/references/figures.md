# Figures

Use `scripts/figstyle.py`. Copy it next to the notebook, then:

```python
import figstyle as fs

fs.use_style()
```

## Colour

| Role | Code | Use |
|---|---|---|
| Base | `#FFFFFF`, `#333333` | Background, text, axes, means |
| Context | `#BFBFBF` | Everything that is not the point |
| Accent | `#F28C28` | The one or few things to see |
| Accent text | `#B45F06` | Orange labels, which need a darker shade to be readable |
| Navy | `#1F3A5F` | Negative values, or a second key line if unavoidable |

Choose the accent for each figure by asking: what should the reader see first? If there are two answers, consider two figures.

## Form

| Data | Figure |
|---|---|
| Change over time or training | Lines: one orange, the rest grey. No shaded bands |
| Runs, seeds or models | One dot each, with an ink line for the mean |
| One number per item | Grey bars with one orange, and values on the bars |
| Matrix or attention | Heatmap from white to orange (`fs.TONES`) |
| Correlations | Lower triangle from navy to white to orange (`fs.SIGNED`, `vmin=-1`, `vmax=1`) |
| Confusion matrix | Full grid, with correct answers left blank |

Never use two y-axes.

## Words

- Helvetica, 8 pt. Short panel names. Axis labels with units.
- At most two or three labels inside the plot. Label lines directly when there is room.
- **Explain every mark once.** A dotted line, a mean line or a threshold needs a short label, such as "±1 SD", "mean" or "naive".
- The finding goes in the caption, not in the figure.

## Error bars

Grey and dotted (`fs.error_bars`). Use orange only when the uncertainty is the point. Say what they show.

## Avoid

Decorative dots, shadows, bold claim titles, rainbow colours, legends that cover data, and text boxes with metrics.

## Check

Open the saved image. Look for overlapping labels, repeated tick labels, unexplained marks, and a caption that says more than the data shows.

For Plotly, use the same colours and font, and only when hovering or a slider helps the reader.
