"""Tests for the nightly capsule builder.   python3 -m unittest discover -s tool/news -v"""
import json
import sys
import tempfile
import unittest
from datetime import datetime, timedelta
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent))
import capsule as c  # noqa: E402
import digest  # noqa: E402,F401

NOW = datetime(2026, 11, 12, 0, 1, tzinfo=c.IST)


def item(title, source="The Hindu", hours_ago=3, lang="en", scope="state", url=None):
    return dict(title=title, source=source, url=url or f"https://example.com/{abs(hash(title))}",
                published=NOW - timedelta(hours=hours_ago), lang=lang, scope=scope)


GOOGLE_XML = """<?xml version="1.0"?><rss><channel>
<item><title>Uttarakhand transfers 10 IAS, 20 PCS officers - ET Government</title>
<link>https://news.google.com/rss/articles/abc</link><pubDate>Wed, 11 Nov 2026 23:22:23 GMT</pubDate>
<source url="https://government.economictimes.indiatimes.com">ET Government</source></item>
<item><title>No link item</title><link>http://insecure.example.com/x</link><pubDate>Wed, 11 Nov 2026 23:22:23 GMT</pubDate></item>
<item><title>No date item</title><link>https://example.com/nodate</link></item>
</channel></rss>"""

TOI_XML = """<rss><channel><item><title>Diwali festivities conclude</title>
<link>https://toi.example/1</link><pubDate>2026-11-11T23:43:28+05:30</pubDate></item></channel></rss>"""

PIB_XML = """﻿<?xml version="1.0"?><rss><channel><item><title>भारत की राष्‍ट्रपति ने स्वच्छ सर्वेक्षण पुरस्कार प्रदान किए </title>
<link>https://pib.gov.in/PressReleaseIframePage.aspx?PRID=1</link></item></channel></rss>"""


class Reading(unittest.TestCase):
    def test_google_news_title_loses_its_publisher_suffix(self):
        got = c.parse_feed(GOOGLE_XML, "Google News", "en", "state")
        self.assertEqual(len(got), 1)  # the http link and the undated item are dropped
        self.assertEqual(got[0]["title"], "Uttarakhand transfers 10 IAS, 20 PCS officers")
        self.assertEqual(got[0]["source"], "ET Government")
        self.assertEqual(got[0]["published"].utcoffset(), timedelta(hours=5, minutes=30))

    def test_iso_dates_are_read(self):
        got = c.parse_feed(TOI_XML, "Times of India", "en", "state")
        self.assertEqual(got[0]["published"].hour, 23)

    def test_undated_items_only_when_allowed(self):
        self.assertEqual(c.parse_feed(PIB_XML, "PIB", "en", "national"), [])
        got = c.parse_feed(PIB_XML, "PIB", "en", "national", undated_ok=True, now=NOW)
        self.assertEqual(len(got), 1)
        self.assertEqual(got[0]["published"], NOW - timedelta(hours=2))

    def test_language_comes_from_the_script_not_the_feed(self):
        got = c.parse_feed(PIB_XML, "PIB", "en", "national", undated_ok=True, now=NOW)
        self.assertEqual(got[0]["lang"], "hi")
        self.assertEqual(c.detect_lang("Cabinet approves new scheme", "hi"), "en")
        self.assertEqual(c.detect_lang("Supreme Court: सुप्रीम कोर्ट का अहम फैसला", "en"), "hi")

    def test_broken_xml_gives_nothing(self):
        self.assertEqual(c.parse_feed("<rss><item>", "X", "en", "state"), [])
        self.assertEqual(c.parse_feed("", "X", "en", "state"), [])

    def test_source_names(self):
        self.assertEqual(c.clean_source("https://www.indiatoday.in/x", "F"), "indiatoday.in")
        self.assertEqual(c.clean_source("", "Fallback"), "Fallback")
        self.assertEqual(c.clean_source("  PTI ", "F"), "PTI")

    def test_a_web_address_at_the_end_of_a_headline_is_removed(self):
        self.assertEqual(c.clean_title("Cabinet approves Rs 5,000 crore corpus - https://www.indiagazette.com/", ""),
                         "Cabinet approves Rs 5,000 crore corpus")
        self.assertEqual(c.clean_title("Story headline | www.example.com", ""), "Story headline")
        self.assertEqual(c.clean_title("Read https://example.com/x for details", ""), "Read https://example.com/x for details")

    def test_titles_are_cleaned(self):
        self.assertEqual(c.clean_title("  A &amp; B <b>bold</b>  news ", ""), "A & B bold news")

    def test_a_failing_feed_does_not_stop_the_others(self):
        def fetcher(url):
            if "bad" in url:
                raise RuntimeError("down")
            return TOI_XML

        feeds = [("A", "https://good/1", "en", "state"), ("B", "https://bad/2", "en", "state")]
        items, report = c.gather(feeds, fetcher)
        self.assertEqual(len(items), 1)
        self.assertEqual([r["ok"] for r in report], [True, False])


