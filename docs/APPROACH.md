# Approach

This repository follows Robert Carver's *Systematic Trading* in two phases.

1. **Build our own system from the book.** Implement each part ourselves
   (forecasting rules, forecast scaling and combination, volatility targeting,
   position sizing, portfolio construction) to learn and understand how and
   why it works.
2. **Adapt parts of pysystemtrade.** Once the pieces are understood, adapt
   selected code from Carver's open-source
   [pysystemtrade](https://github.com/robcarver17/pysystemtrade) where it
   is better or saves time, rather than adopting it wholesale.

## Tooling

Claude Code sessions on this repository load the
[pstack](https://github.com/cursor/plugins/tree/main/pstack) plugin through
`.claude/settings.json`. Use `/pstack:poteto-mode` for rigorous work.
