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
sn.KINDS["wp_phase2"] = wp_phase2
if __name__ == "__main__":
    asyncio.run(sn.render(["wp_phase2"], out_dir=os.path.abspath(os.path.join("out", "starry_night", "wp")), scale=1))