class Topics(unittest.TestCase):
    def cat(self, title):
        return c.classify(title)

    def test_policy_stories_are_kept(self):
        self.assertEqual(self.cat("Uttarakhand cabinet approves new scheme")[0], "governance")
        self.assertEqual(self.cat("उत्तराखंड में 10 आईएएस और 20 पीसीएस अधिकारियों के तबादले")[0], "admin")
        self.assertEqual(self.cat("UKSSSC recruitment 2026 notification out")[0], "jobs")
        self.assertEqual(self.cat("Uttarakhand High Court orders probe")[0], "law")
        self.assertEqual(self.cat("केदारनाथ धाम के कपाट बंद")[0], "culture")

    def test_crime_and_accidents_are_dropped(self):
        for t in ["15-yr-old boy stabbed to death by three drunk youths",
                  "अल्मोड़ा: 400 मीटर गहरी खाई में गिरी बोलेरो, तीन की मौत",
                  "Biker survives after elephant steps on him",
                  "देहरादून में कुत्ते ने काटा बच्चे को"]:
            self.assertTrue(self.cat(t)[1], t)

    def test_roundups_are_always_dropped(self):
        for t in ["उत्तराखंड दिनभर, 10 बड़ी खबरें: केदारनाथ के कपाट बंद", "Top 10 news of Uttarakhand today: cabinet approves scheme",
                  "Uttarakhand morning bulletin: cabinet decisions"]:
            self.assertTrue(self.cat(t)[1], t)

    def test_a_policy_story_survives_a_scary_word(self):
        self.assertFalse(self.cat("Cabinet approves compensation for accident victims")[1])

    def test_words_must_start_a_word(self):
        self.assertIsNone(self.cat("Municipal commissioner orders silt removal")[0])  # not "mission"
        self.assertIsNone(self.cat("कांग्रेस की रणनीति पर चर्चा")[0])  # not "नीति"
        self.assertEqual(self.cat("राज्य की नई नीति घोषित")[0], "governance")

    def test_every_category_has_both_language_labels(self):
        for key, weight, (en, hi), pattern in c.CATEGORIES:
            self.assertTrue(en and hi and weight > 0 and pattern, key)


class SameStory(unittest.TestCase):
    def test_the_same_story_in_different_words_is_one_cluster(self):
        a = item("उत्तराखंड शासन ने IAS और PCS अधिकारियों के किए ट्रांसफर", lang="hi")
        b = item("उत्तराखंड में 30 अफसरों का ट्रांसफर: 10 IAS और 20 PCS बदले", lang="hi")
        self.assertEqual(len(c.cluster([a, b])), 1)

    def test_different_stories_stay_apart(self):
        a = item("Dhami launches Rs 36 crore parks and projects")
        b = item("Uttarakhand doubles disaster death compensation")
        self.assertEqual(len(c.cluster([a, b])), 2)

    def test_languages_are_never_mixed(self):
        a = item("Uttarakhand transfers 10 IAS 20 PCS officers", lang="en")
        b = item("Uttarakhand transfers 10 IAS 20 PCS officers", lang="hi")
        self.assertEqual(len(c.cluster([a, b])), 2)


