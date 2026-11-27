"""Tests for the daily sections.   python3 -m unittest discover -s tool/news -v"""
import json
import sys
import tempfile
import unittest
from datetime import date, datetime, timedelta
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent))
import capsule as c  # noqa: E402
import digest as d  # noqa: E402

NOW = datetime(2026, 11, 13, 0, 1, tzinfo=c.IST)
TODAY = NOW.date()


def story(title, source="The Hindu", hours_ago=4, lang="en", scope="state"):
    it = dict(title=title, source=source, url=f"https://example.com/{abs(hash(title)) % 10**8}",
              published=NOW - timedelta(hours=hours_ago), lang=lang, scope=scope)
    code, _ = c.classify(title)
    it["category"] = code
    it["_tok"] = c.tokens(title)
    return it


def ranked_of(*rows):
    """rows: (story, publishers, score) -> the shape rank_items() returns."""
    out = {}
    for it, n, score in rows:
        out.setdefault((it["scope"], it["lang"]), []).append((score, it, n))
    return out


class Dates(unittest.TestCase):
    def test_this_year_has_no_year(self):
        self.assertEqual(d.label(date(2026, 11, 12), TODAY), {"en": "12 Nov", "hi": "12 नव."})

    def test_other_years_keep_the_year(self):
        self.assertEqual(d.label(date(2025, 1, 27), TODAY)["en"], "27 Jan 2025")
        self.assertEqual(d.label(date(2025, 1, 27), TODAY)["hi"], "27 जन. 2025")

    def test_hand_written_dates_can_be_sorted(self):
        self.assertEqual(d.seed_date("27 Jan 2025"), date(2025, 1, 27))
        self.assertEqual(d.seed_date("Jan–Feb 2025"), date(2025, 2, 28))
        self.assertEqual(d.seed_date("Mar 2026"), date(2026, 3, 15))
        self.assertEqual(d.seed_date("31 Feb 2026"), date(2026, 2, 28))  # impossible day is clamped
        self.assertEqual(d.seed_date("Since 2021"), date(2000, 1, 1))  # unreadable: sorts last

    def test_the_current_year_is_dropped_from_old_labels(self):
        self.assertEqual(d.drop_year("Oct 2026", 2026), "Oct")
        self.assertEqual(d.drop_year("19 अप्रैल 2026", 2026), "19 अप्रैल")
        self.assertEqual(d.drop_year("Apr–May 2026", 2026), "Apr–May")
        self.assertEqual(d.drop_year("27 Jan 2025", 2026), "27 Jan 2025")


class Seeds(unittest.TestCase):
    def test_the_hand_checked_items_start_every_section(self):
        s = d.seed_sections(TODAY)
        self.assertEqual(set(s), {"landmark", "economy", "events"})
        for key, items in s.items():
            self.assertGreaterEqual(len(items), 5, key)
            for i in items:
                self.assertTrue(i["text"]["en"] and i["text"]["hi"])
                self.assertRegex(i["date"], r"^\d{4}-\d{2}-\d{2}$")

    def test_a_missing_seed_file_gives_empty_sections_not_an_error(self):
        s = d.seed_sections(TODAY, seed_file="/no/such/file.json")
        self.assertEqual(s, {"landmark": [], "economy": [], "events": []})

    def test_headings_have_no_year(self):
        for key, (en, hi, cap) in d.SECTIONS.items():
            self.assertNotRegex(en, r"\d{4}")
            self.assertNotRegex(hi, r"\d{4}")


