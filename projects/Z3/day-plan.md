# Z3 • Availability correction for the known-bin challenge

The registered challenge yielded no 288-label days. Among 3,956 represented site-days, 3,785 have exactly 287 five-minute labels. Midnight occurs on only 485, and 23:55 on 3,375. No daily energy outcomes were calculated. The reviewer has disclosed a few candidate within-period lower bounds. Those are distinct from the daily challenge.

Preserve zero complete days and replace the unavailable check with all complete common interiors, 00:05 through 23:50 inclusive (286 equally weighted labels), omitting each boundary label even if available. No imputation or joining across dates. Retain all other rank, support, averaging, rounding, error, comparator and failure rules. Call this an interior-window check. Run only if ≥100 such windows, else record a second availability failure. No change to within-period analysis.
