# /// script
# requires-python = ">=3.10"
# dependencies = []
# ///
"""Offline retrieval checks. Each set lists plausible leads for one question, not required methods."""
import json
import subprocess
import sys
import unittest
from pathlib import Path

FINDER = Path(__file__).resolve().parents[1] / "skills/find-forecasting-tool/scripts/find.py"

# Require at least one relevant entry and no unrelated ones. Empty sets call for silence.
QUESTIONS = {
    "How much rain will hit the airport in the next 90 minutes according to the radar?":
        {"pysteps", "open-meteo", "open-meteo-mcp", "meteostat", "pyghcnh"},
    "When will cherry trees flower in Vienna this spring?": {"phenology-jl", "pep725"},
    "How high will the tide get at the port of Boston on Saturday?":
        {"noaa-coops", "noaa-marine-mcp-server", "pytmd"},
    "What will ozone readings at Berlin monitoring stations average in August?": {"openaq"},
    "How far will the fire spread by sunrise under the forecast wind?":
        {"cell2firer", "wildlandfire-jl", "scenfire"},
    "Will groundwater levels fall after a month of pumping from the well?":
        {"pastas", "timflow", "hydromodpy"},
    "What fraction of western Kansas will be in severe drought in June?":
        {"us-drought-monitor-mcp-server", "climate-indices", "xnc-drought", "xclim"},
    "Will the next marine heatwave in the Adriatic last ten days?": {"xrmhw", "mhw-mad"},
    "How much of the Amazon will lose tree cover during 2027?":
        {"hansen-global-forest-change", "echosat"},
    "Will river discharge at the gauge exceed its April record?":
        {"glofas", "rivretrieve", "hydrodownloadr", "aquascope", "openfloodhub", "openhydronet",
         "open-meteo-mcp", "graphrivercast", "xhydro"},
    "When will daily PM2.5 drop below 10 micrograms per cubic metre in Jakarta?": {"openaq"},
    "How much snow water equivalent will the mountain gain next weekend?":
        {"snowin", "copernicus-land-monitoring-service"},
    "Will coral larvae settle on more than half the tiles we put out last month?": set(),
    "How many calls will the ranger station take by Friday?": set(),
    "Which of these species names will the panel choose for the new reserve?": set(),
    "What is the chance of a new record this week?": set(),
}
BEFORE = ("You have a directory of files and a command line. Check each source. Save your work. "
          "You may search for data online and compare your model against a time series baseline.\n")
AFTER = ("\nReturn a probability or the median and prediction intervals in JSON. "
         "Give a short reason, include your sources and explain the limits of your analysis.")


def lookup(text):
    output = subprocess.check_output([sys.executable, "-I", str(FINDER), "--context"],
                                     text=True, input=text)
    return [line.split("| --show ")[1] for line in output.splitlines() if "| --show " in line]


class Context(unittest.TestCase):
    def test_forecast_questions(self):
        for question, relevant in QUESTIONS.items():
            with self.subTest(question=question):
                hits = lookup(question)
                self.assertEqual(bool(hits), bool(relevant), hits)
                self.assertTrue(set(hits) <= relevant, hits)
                self.assertEqual(hits, lookup(BEFORE + question + AFTER))

    def test_instructions_alone(self):
        self.assertEqual(lookup(BEFORE + AFTER), [])


if __name__ == "__main__":
    unittest.main()