class Sections(unittest.TestCase):
    def update(self, rows, previous=None):
        return d.update_sections(previous, ranked_of(*rows), NOW)

    def test_with_nothing_new_the_last_items_stay(self):
        first, _ = self.update([])
        again, notes = self.update([], {k: v for k, v in first.items()})
        self.assertEqual(again, first)
        self.assertEqual(notes, [])
        self.assertTrue(all(len(s["items"]) >= 5 for s in again.values()))

    def test_a_new_scheme_story_goes_to_economy_at_the_top(self):
        s = story("Uttarakhand approves new compensation scheme for flood victims", source="PTI")
        out, notes = self.update([(s, 3, 12.0)])
        top = out["economy"]["items"][0]
        self.assertEqual(top["text"]["en"], s["title"])
        self.assertEqual(top["label"]["en"], "12 Nov")  # published last evening
        self.assertEqual(top["source"], "PTI")
        self.assertTrue(top["url"].startswith("https://"))
        self.assertEqual(len(notes), 1)

    def test_a_story_in_many_papers_is_a_landmark(self):
        s = story("Uttarakhand High Court strikes down state order on land use")
        out, _ = self.update([(s, 5, 14.0)])
        self.assertEqual(out["landmark"]["items"][0]["text"]["en"], s["title"])

    def test_the_same_story_is_not_added_to_a_second_section(self):
        s = story("Uttarakhand approves new compensation scheme for flood victims")
        first, _ = self.update([(s, 3, 12.0)])
        # the same story now looks like an event to the rules; it must not appear twice
        again, notes = self.update([(dict(s, category="culture"), 2, 9.0)], first)
        self.assertEqual(notes, [])

    def test_old_news_items_are_removed_when_the_rules_now_reject_them(self):
        first, _ = self.update([])
        first["events"]["items"].insert(0, {"id": "old", "date": "2026-11-10", "label": {"en": "10 Nov", "hi": "10 नव."},
                                            "text": {"hi": "उत्तराखंड दिनभर, 10 बड़ी खबरें: केदारनाथ के कपाट बंद"},
                                            "source": "Bhaskar", "url": "https://example.com/roundup"})
        cleaned, _ = self.update([], first)
        self.assertNotIn("old", [i["id"] for i in cleaned["events"]["items"]])

    def test_hand_checked_items_are_never_removed(self):
        first, _ = self.update([])
        again, _ = self.update([], first)
        seeds = [i["id"] for sec in first.values() for i in sec["items"] if i["id"].startswith("seed-")]
        kept = [i["id"] for sec in again.values() for i in sec["items"]]
        self.assertTrue(all(x in kept for x in seeds))

    def test_hindi_relief_money_stories_go_to_economy(self):
        s = story("उत्तराखंड में आपदा प्रभावितों को बड़ी राहत, राहत राशि बढ़ाई गई", source="Jagran", lang="hi")
        out, _ = self.update([(s, 2, 10.0)])
        self.assertEqual(out["economy"]["items"][0]["text"], {"hi": s["title"]})

    def test_pilgrimage_news_goes_to_events(self):
        s = story("Kedarnath Yamunotri Dham portals close for winter season")
        out, _ = self.update([(s, 2, 9.0)])
        self.assertIn(s["title"], [i["text"].get("en") for i in out["events"]["items"]])

    def test_routine_news_is_left_out(self):
        rows = [(story("Uttarakhand transfers 10 IAS 20 PCS officers", source="PTI"), 9, 20.0),
                (story("KGBV recruitment 2026 out for 132 vacancies"), 3, 12.0),
                (story("Uttarakhand boxer wins national medal and award"), 3, 12.0)]
        out, notes = self.update(rows)
        self.assertEqual(notes, [])

    def test_national_stories_are_not_added(self):
        s = story("Union Cabinet approves new scheme", scope="national")
        out, notes = self.update([(s, 5, 15.0)])
        self.assertEqual(notes, [])

    def test_weak_single_source_stories_are_left_out(self):
        s = story("Uttarakhand village holds small fair", source="Local Paper")
        _, notes = self.update([(s, 1, 6.5)])
        self.assertEqual(notes, [])

    def test_the_same_story_is_not_added_twice(self):
        s = story("Uttarakhand approves new compensation scheme for flood victims")
        first, _ = self.update([(s, 3, 12.0)])
        again, notes = self.update([(s, 3, 12.0)], first)
        self.assertEqual(notes, [])
        self.assertEqual(sum(1 for i in again["economy"]["items"] if i["text"].get("en") == s["title"]), 1)

    def test_a_rewording_of_an_old_seed_is_not_added(self):
        s = story("Minority Education Authority replaces Madrasa Board system in Uttarakhand", source="PTI")
        _, notes = self.update([(s, 3, 12.0)])
        self.assertEqual(notes, [])

    def test_at_most_three_new_items_per_section_per_night(self):
        titles = ["Apple orchard growers get cheaper loans under new state scheme",
                  "Tea garden revival policy cleared for Champawat and Bageshwar",
                  "Wool weavers of Pithoragarh offered grant for new looms",
                  "Honey farmers receive subsidy for beekeeping boxes",
                  "Tunnel project near Mussoorie gets Rs 800 crore sanction",
                  "Dairy units in Udham Singh Nagar offered electricity concession policy"]
        rows = [(story(t), 3, 12.0 - i) for i, t in enumerate(titles)]
        _, notes = self.update(rows)
        self.assertEqual(len(notes), d.MAX_NEW_PER_SECTION)

    def test_each_section_keeps_only_its_newest_items(self):
        out, _ = self.update([])
        for key, (_, _, cap) in d.SECTIONS.items():
            self.assertLessEqual(len(out[key]["items"]), cap)
        many = {"economy": {"items": [{"id": f"x{i}", "date": f"2026-0{1 + i % 9}-01", "label": {"en": "x", "hi": "x"},
                                      "text": {"en": f"Old item number {i} about nothing in particular"}}
                                     for i in range(30)]}}
        trimmed, _ = d.update_sections(many, {}, NOW)
        self.assertEqual(len(trimmed["economy"]["items"]), d.SECTIONS["economy"][2])
        dates = [i["date"] for i in trimmed["economy"]["items"]]
        self.assertEqual(dates, sorted(dates, reverse=True))

    def test_hindi_stories_are_kept_in_hindi(self):
        s = story("उत्तराखंड सरकार ने किसानों के लिए नई योजना को दी मंजूरी", source="Amar Ujala", lang="hi")
        out, _ = self.update([(s, 3, 12.0)])
        item = out["economy"]["items"][0]
        self.assertEqual(item["text"], {"hi": s["title"]})  # no invented English
        self.assertEqual(item["label"]["hi"], "12 नव.")


