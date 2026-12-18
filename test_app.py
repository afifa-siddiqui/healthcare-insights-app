import unittest

from app import app


class AppRoutesTest(unittest.TestCase):
    def setUp(self):
        app.config["TESTING"] = True
        self.client = app.test_client()

    def test_home_page(self):
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Healthcare Insurance Insights", response.data)

    def test_findings_page(self):
        response = self.client.get("/findings")
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Key Findings", response.data)

    def test_summary_api(self):
        response = self.client.get("/api/summary")
        data = response.get_json()

        self.assertEqual(response.status_code, 200)
        self.assertIn("record_count", data)
        self.assertIn("descriptive_statistics", data)
        self.assertEqual(len(data["findings"]), 3)

    def test_dashboard_shows_record_count_and_both_charts(self):
        response = self.client.get("/")
        page = response.get_data(as_text=True)

        # the record count from summary.json appears on the page (1338 -> "1,338")
        self.assertIn("1,338", page)
        # both chart images from Questions 4.1 and 4.2 are linked
        self.assertIn("charges_by_age.png", page)
        self.assertIn("charges_by_bmi.png", page)
        # and the chart files really exist, so the images will load
        for name in ("charges_by_age.png", "charges_by_bmi.png"):
            image = self.client.get(f"/static/generated/{name}")
            self.assertEqual(image.status_code, 200)
            image.close()


if __name__ == "__main__":
    unittest.main()
