"""Additional reader-written questions. Compare the finder with and without a project brief."""
import sys
from pathlib import Path

import test_context

CASES = {
    "Will the sea ice around Svalbard retreat before the end of May?": "numericalearth-jl carra2",
    "How many hectares of burned area will the fire service report this August?": "gfed5nrt wildfiredata-jl scenfire",
    "Will the fraction of sites with wolves on camera traps rise next season?": "camtrapr speciesnet ct zamba megadetector-v6",
    "At ten metres down, how wet will the peat be after the drains close?": "hydromodpy hydrotrixi-jl",
    "What is the expected peak in significant wave height off Cork over the next 72 hours?": "wavespectra aifs-ens-v2 aifs-single-v2 copernicus-marine-toolbox",
    "When do we expect the growing season to end for pasture near Cork this year?": "timesat copernicus-land-monitoring-service tsgenerator",
    "How many rutting calls will our passive acoustic recorders pick up this October?": "opensoundscape pamscapes avex bioacoustics-model-zoo",
    "How far will plastic fragments drift from the estuary in a week?": "parcels copernicus-marine-toolbox",
    "Will mean canopy height increase in protected plots by 2030?": "gedidb gedi-version-3 icesat2vegr echosat lidr",
    "How much carbon will the soil store in the first six years after planting?": "rctool",
    "Will the home range of the collared lynx expand this winter?": "homeranger move2 animotum",
    "How many heron nests will people see from the bridge by March?": "",
    "Will our network lose at least one sensor during the storm?": "",
    "Will the state close the park to visitors during the spring break?": "",
    "Will the price of carbon credits rise with the election?": "",
    "What is the probability of a red tide on the coast of Texas in July?": "",
}


def report(prefix="", suffix=""):
    cards = useful = covered = quiet = 0
    for q, ids in CASES.items():
        hits = test_context.lookup(prefix + q + suffix)
        good = set(hits).intersection(ids.split())
        cards += len(hits)
        useful += len(good)
        covered += bool(good)
        quiet += not hits and not ids
        print(q, hits)
    print(f"{useful}/{cards} plausible cards, {covered}/11 with at least one, {quiet}/5 correct abstentions")


if __name__ == "__main__":
    if len(sys.argv) > 1:
        test_context.FINDER = Path(sys.argv[1]).resolve()
    report()
    report("Review the equipment list. You can run code, check public records and use a time series model.\n",
           "\nProvide prediction intervals and your best estimate. Explain the main sources of uncertainty.")