class WhoIsWho(unittest.TestCase):
    def test_names_are_cleaned(self):
        self.assertEqual(d.clean_name("Dr Dhal Singh Bisen"), "Dhal Singh Bisen")
        self.assertEqual(d.clean_name("Pushkar Dhami's"), "Pushkar Dhami")
        self.assertEqual(d.clean_name("Anand Bardhan Says"), "Anand Bardhan")
        self.assertEqual(d.clean_name("Justice Manoj Gupta"), "Manoj Gupta")

    def test_short_and_long_forms_are_one_person(self):
        self.assertTrue(d.same_person("Pushkar Dhami", "Pushkar Singh Dhami"))
        self.assertFalse(d.same_person("Pushkar Singh Dhami", "Harish Rawat"))
        self.assertFalse(d.same_person("Dhami", "Pushkar Singh Dhami"))  # one word is not enough

    def test_counting_names_next_to_the_office(self):
        heads = [("Chief Secretary Radha Raturi reviews flood relief", "A"),
                 ("Chief Secretary Radha Raturi orders probe", "B"),
                 ("Uttarakhand Chief Secretary Radha Raturi on roads", "C"),
                 ("Chief Secretary Anand Bardhan retires", "A"),
                 ("Cabinet meets today", "D")]
        stats = d.count_names(heads, "Chief Secretary")
        self.assertEqual(stats["Radha Raturi"], (3, 3))
        self.assertEqual(stats["Anand Bardhan"], (1, 1))

    def test_the_other_states_office_holder_is_ignored(self):
        heads = [("Speaker Om Birla visits temple", "A"), ("Speaker Om Birla in Lok Sabha", "B"),
                 ("Speaker Om Birla says", "C")]
        self.assertEqual(d.count_names(heads, "Speaker", r"Uttarakhand|Dehradun"), {})

    def test_a_clear_leader_needs_enough_evidence(self):
        self.assertEqual(d.leader({"A B": (3, 2)}), "A B")
        self.assertIsNone(d.leader({"A B": (2, 2)}))  # too few mentions (boundary 2/3)
        self.assertIsNone(d.leader({"A B": (5, 1)}))  # one publisher only (boundary 1/2)
        self.assertIsNone(d.leader({"A B": (6, 3), "C D": (4, 3)}))  # not clear: 60%
        self.assertEqual(d.leader({"A B": (7, 3), "C D": (3, 2)}), "A B")  # exactly 70%
        self.assertIsNone(d.leader({}))

    def evidence(self, **kw):
        return {k: None for k, *_ in d.OFFICES} | kw

    def test_nothing_found_keeps_everyone_and_marks_them_checked(self):
        who, pending, notes = d.update_whos_who(None, self.evidence(), {}, TODAY)
        self.assertEqual([w["key"] for w in who], ["governor", "chief_minister"])
        self.assertTrue(all(w["checked"] == "2026-11-13" for w in who))
        self.assertEqual((pending, notes), ({}, []))

    def test_the_same_person_confirms_the_entry(self):
        who, pending, _ = d.update_whos_who(None, self.evidence(governor="Dhal Singh Bisen"), {"governor": {"name": "X Y", "first_seen": "2026-11-01"}}, TODAY)
        self.assertEqual(who[0]["name"]["en"], "Dr. Dhal Singh Bisen")
        self.assertNotIn("governor", pending)  # a stale doubt is cleared

    def test_a_new_name_waits_for_a_second_night(self):
        ev = self.evidence(governor="Rajiv Kumar Sharma")
        who, pending, notes = d.update_whos_who(None, ev, {}, TODAY)
        self.assertEqual(who[0]["name"]["en"], "Dr. Dhal Singh Bisen")  # unchanged
        self.assertEqual(pending["governor"]["name"], "Rajiv Kumar Sharma")
        self.assertIn("waiting for a second night", notes[0])
        # the same night again changes nothing
        who2, pending2, _ = d.update_whos_who(None, ev, pending, TODAY)
        self.assertEqual(who2[0]["name"]["en"], "Dr. Dhal Singh Bisen")
        # the next night confirms it
        tomorrow = TODAY + timedelta(days=1)
        who3, pending3, notes3 = d.update_whos_who(who2, ev, pending2, tomorrow)
        self.assertEqual(who3[0]["name"]["en"], "Rajiv Kumar Sharma")
        self.assertEqual(who3[0]["checked"], tomorrow.isoformat())
        self.assertEqual(pending3, {})
        self.assertIn("is now Rajiv Kumar Sharma", notes3[0])

    def test_a_different_name_the_next_night_restarts_the_wait(self):
        _, pending, _ = d.update_whos_who(None, self.evidence(governor="Rajiv Kumar Sharma"), {}, TODAY)
        tomorrow = TODAY + timedelta(days=1)
        who, pending2, _ = d.update_whos_who(None, self.evidence(governor="Other Person Name"), pending, tomorrow)
        self.assertEqual(who[0]["name"]["en"], "Dr. Dhal Singh Bisen")
        self.assertEqual(pending2["governor"]["first_seen"], tomorrow.isoformat())

    def test_a_new_office_is_added_after_two_nights(self):
        ev = self.evidence(chief_secretary="Radha Raturi")
        who, pending, _ = d.update_whos_who(None, ev, {}, TODAY)
        self.assertEqual(len(who), 2)
        who, pending, _ = d.update_whos_who(who, ev, pending, TODAY + timedelta(days=1))
        cs = [w for w in who if w["key"] == "chief_secretary"][0]
        self.assertEqual(cs["name"]["en"], "Radha Raturi")
        self.assertEqual(cs["office"]["hi"], "मुख्य सचिव")

    def test_a_known_hindi_spelling_is_used_when_available(self):
        ev = self.evidence(governor="Gurmit Singh")
        who, pending, _ = d.update_whos_who(None, ev, {}, TODAY)
        who, _, _ = d.update_whos_who(who, ev, pending, TODAY + timedelta(days=1))
        self.assertEqual(who[0]["name"]["hi"], "गुरमीत सिंह")

    def test_failed_lookups_never_change_anything(self):
        def boom(url):
            raise RuntimeError("down")
        found = d.gather_office_evidence(boom)
        self.assertTrue(all(v is None for v in found.values()))