class Building(unittest.TestCase):
    def test_old_news_is_ignored(self):
        cap = c.build([item("Uttarakhand cabinet approves new scheme", hours_ago=60)], NOW)
        self.assertEqual(c.count_items(cap), 0)

    def test_future_dates_are_ignored(self):
        cap = c.build([item("Uttarakhand cabinet approves new scheme", hours_ago=-12)], NOW)
        self.assertEqual(c.count_items(cap), 0)

    def test_crime_never_appears(self):
        cap = c.build([item("Man stabbed to death in Dehradun", source="Times of India")], NOW)
        self.assertEqual(c.count_items(cap), 0)

    def test_hindi_and_english_are_separate_lists(self):
        cap = c.build([
            item("Uttarakhand cabinet approves new scheme for farmers", source="The Hindu"),
            item("उत्तराखंड कैबिनेट ने किसानों के लिए नई योजना को दी मंजूरी", source="Amar Ujala", lang="hi"),
        ], NOW)
        self.assertEqual(len(cap["state"]["en"]), 1)
        self.assertEqual(len(cap["state"]["hi"]), 1)

    def test_a_story_carried_by_many_publishers_ranks_first(self):
        many = [item(f"Uttarakhand transfers 10 IAS 20 PCS officers reshuffle v{i}", source=f"Paper {i}")
                for i in range(4)]
        one = item("Uttarakhand extends scheme for beekeepers", source="The Hindu")
        cap = c.build(many + [one], NOW)
        top = cap["state"]["en"][0]
        self.assertIn("IAS", top["title"])
        self.assertEqual(top["also"], 3)

    def test_one_topic_cannot_fill_the_whole_list(self):
        items = [item(f"Uttarakhand cabinet approves scheme number {i} for district {chr(97 + i)}x{i}",
                      source=f"S{i}") for i in range(10)]
        # make them different stories
        titles = ["Cabinet approves bee farming scheme", "Cabinet approves apple mission", "Cabinet approves tunnel plan",
                  "Cabinet approves tea policy", "Cabinet approves wool scheme", "Cabinet approves homestay policy"]
        items = [item(f"Uttarakhand {t} sector{n}", source=f"S{n}") for n, t in enumerate(titles)]
        cap = c.build(items, NOW)
        gov = [i for i in cap["state"]["en"] if i["category"] == "governance"]
        self.assertLessEqual(len(gov), c.MAX_PER_CATEGORY)

    def test_list_sizes_are_capped(self):
        topics = ["apple", "tea", "wool", "honey", "tunnel", "ropeway", "airport", "railway", "bridge", "yoga",
                  "cattle", "forest", "river", "lake", "dairy", "silk"]
        items = [item(f"Uttarakhand approves {t} policy for {t}ers zone{n}", source=f"S{n}",
                      scope="state") for n, t in enumerate(topics)]
        cap = c.build(items, NOW)
        self.assertLessEqual(len(cap["state"]["en"]), c.MAX_STATE)

    def test_national_stories_must_be_national(self):
        cap = c.build([
            item("Telangana CM inaugurates river project", scope="national"),
            item("Union Cabinet approves Rs 5,000 crore corpus for loans", scope="national"),
        ], NOW)
        titles = [i["title"] for i in cap["national"]["en"]]
        self.assertEqual(len(titles), 1)
        self.assertIn("Union Cabinet", titles[0])

    def test_party_strategy_is_ranked_down(self):
        cap = c.build([item("Congress plans rally and new policy push in Uttarakhand", source="Local Site")], NOW)
        self.assertEqual(c.count_items(cap), 0)

    def test_blocked_sources_are_skipped(self):
        cap = c.build([item("Uttarakhand cabinet approves new scheme", source="TaxCorp AI")], NOW)
        self.assertEqual(c.count_items(cap), 0)

    def test_duplicate_links_are_counted_once(self):
        u = "https://example.com/same"
        cap = c.build([item("Uttarakhand cabinet approves new scheme", url=u),
                       item("Uttarakhand cabinet approves new scheme", url=u)], NOW)
        self.assertEqual(c.count_items(cap), 1)

    def test_odd_titles_are_skipped(self):
        cap = c.build([item("Cabinet"), item("Cabinet approves " + "x" * 300)], NOW)
        self.assertEqual(c.count_items(cap), 0)

    def test_output_shape_and_labels(self):
        cap = c.build([item("Uttarakhand cabinet approves new scheme for farmers")], NOW)
        self.assertEqual(cap["version"], 1)
        self.assertEqual(cap["for_date"], "2026-11-12")
        self.assertTrue(cap["generated_at"].endswith("+05:30"))
        self.assertEqual(set(cap["state"]), {"hi", "en"})
        self.assertEqual(set(cap["national"]), {"hi", "en"})
        self.assertIn("governance", cap["categories"])
        i = cap["state"]["en"][0]
        self.assertEqual(set(i), {"title", "source", "url", "published", "category", "also"})
        self.assertTrue(i["url"].startswith("https://"))
        json.dumps(cap, ensure_ascii=False)  # must be serialisable


