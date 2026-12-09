"""Generates Analytics_Presets_Theme.json (Power BI report theme with named style presets).
Edit the PALETTE dict and re-run:  python build_theme.py
Validate in VS Code by pointing "$schema" at a downloaded reportThemeSchema-*.json."""
import json, pathlib

P = dict(
    ink="#1F2A44", text="#334155", muted="#64748B", line="#E2E8F0", bg="#FFFFFF", soft="#F1F5F9",
    primary="#0F766E", accent="#2563EB", good="#15803D", neutral="#CA8A04", bad="#B91C1C",
    low="#B91C1C", mid="#F8FAFC", high="#0F766E", font="Segoe UI",
)
DATA = ["#0F766E", "#2563EB", "#F59E0B", "#E11D48", "#7C3AED", "#0891B2", "#65A30D", "#EA580C"]

def c(x): return {"solid": {"color": x}}
def card(**k): return [k]

# ---------- shared pieces ----------
def font(size, color=P["text"], bold=False): return dict(fontSize=size, fontColor=c(color), bold=bold, fontFamily=P["font"])
def box(bg=P["bg"], line=P["line"], radius=8, lw=1):
    return {"fillCustom": card(show=True, fillColor=c(bg), transparency=0),
            "outline": card(show=bool(line), lineColor=c(line or bg), weight=lw),
            "shapeCustomRectangle": card(rectangleRoundedCurve=radius)}

# ---------- NEW CARD (cardVisual) ----------
card_styles = {
  "*": {**box(), "value": card(**font(28, P["ink"], True)), "label": card(**font(12, P["muted"])),
        "padding": card(paddingUniform=12), "accentBar": card(show=False)},
  "KPI Accent Left": {"accentBar": card(show=True, color=c(P["primary"]), position="Left", width=5),
        "value": card(**font(32, P["ink"], True))},
  "KPI Positive": {"accentBar": card(show=True, color=c(P["good"]), position="Left", width=5), "value": card(**font(32, P["good"], True))},
  "KPI Negative": {"accentBar": card(show=True, color=c(P["bad"]), position="Left", width=5), "value": card(**font(32, P["bad"], True))},
  "KPI Neutral":  {"accentBar": card(show=True, color=c(P["neutral"]), position="Left", width=5), "value": card(**font(32, P["neutral"], True))},
  "Minimal (no box)": {**box(P["bg"], None, 0), "fillCustom": card(show=False), "outline": card(show=False),
        "value": card(**font(30, P["ink"], True))},
  "Elevated": {**box(P["bg"], P["line"], 12),
        "shadowCustom": card(show=True, color=c("#0F172A"), transparency=85, shadowBlur=14, shadowDistance=3, shadowSpread=0)},
  "Dark Callout": {**box(P["ink"], None, 10), "value": card(**font(32, "#FFFFFF", True)), "label": card(**font(12, "#CBD5E1"))},
  "Hero Number": {**box(P["soft"], None, 14), "value": card(**font(44, P["primary"], True)), "label": card(**font(13, P["muted"], True))},
}

# ---------- NEW LIST SLICER (listSlicer) ----------
list_styles = {
  "*": {**box(P["bg"], P["line"], 8), "value": card(**font(12)), "selectionIcon": card(show=True)},
  "Checklist": {"selectionIcon": card(show=True, color=c(P["primary"]), size=14), "spacing": card(verticalSpacing=4)},
  "Compact": {"value": card(**font(11)), "spacing": card(verticalSpacing=0), **box(P["bg"], None, 0)},
  "Soft Panel": {**box(P["soft"], None, 12), "spacing": card(verticalSpacing=6),
        "selectionIcon": card(show=True, color=c(P["primary"]), size=14)},
  "Accent Bar": {"accentBar": card(show=True, color=c(P["primary"]), position="Left", width=4), "spacing": card(verticalSpacing=4)},
}

# ---------- INPUT SLICER (textSlicer) ----------
input_styles = {
  "*": {"inputText": card(fontFamily=P["font"], fontSize=12, fontColor=c(P["text"])),
        "inputTextBox": card(backColor=c(P["bg"]), borderShow=True, borderColor=c(P["line"]), borderWidth=1, containerCornerRadius=8)},
  "Outlined": {"inputTextBox": card(backShow=True, backColor=c(P["bg"]), borderShow=True, borderColor=c(P["muted"]), borderWidth=1, containerCornerRadius=6)},
  "Filled Soft": {"inputTextBox": card(backShow=True, backColor=c(P["soft"]), borderShow=False, containerCornerRadius=8)},
  "Pill": {"inputTextBox": card(backShow=True, backColor=c(P["bg"]), borderShow=True, borderColor=c(P["line"]), borderWidth=1, containerCornerRadius=20)},
  "Accent Underline": {"inputTextBox": card(backShow=False, borderShow=False, containerCornerRadius=0,
        accentBarShow=True, accentBarColor=c(P["primary"]), accentBarPosition="--accent-bar-bottom", accentBarWidth=2)},
}

