import json
from pathlib import Path
import tempfile
import unittest

import pandas as pd

from alpha_research.cli import run_from_config

PROJECT_ROOT = Path(__file__).resolve().parents[1]


class ResearchIntegrationTests(unittest.TestCase):
    def test_full_research_run_creates_all_outputs(self):
        with tempfile.TemporaryDirectory(dir=PROJECT_ROOT) as temporary_directory:
            temporary_path = Path(temporary_directory)
            with (PROJECT_ROOT / "configs" / "momentum_12_1.json").open(encoding="utf-8") as handle:
                config = json.load(handle)
            config["output_dir"] = str(temporary_path / "results")
            config_path = temporary_path / "config.json"
            with config_path.open("w", encoding="utf-8") as handle:
                json.dump(config, handle)

            output_dir = run_from_config(config_path)
            expected_files = {
                "monthly_results.csv",
                "momentum_scores.csv",
                "target_weights.csv",
                "performance.csv",
                "market_regressions.csv",
                "cost_sensitivity.csv",
                "annual_returns.csv",
                "selection_counts.csv",
                "config_snapshot.json",
                "data_summary.json",
                "equity_curves.png",
                "drawdowns.png",
                "rolling_12m_returns.png",
            }
            self.assertEqual({path.name for path in output_dir.iterdir()}, expected_files)
            for filename in expected_files:
                self.assertGreater((output_dir / filename).stat().st_size, 0)

            performance = pd.read_csv(output_dir / "performance.csv")
            regressions = pd.read_csv(output_dir / "market_regressions.csv")
            self.assertEqual(len(performance), 8)
            self.assertEqual(len(regressions), 4)


if __name__ == "__main__":
    unittest.main()