class Running(unittest.TestCase):
    def good_items(self):
        return [item(f"Uttarakhand approves {t} policy zone{n}", source=f"Paper {n}")
                for n, t in enumerate(["apple", "tea", "wool", "honey", "tunnel", "ropeway"])]

    def run_main(self, items, argv):
        with tempfile.TemporaryDirectory() as tmp, \
                mock.patch.object(c, "SITE_DIR", Path(tmp)), mock.patch.object(c, "OUT", Path(tmp) / "capsule.json"), \
                mock.patch.object(c, "STATE", Path(tmp) / "state.json"), \
                mock.patch.object(c, "gather", return_value=(items, [])), \
                mock.patch.object(c, "previous_capsule", return_value=None), \
                mock.patch("digest.gather_office_evidence", return_value={}), \
                mock.patch.object(c, "publish") as pub:
            code = c.main(argv)
            written = (Path(tmp) / "capsule.json").exists()
            return code, written, pub

    def test_too_few_headlines_keeps_yesterdays_capsule(self):
        code, written, pub = self.run_main([], ["--publish"])
        self.assertEqual(code, 2)
        self.assertFalse(written)
        pub.assert_not_called()

    def test_a_good_run_writes_and_publishes(self):
        fresh = [dict(i, published=datetime.now(c.IST) - timedelta(hours=2)) for i in self.good_items()]
        code, written, pub = self.run_main(fresh, ["--publish"])
        self.assertEqual(code, 0)
        self.assertTrue(written)
        pub.assert_called_once()

    def test_build_only_does_not_publish(self):
        fresh = [dict(i, published=datetime.now(c.IST) - timedelta(hours=2)) for i in self.good_items()]
        code, written, pub = self.run_main(fresh, [])
        self.assertEqual(code, 0)
        pub.assert_not_called()

    def run_main_with_previous(self, items, previous, state, argv):
        with tempfile.TemporaryDirectory() as tmp, \
                mock.patch.object(c, "SITE_DIR", Path(tmp)), mock.patch.object(c, "OUT", Path(tmp) / "capsule.json"), \
                mock.patch.object(c, "STATE", Path(tmp) / "state.json"), \
                mock.patch.object(c, "gather", return_value=(items, [])), \
                mock.patch.object(c, "previous_capsule", return_value=previous), \
                mock.patch("digest.gather_office_evidence", return_value={}), \
                mock.patch("digest.add_daily_sections", return_value=[]) as daily, \
                mock.patch.object(c, "publish"):
            (Path(tmp) / "state.json").write_text(json.dumps(state))
            code = c.main(argv)
            written = json.loads((Path(tmp) / "capsule.json").read_text(encoding="utf-8"))
            saved = json.loads((Path(tmp) / "state.json").read_text())
            return code, written, daily, saved

    def test_later_runs_the_same_day_keep_the_rolling_sections(self):
        fresh = [dict(i, published=datetime.now(c.IST) - timedelta(hours=2)) for i in self.good_items()]
        previous = {"sections": {"landmark": {"title": {}, "items": [{"id": "x"}]}}, "whos_who": [{"key": "cm"}]}
        code, written, daily, _ = self.run_main_with_previous(
            fresh, previous, {"sections_for": c.today_ist()}, ["--publish"])
        self.assertEqual(code, 0)
        daily.assert_not_called()
        self.assertEqual(written["sections"], previous["sections"])
        self.assertEqual(written["whos_who"], previous["whos_who"])

    def test_the_first_run_of_a_day_updates_the_rolling_sections(self):
        fresh = [dict(i, published=datetime.now(c.IST) - timedelta(hours=2)) for i in self.good_items()]
        previous = {"sections": {}, "whos_who": []}
        code, _, daily, saved = self.run_main_with_previous(
            fresh, previous, {"sections_for": "2000-01-01"}, ["--publish"])
        self.assertEqual(code, 0)
        daily.assert_called_once()
        self.assertEqual(saved["sections_for"], c.today_ist())

    def test_reset_sections_always_rebuilds_them(self):
        fresh = [dict(i, published=datetime.now(c.IST) - timedelta(hours=2)) for i in self.good_items()]
        previous = {"sections": {"a": {}}, "whos_who": [{"key": "cm"}]}
        _, _, daily, _ = self.run_main_with_previous(
            fresh, previous, {"sections_for": c.today_ist()}, ["--reset-sections"])
        daily.assert_called_once()

    def test_if_stale_skips_when_already_published_today(self):
        with tempfile.TemporaryDirectory() as tmp:
            state = Path(tmp) / "state.json"
            state.write_text(json.dumps({"published_for": c.today_ist()}))
            with mock.patch.object(c, "STATE", state), mock.patch.object(c, "gather") as g:
                self.assertEqual(c.main(["--publish", "--if-stale"]), 0)
                g.assert_not_called()

    def test_if_stale_runs_when_yesterdays_state(self):
        with tempfile.TemporaryDirectory() as tmp:
            state = Path(tmp) / "state.json"
            state.write_text(json.dumps({"published_for": "2000-01-01"}))
            with mock.patch.object(c, "STATE", state):
                self.assertFalse(c.already_published_today())

    def test_missing_or_damaged_state_means_not_published(self):
        with tempfile.TemporaryDirectory() as tmp:
            state = Path(tmp) / "state.json"
            with mock.patch.object(c, "STATE", state):
                self.assertFalse(c.already_published_today())
                state.write_text("{not json")
                self.assertFalse(c.already_published_today())


if __name__ == "__main__":
    unittest.main()
