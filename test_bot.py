import json
import unittest
from unittest.mock import patch

import bot


class FakeResp:
    def __init__(self, payload):
        self._data = json.dumps(payload).encode("utf-8")

    def read(self):
        return self._data

    def __enter__(self):
        return self

    def __exit__(self, *args):
        return False


class TestArbBot(unittest.TestCase):
    def test_fetch_spreads_parses_items(self):
        sample = {
            "count": 1,
            "items": [
                {
                    "polymarketScanned": 50,
                    "kalshiScanned": 120,
                    "crossVenueOpportunities": [
                        {
                            "arbSpreadPct": 11.2,
                            "buyYesVenue": "polymarket",
                            "buyNoVenue": "kalshi",
                            "combinedYesNoCost": 0.888,
                            "hasGuaranteedArb": True,
                            "polymarket": {"title": "Sample market"},
                        }
                    ],
                }
            ],
        }
        with patch("urllib.request.urlopen", return_value=FakeResp(sample)):
            res = bot.fetch_spreads()
        self.assertEqual(res["polymarketScanned"], 50)
        self.assertEqual(res["kalshiScanned"], 120)
        self.assertEqual(len(res["crossVenueOpportunities"]), 1)
        self.assertTrue(res["crossVenueOpportunities"][0]["hasGuaranteedArb"])


if __name__ == "__main__":
    unittest.main()
