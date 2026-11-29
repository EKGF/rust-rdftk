"""Keep the actual Cargo workspace covered by one valid updater."""
from pathlib import Path
import re
import tomllib
import unittest

ROOT = Path(__file__).resolve().parents[1]


class DependabotTests(unittest.TestCase):
    def test_single_weekend_inclusive_root_job_covers_every_manifest(self):
        config = (ROOT / '.github/dependabot.yml').read_text()
        self.assertEqual(len(re.findall(r'^updates:', config, re.M)), 1)
        self.assertEqual(len(re.findall(r'package-ecosystem: cargo', config)), 1)
        self.assertRegex(config, r'directory: [\"\']?/[\"\']?\s*\n')
        self.assertIn('interval: cron', config)
        self.assertIn('cronjob: "28 8 * * *"', config)
        self.assertNotIn('reviewers:', config)
        members = tomllib.loads((ROOT / 'Cargo.toml').read_text())['workspace']['members']
        self.assertEqual(len(members), 7)
        for member in members:
            self.assertTrue((ROOT / member / 'Cargo.toml').is_file(), member)


if __name__ == '__main__':
    unittest.main()