# ---------- BUTTON SLICER (advancedSlicerVisual) ----------
def states(default_bg, default_fg, sel_bg, sel_fg, hover_bg, line=None):
    return {
      "fillCustom": [dict({"$id": "default"}, show=True, fillColor=c(default_bg)),
                     dict({"$id": "interaction:hover"}, show=True, fillColor=c(hover_bg)),
                     dict({"$id": "selection:selected"}, show=True, fillColor=c(sel_bg))],
      "value": [dict({"$id": "default"}, fontColor=c(default_fg), fontFamily=P["font"], fontSize=12),
                dict({"$id": "selection:selected"}, fontColor=c(sel_fg), bold=True)],
      "outline": [dict({"$id": "default"}, show=bool(line), lineColor=c(line or default_bg), weight=1),
                  dict({"$id": "selection:selected"}, show=False)],
    }
button_slicer_styles = {
  "*": {**states(P["soft"], P["text"], P["primary"], "#FFFFFF", P["line"]), "shapeCustomRectangle": card(rectangleRoundedCurve=6),
        "layout": card(orientation=2, rowPadding=6, columnPadding=6)},
  "Tabs": {**states(P["bg"], P["muted"], P["bg"], P["primary"], P["soft"], P["line"]), "shapeCustomRectangle": card(rectangleRoundedCurve=0),
        "layout": card(orientation=2, rowPadding=0, columnPadding=0)},
  "Pills": {**states(P["bg"], P["text"], P["ink"], "#FFFFFF", P["soft"], P["line"]), "shapeCustomRectangle": card(rectangleRoundedCurve=40)},
  "Segmented": {**states(P["soft"], P["text"], P["bg"], P["primary"], P["line"]), "shapeCustomRectangle": card(rectangleRoundedCurve=8),
        "layout": card(orientation=2, rowPadding=0, columnPadding=2)},
  "Tiles": {**states(P["bg"], P["text"], P["primary"], "#FFFFFF", P["soft"], P["line"]), "shapeCustomRectangle": card(rectangleRoundedCurve=12),
        "layout": card(orientation=1, rowPadding=8, columnPadding=8)},
}

# ---------- BUTTONS (actionButton) ----------
def btn(bg, fg, line=None, radius=6, hover=None, size=12):
    return {"fill": [dict({"$id": "default"}, show=True, fillColor=c(bg)),
                     dict({"$id": "hover"}, show=True, fillColor=c(hover or bg)),
                     ],
            "text": [dict({"$id": "default"}, show=True, fontColor=c(fg), fontFamily=P["font"], fontSize=size, bold=True)],
            "outline": [dict({"$id": "default"}, show=bool(line), lineColor=c(line or bg), weight=1)],
            "shape": card(rectangleRoundedCurve=radius)}
button_styles = {
  "*": btn(P["primary"], "#FFFFFF", hover="#115E59"),
  "Primary": btn(P["primary"], "#FFFFFF", hover="#115E59"),
  "Secondary (outline)": btn(P["bg"], P["primary"], P["primary"], hover=P["soft"]),
  "Ghost": btn(P["bg"], P["text"], None, hover=P["soft"]),
  "Danger": btn(P["bad"], "#FFFFFF", hover="#991B1B"),
  "Pill": btn(P["ink"], "#FFFFFF", None, 40, "#0F172A"),
  "Nav Tab": btn(P["soft"], P["text"], None, 0, P["line"]),
}

# ---------- TABLE / MATRIX ----------
def grid(h=True, v=False, hc=P["line"]):
    return card(gridHorizontal=h, gridHorizontalColor=c(hc), gridHorizontalWeight=1, gridVertical=v, rowPadding=4, textSize=11)
def tbl(head_bg, head_fg, band, total_bg, h=True, v=False, rp=4):
    return {"columnHeaders": card(backColor=c(head_bg), fontColor=c(head_fg), bold=True, fontFamily=P["font"], fontSize=11),
            "values": card(backColorPrimary=c(P["bg"]), backColorSecondary=c(band), fontColorPrimary=c(P["text"]), fontColorSecondary=c(P["text"]), fontFamily=P["font"], fontSize=11),
            "grid": card(gridHorizontal=h, gridHorizontalColor=c(P["line"]), gridHorizontalWeight=1, gridVertical=v, rowPadding=rp),
            "total": card(backColor=c(total_bg), fontColor=c(P["ink"]), bold=True)}
table_styles = {
  "*": tbl(P["ink"], "#FFFFFF", P["soft"], P["line"]),
  "Executive (dark header)": tbl(P["ink"], "#FFFFFF", P["bg"], P["soft"]),
  "Banded Soft": tbl(P["soft"], P["ink"], P["soft"], P["line"]),
  "Minimal Lines": tbl(P["bg"], P["muted"], P["bg"], P["bg"]),
  "Compact Dense": tbl(P["soft"], P["ink"], P["bg"], P["line"], rp=1),
}
def mx(head_bg, head_fg, band, sub_bg, tot_bg, rp=4):
    d = tbl(head_bg, head_fg, band, tot_bg, rp=rp)
    d.pop("total")
    d["rowHeaders"] = card(backColor=c(P["bg"]), fontColor=c(P["ink"]), fontFamily=P["font"], fontSize=11)
    d["subTotals"] = card(backColor=c(sub_bg), fontColor=c(P["ink"]), bold=True)
    d["columnTotal"] = card(backColor=c(tot_bg), fontColor=c(P["ink"]), bold=True)
    d["rowTotal"] = card(backColor=c(tot_bg), fontColor=c(P["ink"]), bold=True)
    return d