class Together(unittest.TestCase):
    def test_the_capsule_gets_both_new_parts_and_pending_is_saved(self):
        with tempfile.TemporaryDirectory() as tmp, mock.patch.object(c, "STATE", Path(tmp) / "state.json"):
            cap = {}
            ev = {k: None for k, *_ in d.OFFICES} | {"governor": "Rajiv Kumar Sharma"}
            notes = d.add_daily_sections(cap, {}, NOW, None, {}, evidence=ev)
            self.assertEqual(set(cap), {"sections", "whos_who"})
            self.assertEqual(set(cap["sections"]), {"landmark", "economy", "events"})
            self.assertEqual(c.load_state()["pending_whos_who"]["governor"]["name"], "Rajiv Kumar Sharma")
            self.assertTrue(any("daily sections" in n for n in notes))
            json.dumps(cap, ensure_ascii=False)

    def test_yesterdays_capsule_is_the_starting_point(self):
        with tempfile.TemporaryDirectory() as tmp, mock.patch.object(c, "STATE", Path(tmp) / "state.json"):
            first = {}
            d.add_daily_sections(first, {}, NOW, None, {}, evidence={})
            first["sections"]["economy"]["items"][0]["text"]["en"] = "Marker text kept from yesterday"
            second = {}
            d.add_daily_sections(second, {}, NOW + timedelta(days=1), first, {}, evidence={})
            texts = [i["text"].get("en") for i in second["sections"]["economy"]["items"]]
            self.assertIn("Marker text kept from yesterday", texts)


if __name__ == "__main__":
    unittest.main()
