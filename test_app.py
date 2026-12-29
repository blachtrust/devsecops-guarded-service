import json
import tempfile
import unittest
from app import build_health_request
from policy_auditor import audit_policy


class TestGuardedService(unittest.TestCase):
    def test_health_request(self):
        req = build_health_request("https://example.com")
        self.assertEqual(req.method, "GET")
        self.assertEqual(req.url, "https://example.com/health")

    def test_blocks_wildcard_iam(self):
        bad = {"Statement": [{"Effect": "Allow", "Action": "s3:*", "Resource": "*"}]}
        with tempfile.NamedTemporaryFile("w", suffix=".json") as f:
            json.dump(bad, f)
            f.flush()
            issues = audit_policy(f.name)
            self.assertEqual(len(issues), 2)

    def test_allows_scoped_iam(self):
        good = {
            "Statement": [
                {
                    "Effect": "Allow",
                    "Action": "s3:GetObject",
                    "Resource": "arn:aws:s3:::demo-reports/*",
                }
            ]
        }
        with tempfile.NamedTemporaryFile("w", suffix=".json") as f:
            json.dump(good, f)
            f.flush()
            self.assertEqual(audit_policy(f.name), [])


if __name__ == "__main__":
    unittest.main()
