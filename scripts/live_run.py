#!/usr/bin/env python3
"""
Live run of RecallWatch on GenLayer studionet, driven by glkit.LiveRun
(https://github.com/yoyoblair333-wq/glkit). Resumable; every transaction is
recorded in live/run.json and rendered to docs/LIVE_EVIDENCE.md with
`python -m glkit evidence live/run.json docs/LIVE_EVIDENCE.md --refresh`.

Real, official CPSC recall notices (November 2026):
  - YiHe-US Easymake adult bed rails, model HC030-3, remedy: full refund (27-106)
    The same page lists XT016 under "Related Recalls" (a different firm's
    recall) - it must come out NOT_LISTED.
  - Zenara 4-in-1 CO / natural-gas detectors, model KH158, remedy: replace (27-109)
  - The CPSC recalls index page is not a recall notice -> NOT_A_RECALL
    (decided by code from the URL, before any fetch or model call).
Expected reverts: a non-allow-listed host, and a re-check inside 24 h.
"""

import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.environ.get("GLKIT_PATH", os.path.join(os.path.dirname(ROOT), "glkit")))

from glkit import LiveRun  # noqa: E402

BED_RAILS = ("https://www.cpsc.gov/Recalls/2027/YiHe-US-Recalls-Easymake-Bed-Rails-Due-to-Risk-of-Serious-Injury-"
             "or-Death-from-Entrapment-and-Asphyxiation-Violate-Mandatory-Standard-for-Adult-Portable-Bed-Rails")
DETECTORS = ("https://www.cpsc.gov/Recalls/2027/Zenara-Recalls-4-in-1-Plug-in-Steadfast-Haven-Carbon-Monoxide-CO-and-"
             "Natural-Gas-Detectors-Due-to-Risk-of-Serious-Injury-or-Death-from-Failure-to-Alert-Consumers-to-"
             "Hazardous-Levels-of-Gas-and-CO")
INDEX = "https://www.cpsc.gov/Recalls"


def main():
    run = LiveRun(os.path.join(ROOT, "live", "run.json"), roles=["owner", "buyer"],
                  keys_path=os.path.join(ROOT, "live", ".keys.json")).connect()
    rw = run.deploy("deploy_recall_watch", "owner", os.path.join(ROOT, "contracts", "recall_watch.py"))

    run.write("track_bed_rails_HC030-3", "buyer", rw, "track", [BED_RAILS, "HC030-3"])
    run.write("check_bed_rails_HC030-3", "buyer", rw, "check", [1], fee="llm")
    run.note("entry_1_bed_rails_HC030-3", run.read(rw, "get_entry", [1]))
    run.note("entry_1_check_detail", run.read(rw, "get_check", [1, 0]))

    run.write("track_bed_rails_XT016_related_recall", "buyer", rw, "track", [BED_RAILS, "XT016"])
    run.write("check_bed_rails_XT016", "buyer", rw, "check", [2], fee="llm")
    run.note("entry_2_XT016_only_in_related_recalls", run.read(rw, "get_entry", [2]))

    run.write("track_detectors_KH158", "buyer", rw, "track", [DETECTORS, "KH158"])
    run.write("check_detectors_KH158", "buyer", rw, "check", [3], fee="llm")
    run.note("entry_3_detectors_KH158", run.read(rw, "get_entry", [3]))

    run.write("track_cpsc_index_page", "buyer", rw, "track", [INDEX, "KH158"])
    run.write("check_cpsc_index_page", "buyer", rw, "check", [4], fee="llm")
    run.note("entry_4_index_page", run.read(rw, "get_entry", [4]))

    run.write("non_official_host_must_revert", "buyer", rw, "track",
              ["https://example.com/recall/heaters", "HC030-3"])
    run.write("recheck_within_24h_must_revert", "buyer", rw, "check", [1])

    run.note("is_recalled_1", run.read(rw, "is_recalled", [1]))
    run.note("remedy_1", run.read(rw, "remedy", [1]))
    run.note("is_recalled_2", run.read(rw, "is_recalled", [2]))
    run.note("remedy_3", run.read(rw, "remedy", [3]))
    run.finish()


if __name__ == "__main__":
    main()