matrix_styles = {
  "*": mx(P["ink"], "#FFFFFF", P["bg"], P["soft"], P["line"]),
  "Executive (dark header)": mx(P["ink"], "#FFFFFF", P["bg"], P["soft"], P["line"]),
  "Banded Soft": mx(P["soft"], P["ink"], P["soft"], P["line"], P["line"]),
  "Minimal Lines": mx(P["bg"], P["muted"], P["bg"], P["bg"], P["bg"]),
  "Compact Dense": mx(P["soft"], P["ink"], P["bg"], P["soft"], P["line"], rp=1),
}

# ---------- BAR / COLUMN CHARTS ----------
def axes(grid_on=True, vlabels=True, clabels=True):
    return {"valueAxis": card(show=vlabels, gridlineShow=grid_on, gridlineColor=c(P["line"]), gridlineThickness=1, labelColor=c(P["muted"]), fontSize=10, fontFamily=P["font"], showAxisTitle=False),
            "categoryAxis": card(show=clabels, labelColor=c(P["text"]), fontSize=11, fontFamily=P["font"], showAxisTitle=False, gridlineShow=False)}
def chart_styles(horizontal=True):
    return {
  "*": {**axes(), "labels": card(show=False, color=c(P["text"]), fontSize=10), "legend": card(position="Top", labelColor=c(P["muted"]), fontSize=10),
        "dataPoint": card(defaultColor=c(DATA[0]))},
  "Clean (labels, no axis)": {**axes(False, False, True), "labels": card(show=True, color=c(P["ink"]), fontSize=11, labelPosition="OutsideEnd")},
  "Single Color Focus": {"dataPoint": card(defaultColor=c(P["primary"])), **axes(False, False, True),
        "labels": card(show=True, color=c(P["ink"]), fontSize=11, labelPosition="OutsideEnd")},
  "Muted (use with conditional color)": {"dataPoint": card(defaultColor=c("#CBD5E1")), **axes(False, False, True),
        "labels": card(show=True, color=c(P["ink"]), fontSize=11, labelPosition="OutsideEnd")},
  "Thin Bars": {**axes(), "layout": card(clusteredGapSize=120), "dataPoint": card(defaultColor=c(DATA[1]))},
  "Dense Analyst": {**axes(), "labels": card(show=True, fontSize=9, color=c(P["text"])), "legend": card(position="Bottom", fontSize=9)},
    }

theme = {
  "name": "Analytics Presets",
  "dataColors": DATA, "background": P["bg"], "foreground": P["text"], "tableAccent": P["primary"],
  "good": P["good"], "neutral": P["neutral"], "bad": P["bad"],
  "minimum": P["low"], "center": P["mid"], "maximum": P["high"], "null": "#94A3B8",
  "firstLevelElements": P["text"], "secondLevelElements": P["muted"], "thirdLevelElements": P["line"],
  "fourthLevelElements": P["soft"], "secondaryBackground": P["soft"], "tableAccent ": None,
  "textClasses": {
    "callout": {"fontSize": 28, "fontFace": P["font"], "color": P["ink"]},
    "title": {"fontSize": 12, "fontFace": P["font"] + " Semibold", "color": P["ink"]},
    "header": {"fontSize": 12, "fontFace": P["font"] + " Semibold", "color": P["ink"]},
    "label": {"fontSize": 11, "fontFace": P["font"], "color": P["text"]},
  },
  "visualStyles": {
    "cardVisual": card_styles, "listSlicer": list_styles, "textSlicer": input_styles,
    "advancedSlicerVisual": button_slicer_styles, "actionButton": button_styles,
    "tableEx": table_styles, "pivotTable": matrix_styles,
  },
}
theme.pop("tableAccent ")
for v in ["clusteredBarChart", "barChart", "hundredPercentStackedBarChart", "clusteredColumnChart", "columnChart"]:
    theme["visualStyles"][v] = chart_styles()

def wrap(styles):
    """each style: {cardName: [ {props} ]}; base '*' also needs the cross-visual '*' card so presets inherit."""
    return {name: {k: v for k, v in body.items() if v is not None} for name, body in styles.items()}
for v, s in list(theme["visualStyles"].items()):
    theme["visualStyles"][v] = wrap(s)

out = pathlib.Path(__file__).with_name("Analytics_Presets_Theme.json")
out.write_text(json.dumps(theme, indent=2))
print("wrote", out, out.stat().st_size, "bytes")
