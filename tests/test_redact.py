import unittest

from lessons.redact import redact

# Invented values, built from pieces so that no line of this file looks like a real key.
BODY = "a1B2c3D4e5F6g7H8i9J0" * 2          # 40 letters and digits


class VendorPrefixTest(unittest.TestCase):
    def test_github_refresh_token(self):
        self.assertEqual(redact("refresh_token: " + "ghr_" + BODY), "refresh_token: [github-token]")
        self.assertEqual(redact("ghr_upload_release_assets_to_github"), "ghr_upload_release_assets_to_github")
        self.assertEqual(redact("ghr_" + "uploadreleaseassetstogithub"), "ghr_" + "uploadreleaseassetstogithub")

    def test_gitlab_token(self):
        self.assertEqual(redact("git clone https://oauth2:" + "glpat-" + BODY[:20] + "@gitlab.example.com/x.git"),
                         "git clone https://oauth2:[gitlab-token]@gitlab.example.com/x.git")
        self.assertEqual(redact("glpat-short"), "glpat-short")
        name = "glpat-" + "token-rotation-procedure"                                  # a branch name, not a token
        self.assertEqual(redact("git checkout -b " + name), "git checkout -b " + name)
        self.assertEqual(redact(name + "-v2"), name + "-v2")

    def test_stripe_key(self):
        for prefix in ("sk_live_", "sk_test_", "rk_live_", "rk_test_"):
            self.assertEqual(redact("STRIPE_SECRET_KEY=" + prefix + BODY[:24]), "STRIPE_SECRET_KEY=[stripe-key]")
        self.assertEqual(redact("pk_live_" + BODY[:24]), "pk_live_" + BODY[:24])      # publishable, not a secret
        self.assertEqual(redact("def sk_test_helper_for_fixtures():"), "def sk_test_helper_for_fixtures():")
        self.assertEqual(redact("rk_test_" + "convergenceorder"), "rk_test_" + "convergenceorder")

    def test_npm_token(self):
        self.assertEqual(redact("//registry.npmjs.org/:_authToken=" + "npm_" + BODY[:36]),
                         "//registry.npmjs.org/:_authToken=[npm-token]")
        self.assertEqual(redact("npm_config_registry npm_package_version"), "npm_config_registry npm_package_version")
        self.assertEqual(redact("npm_" + BODY[:35]), "npm_" + BODY[:35])
        self.assertEqual(redact("npm_" + "abcdefghijkl" * 3), "npm_" + "abcdefghijkl" * 3)

    def test_tailscale_key(self):
        self.assertEqual(redact("tailscale up --auth-key " + "tskey-auth-" + BODY[:12] + "-" + BODY[:32]),
                         "tailscale up --auth-key [tailscale-key]")
        self.assertEqual(redact("see the tskey-auth prefix"), "see the tskey-auth prefix")
        self.assertEqual(redact("docs/tskey-auth-key-rotation.md"), "docs/tskey-auth-key-rotation.md")
        self.assertEqual(redact("tskey-auth-key-rotation-2024"), "tskey-auth-key-rotation-2024")

    def test_existing_rules_still_win(self):
        self.assertEqual(redact("token=" + "sk_live_" + BODY[:24]), "token=[redacted]")
        self.assertEqual(redact("ghp_" + BODY), "[github-token]")


if __name__ == "__main__":
    unittest.main()
