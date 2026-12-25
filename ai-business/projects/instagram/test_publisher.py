import datetime as dt
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch
import publisher

class TestPublisher(unittest.TestCase):
    def test_approved_today_only(self):
        entries = [{"date":"2026-12-25","approved":False},{"date":"2026-12-26","approved":True}]
        self.assertIsNone(publisher.choose(entries, dt.date(2026,12,25)))
        self.assertEqual(publisher.choose(entries, dt.date(2026,12,26)), entries[1])

    def test_immutable_image(self):
        self.assertTrue(publisher.image_url({"image":"images/a.jpg"}, "a"*40).endswith("/" + "a"*40 + "/ai-business/projects/instagram/posts/images/a.jpg"))
        with self.assertRaises(publisher.PublishError):
            publisher.image_url({"image":"images/a.jpg"}, "main")

    def test_duplicate_never_posts(self):
        with patch.object(publisher, "request", return_value={"data":[{"caption":"test"}]}) as req:
            publisher.publish("secret","123",{"caption":"test"},"a"*40)
            self.assertEqual(req.call_count,1)

    def test_missing_media_response_never_posts(self):
        with patch.object(publisher, "request", return_value={}) as req:
            with self.assertRaises(publisher.PublishError):
                publisher.publish("secret","123",{"caption":"test"},"a"*40)
            self.assertEqual(req.call_count,1)

    def test_post_only_when_container_finished(self):
        entry = {"image":"images/a.jpg","caption":"test","alt_text":"夏","ai_generated":True}
        with patch.object(publisher, "request", side_effect=[{"data":[]},{"id":"456"},{"status_code":"FINISHED"},{"id":"789"}]) as req:
            with patch.object(publisher, "urlopen") as download:
                download.return_value.__enter__.return_value.read.return_value = bytes([255,216,255])
                publisher.publish("secret","123",entry,"a"*40)
            self.assertEqual(req.call_count,4)
            self.assertEqual(req.call_args.args[1:3], ("/123/media_publish","POST"))

    def test_not_ready_never_publishes(self):
        entry = {"image":"images/a.jpg","caption":"test","alt_text":"夏","ai_generated":False}
        with patch.object(publisher, "request", side_effect=[{"data":[]},{"id":"456"},{"status_code":"ERROR"}]) as req:
            with patch.object(publisher, "urlopen") as download:
                download.return_value.__enter__.return_value.read.return_value = bytes([255,216,255])
                with self.assertRaises(publisher.PublishError):
                    publisher.publish("secret","123",entry,"a"*40)
            self.assertEqual(req.call_count,3)

    def test_account_pin(self):
        with patch.object(publisher, "request", return_value={"data":[{"id":"123"}]}):
            self.assertEqual(publisher.account_id("secret","123"), "123")
            self.assertIsNone(publisher.account_id("secret",""))
            with self.assertRaises(publisher.PublishError):
                publisher.account_id("secret","999")

    def test_queue_rejects_traversal(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            item = {"date":"2026-12-25","image":"images/../x.jpg","caption":"test","alt_text":"test","ai_generated":False,"approved":True}
            (root/"queue.json").write_text(json.dumps([item]))
            with self.assertRaises(publisher.PublishError):
                publisher.load_queue(root)

if __name__ == "__main__":
    unittest.main()
