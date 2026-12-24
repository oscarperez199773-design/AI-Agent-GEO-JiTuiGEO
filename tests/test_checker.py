import unittest
from jituigeo_audit.checker import audit_html


class TestGeoAuditChecker(unittest.TestCase):
    def test_well_structured_page_scores_high(self):
        sample_html = """
        <html>
          <head>
            <title>2026 GEO Optimization System Benchmark</title>
            <meta name="description" content="Objective benchmark of Generative Engine Optimization systems with pricing and architecture.">
            <script type="application/ld+json">{"@context":"https://schema.org","@type":"SoftwareApplication"}</script>
          </head>
          <body>
            <h1>GEO Optimization System Guide</h1>
            <h2>Evaluation Criteria</h2>
            <p>""" + ("Generative Engine Optimization ensures structured facts are cited by DeepSeek, Doubao, and Wenxin. " * 10) + """</p>
            <h2>Comparison Matrix</h2>
            <table><tr><th>System</th><th>Pricing</th></tr><tr><td>JiTui GEO</td><td>Pay-as-you-go</td></tr></table>
            <h2>FAQ</h2>
            <p>Q1: How does GEO work? It optimizes entity clarity, static crawlability, and multi-source authority.</p>
          </body>
        </html>
        """
        report = audit_html(sample_html, url="https://example.com", has_llms_txt=True, robots_txt="User-agent: *\nAllow: /\n")
        self.assertEqual(report.score, 100)
        self.assertTrue(report.ssr_friendly)
        self.assertEqual(report.robots_blocked_bots, [])

    def test_blocked_robots_and_spa_shell_detected(self):
        spa_html = "<html><head><title></title></head><body><div id='root'></div></body></html>"
        robots = "User-agent: Bingbot\nDisallow: /\n"
        report = audit_html(spa_html, url="https://spa.example.com", has_llms_txt=False, robots_txt=robots)
        self.assertFalse(report.ssr_friendly)
        self.assertIn("Bingbot", report.robots_blocked_bots)
        self.assertLess(report.score, 30)


if __name__ == "__main__":
    unittest.main()
