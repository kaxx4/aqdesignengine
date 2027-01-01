import os, sys, asyncio
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); sys.path.insert(0, "engine")
import sn_poster as sn
F = sn.FACTS
# WhatsApp poster, Phase 2 (owner, 2026-12-12): Rs 850 per spot, on sale 14th December 6 PM. Link goes in the message, so the pill says LINK BELOW.
def wp_phase2():
    Wd, Ht = sn.SIZES["feed"]
    return Wd, Ht, sn._frame(Wd, Ht, sn.title(dy=-40, k=.62),
        sn.line(F["date"], 572, 640, bold=True),
        sn.line(f'{F["time"]} · {F["year"]}', 628, 420),
        sn.line(F["venue"], 680, 860),
        sn.line("PHASE 2 TICKETS", 776, 520, bold=True),
        sn.line("RS 850", 852, 170 * 6 / 3.2, bold=True),
        sn.line("PER SPOT", 916, 200, bold=True),
        sn.line("ON SALE 14TH DECEMBER · 6 PM", 968, 620, rich=sn._on_sale("14TH DECEMBER", "6 PM")),
        sn.link_pill(1046, "LINK BELOW", arrow="down"))
def wp_final():
    """WhatsApp poster, last phase (owner, 2026-12-22): last 40 slots, Rs 900 per spot, sale opens 22nd December at 6 PM.
    The owner dropped the 'LAST PHASE' line."""
    Wd, Ht = sn.SIZES["feed"]
    return Wd, Ht, sn._frame(Wd, Ht, sn.title(dy=-40, k=.62),
        sn.line(F["date"], 594, 500, bold=False),
        sn.line(f'{F["time"]} \u00b7 {F["year"]}', 646, 420),
        sn.line(F["venue"], 698, 860),
        sn.line("LAST 40 SLOTS", 808, 640, bold=True),
        sn.line("RS 900 PER SPOT", 880, 520, bold=True),
        sn.line("ON SALE 22ND DECEMBER \u00b7 6 PM", 938, 700, bold=True),
        sn.link_pill(1030, "LINK BELOW", arrow="down"))
def wp_surprise():
    """WhatsApp poster, surprise phase (owner, 2026-12-27): only 10 spots, Rs 900 per spot, on sale 6 PM. No sale date given."""
    Wd, Ht = sn.SIZES["feed"]
    return Wd, Ht, sn._frame(Wd, Ht, sn.title(dy=-40, k=.62),
        sn.line(F["date"], 594, 500, bold=False),
        sn.line(f'{F["time"]} \u00b7 {F["year"]}', 646, 420),
        sn.line(F["venue"], 698, 860),
        sn.line("SURPRISE PHASE", 800, 640, bold=True),
        sn.line("ONLY 10 SPOTS", 876, 520, bold=True),
        sn.line("RS 900 PER SPOT", 942, 520, bold=True),
        sn.line("ON SALE 6 PM", 998, 360, bold=True),
        sn.link_pill(1074, "LINK BELOW", arrow="down"))
sn.KINDS["wp_phase2"] = wp_phase2
sn.KINDS["wp_surprise"] = wp_surprise
sn.KINDS["wp_final"] = wp_final
if __name__ == "__main__":
    asyncio.run(sn.render([k for k in (sys.argv[1:] or ["wp_phase2"])], out_dir=os.path.abspath(os.path.join("out", "starry_night", "wp")), scale=1))
