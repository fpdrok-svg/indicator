# Untapped HTF FVG + Rejection-Wick CE

Pine Script **v6** indicator for TradingView. Same visual language as the
session/open-levels script it is meant to sit next to: thin lines drawn from
where the level formed, extended to the right, with a small grey label at the
end. Everything is monochrome by default — change the bull/bear colour inputs if
you want the two sides to read differently.

`untapped_fvg_ce.pine` — paste into Pine Editor → *Add to chart*.

## What it draws

**Untapped fair value gaps — 1H, 4H, 1D**
A three-candle gap (bar 3 high vs bar 1 low, or bar 3 low vs bar 1 high) drawn
as a faint box anchored at the first candle of the pattern, with a dotted CE
(consequent encroachment / 50 %) line through the middle. When price trades
into it, the box, its CE and its label are deleted — only live gaps stay on the
chart.

**Rejection-wick CE — 15m, 1H, 4H, 1D**
Any closed candle whose upper or lower wick is at least *Min wick % of candle
range* (default 50 %) leaves a line at the midpoint of that wick. An upper-wick
CE is deleted the moment price trades above it; a lower-wick CE the moment price
trades below it.

## Inputs

| Input | Notes |
| --- | --- |
| Extend right / Label gap | How far past the last bar the level and its label sit, in chart bars. |
| Invalidate a level with | `Wick` removes a level as soon as price trades through it; `Close` waits for a bar to close through it. |
| Max levels kept per timeframe | Newest N untapped levels per timeframe, per type. Keeps the chart clean and stays well inside TradingView's drawing limits. |
| Remove when price… | Gap removal trigger: `First touch` (default — the untapped reading), `Reaches CE`, or `Fully fills it`. |
| Min gap size (ticks) | Filters out noise gaps. `0` disables it. |
| Min wick % of candle range | Threshold that makes a candle count as a rejection. |
| Alert when a level is taken out | Fires a generic `alert()` naming the level — create the alert with *Any alert() function call*. |

## Notes

* Non-repainting. Every higher-timeframe value is read from the **last closed**
  HTF bar with `lookahead_off`; mitigation is then checked bar-by-bar on the
  chart timeframe, so a level disappears at the bar that actually took it out.
* A timeframe lower than the chart's is never requested — on a 1H chart the 15m
  CEs are simply skipped rather than drawn from unreliable data.
* Levels are only created from HTF bars that close *while the chart data is
  loaded*, so the script never shows a gap whose mitigation history it could not
  verify. On a very low chart timeframe the daily history reaches back as far as
  TradingView loads bars.
