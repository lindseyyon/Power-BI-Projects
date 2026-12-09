# Analytics Presets – Power BI theme

`Analytics_Presets_Theme.json` – import via **View → Themes → Browse for themes**.
Presets then appear in **Format visual → Style presets** (the default is `Base`).
`build_theme.py` regenerates the JSON; change the `P` / `DATA` palette at the top and re-run.
The file validates against the official report-theme schema (0 errors).

| Visual | JSON key | Presets (besides Base) |
|---|---|---|
| New card | `cardVisual` | KPI Accent Left, KPI Positive, KPI Negative, KPI Neutral, Minimal (no box), Elevated, Dark Callout, Hero Number |
| New list slicer | `listSlicer` | Checklist, Compact, Soft Panel, Accent Bar |
| Input slicer | `textSlicer` | Outlined, Filled Soft, Pill, Accent Underline |
| Button slicer | `advancedSlicerVisual` | Tabs, Pills, Segmented, Tiles |
| Button | `actionButton` | Primary, Secondary (outline), Ghost, Danger, Pill, Nav Tab |
| Table | `tableEx` | Executive (dark header), Banded Soft, Minimal Lines, Compact Dense |
| Matrix | `pivotTable` | same four |
| Bar / column charts | `clusteredBarChart`, `barChart`, `hundredPercentStackedBarChart`, `clusteredColumnChart`, `columnChart` | Clean (labels, no axis), Single Color Focus, Muted (use with conditional color), Thin Bars, Dense Analyst |

## Can a preset mean "high / low / above average"?

**Not as a rule.** A theme only stores static formatting; it has no access to data or measures. So a preset cannot say "colour bars above average green". Three things do work together:

1. **Sentiment and divergent colours live in the theme.** `good`, `neutral`, `bad` and `minimum`/`center`/`maximum` are set, so every conditional-formatting dialog (rules, gradient, data bars, icons) defaults to your palette.
2. **Static semantic presets**, such as `KPI Positive` / `KPI Negative` / `KPI Neutral` on the card. You pick them by hand.
3. **Data-driven colour via a measure**, used with *fx → Format style: Field value*. The `Muted (use with conditional color)` bar preset gives a grey base so the highlighted bars stand out.

```dax
-- Replace [Sales] and 'Product'[Category] with your measure and axis column.
Bar Color =
VAR _v   = [Sales]
VAR _all = ALLSELECTED ( 'Product'[Category] )
VAR _avg = AVERAGEX ( _all, [Sales] )
VAR _max = MAXX ( _all, [Sales] )
VAR _min = MINX ( _all, [Sales] )
RETURN
    SWITCH (
        TRUE (),
        ISBLANK ( _v ), BLANK (),
        _v = _max, "#0F766E",   -- highest
        _v = _min, "#B91C1C",   -- lowest
        _v >= _avg, "#5EEAD4",  -- above average
        "#CBD5E1"               -- below average
    )
```

For top/bottom N, swap the tests for `RANKX ( _all, [Sales] ) <= 3`. To keep one source of truth, store the hex codes in a one-row `Theme Colors` table and look them up with `SELECTEDVALUE`.

## Caveats
- I could not open Power BI Desktop here, so I validated the JSON against the official schema but did not check the rendering. Import it and tune the numbers (padding, radius, gap size).
- Button-slicer states use the schema's ids: `default`, `interaction:hover`, `selection:selected`. Action buttons use `default`, `hover`.
- Formatting set directly on a visual always beats a preset. Use *Reset all style settings to default* to return to the preset.
- Tables and matrices in the July-2025+ "new" format may need extra properties. Use Format pane → copy object name (PBIP) to find them.
