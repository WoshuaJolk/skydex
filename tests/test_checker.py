import io
import sys
import re
import shlex
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import patch

import yaml

from scripts import chart, check_finding as checker


class ChartCommandTests(unittest.TestCase):
    ENTRY = "---\nid: a\nviewer: figure\nviewer_data:\n  highlights:\n    - label: keep\n  plot:\n    old: 1\nname: B\n---\nBody\n"

    def run_chart(self, table: str, *args: str, entry: str | None = None):
        with tempfile.TemporaryDirectory() as d:
            e, c = Path(d) / "e.md", Path(d) / "d.csv"
            e.write_text(entry or self.ENTRY)
            c.write_text(table)
            with redirect_stdout(io.StringIO()) as out:
                chart.main([str(e), str(c), *args])
                once = e.read_text()
                chart.main([str(e), str(c), *args])
            self.assertEqual(once, e.read_text())
            return yaml.safe_load(once.split("---\n")[1]), once, out.getvalue()

    def test_writes_chart_and_keeps_the_rest(self):
        meta, text, _ = self.run_chart("t,v,s\n1,2.5,0.1\n2,,0.1\n3,4,0.2\n", "--x", "t=Year", "--y", "v=Depth (m)", "--err", "s")
        self.assertEqual(meta["viewer"], "data-plot")
        self.assertEqual(meta["viewer_data"]["highlights"], [{"label": "keep"}])
        self.assertEqual(meta["viewer_data"]["plot"]["x_label"], "Year")
        self.assertEqual(meta["viewer_data"]["plot"]["series"][0]["points"], [[1, 2.5, 0.1], [3, 4, 0.2]])
        self.assertNotIn("old", meta["viewer_data"]["plot"])
        self.assertEqual(meta["name"], "B")
        self.assertTrue(text.endswith("---\nBody\n"))

    def test_groups_lines_and_empty_viewer_data(self):
        meta, _, _ = self.run_chart("t,v,g\n1,2,b\n2,3,c\n3,4,b\n", "--x", "t", "--y", "v", "--by", "g", entry="---\nid: a\nviewer_data: {}\n---\n")
        self.assertEqual([s["label"] for s in meta["viewer_data"]["plot"]["series"]], ["b", "c"])
        meta, _, _ = self.run_chart("t,v,m\n2,3,9\n1,2,8\n", "--x", "t", "--y", "v", "--line", "m=Model")
        self.assertEqual(meta["viewer_data"]["plot"]["series"][1], {"label": "Model", "style": "line", "points": [[1, 8], [2, 9]]})

    def linked(self, d, head="reproduce:\n  files: []\n"):
        """An entry with a chart made by the real command."""
        root = Path(d)
        (root / "findings").mkdir()
        entry = root / "findings" / "a.md"
        entry.write_text("---\nid: a\n" + head + "name: B\n---\n")
        (root / "d.csv").write_text("t,v,m\n1,2.5,1\n2,4,2\n3,7,3\n")
        with redirect_stdout(io.StringIO()):
            chart.main([str(entry), str(root / "d.csv"), "--x", "t", "--y", "v", "--line", "m"])
        return root, entry

    def problems(self, root, entry, change=lambda meta: None):
        meta = yaml.safe_load(entry.read_text().split("---\n")[1])
        change(meta)
        with patch.object(checker, "REPO_ROOT", root):
            return checker.check_chart_source(meta, meta["viewer_data"]["plot"])

    def test_chart_is_rebuilt_from_its_attached_file(self):
        with tempfile.TemporaryDirectory() as d:
            root, entry = self.linked(d)
            errs, note = self.problems(root, entry)
            self.assertEqual(errs, [])
            self.assertIn("every point matches", note)
            plot = lambda m: m["viewer_data"]["plot"]
            for change, words in (
                (lambda m: plot(m)["series"][0]["points"][1].__setitem__(1, 5), "does not match"),
                (lambda m: plot(m)["series"][0]["points"].pop(), "does not match"),
                (lambda m: plot(m)["series"].pop(), "does not match"),
                (lambda m: plot(m)["made_from"].__setitem__("x", "nope"), "cannot be rebuilt"),
                (lambda m: plot(m)["made_from"].__setitem__("file", "findings/code/a/../b/d.csv"), "must be a CSV"),
                (lambda m: m.pop("reproduce"), "reproduce.files"),
            ):
                errs, _ = self.problems(root, entry, change)
                self.assertTrue(errs and words in errs[0], (words, errs))
            relabel = lambda m: plot(m)["series"][0].__setitem__("label", "Better words")
            self.assertEqual(self.problems(root, entry, relabel)[0], [])
            (root / "findings/code/a/d.csv").write_text("t,v,m\n1,2.5,1\n2,9,2\n3,7,3\n")
            self.assertIn("does not match", self.problems(root, entry)[0][0])
            (root / "findings/code/a/d.csv").unlink()
            self.assertIn("missing", self.problems(root, entry)[0][0])

    def test_chart_without_a_file_is_only_noted(self):
        self.assertEqual(checker.check_chart_source({"id": "a"}, {"series": []})[0], [])
        self.assertIn("not linked", checker.check_chart_source({"id": "a"}, {"series": []})[1])

    def test_file_is_listed_in_every_layout(self):
        for head in ("", "reproduce:\n  command: null # x\n  files: []\n  #  - path: c.py\n  repo: null\n", "reproduce:\n  files:\n    - path: c.py\n      label: Code\n  repo: null\n", "reproduce:\n  files:\n  - path: c.py\n    label: Code\n"):
            with tempfile.TemporaryDirectory() as d:
                root, entry = self.linked(d, head)
                meta = yaml.safe_load(entry.read_text().split("---\n")[1])
                self.assertEqual([f["path"] for f in meta["reproduce"]["files"]], ["findings/code/a/d.csv"] + (["c.py"] if "Code" in head else []))
                self.assertEqual(self.problems(root, entry)[0], [])

    def test_withheld_find_keeps_its_file_private(self):
        with tempfile.TemporaryDirectory() as d:
            root, entry = self.linked(d, "location: withheld\n")
            self.assertNotIn("made_from", entry.read_text())
            self.assertFalse((root / "findings/code").exists())

    def guide(self):
        return next(Path(checker.REPO_ROOT).glob("report-*-discovery.md")).read_text(encoding="utf-8")

    def test_the_guides_own_chart_example_works(self):
        text = self.guide().split("#### A. A chart")[1]
        data = re.search(r"```csv\n(.*?)```", text, re.S)[1]
        command = shlex.split(re.search(r"```bash\npython3 scripts/chart.py (.*?)\n```", text, re.S)[1])
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            (root / "findings").mkdir()
            entry = root / "findings" / "a.md"
            entry.write_text("---\nid: a\nviewer: figure\n---\n")
            (root / "data.csv").write_text(data)
            with redirect_stdout(io.StringIO()):
                chart.main([str(entry), str(root / "data.csv"), *command[2:]])
            self.assertEqual(self.problems(root, entry)[0], [])

    def test_the_guides_own_examples_are_valid(self):
        text = self.guide().split("### Make the graphic")[1].split("#### Check the graphic")[0]
        shown = set()
        for block in re.findall(r"```yaml\n(.*?)```", text, re.S):
            meta = yaml.safe_load(block)
            data = meta.get("viewer_data") or {}
            shown.add(meta.get("viewer"))
            for field, x, y in (("earth_map", "lon", "lat"), ("sky_map", "ra", "dec")):
                if field in data:
                    self.assertEqual(checker.check_map(data[field], x, y), [])
        for viewer in shown - {None}:
            self.assertIn(viewer, getattr(checker, "VALID_VIEWERS", None) or checker.VIEWER_REQUIRED_FIELDS)

    def test_map_with_other_field_names_is_rejected(self):
        self.assertIn("spelled that way", checker.check_map({"points": [{"ra_deg": 1, "dec_deg": 2}]}, "ra", "dec")[0])
        self.assertTrue(checker.check_map({"footprints": [{"lat_min": 1}]}, "lon", "lat"))
        self.assertTrue(checker.check_map({}, "lon", "lat"))
        self.assertTrue(checker.check_map(None, "lon", "lat"))

    def test_new_charts_need_a_file(self):
        plot = {"series": []}
        for date, wrong in (("2026-12-31", False), ("2027-01-01", True), (None, False), ("YYYY-MM-DD", False)):
            self.assertEqual(bool(checker.check_chart_source({"id": "a", "known_check": {"date": date}}, plot)[0]), wrong, date)
        self.assertTrue(checker.check_chart_source({"id": "a", "parent": "p", "date": "2027-02-01"}, plot)[0])
        self.assertEqual(checker.check_chart_source({"id": "a", "known_check": {"date": "2027-02-01"}}, plot, hidden=True)[0], [])

    def test_chart_on_a_follow_up(self):
        for place, linked in (("public", True), ("withheld", False)):
            with tempfile.TemporaryDirectory() as d:
                root = Path(d)
                (root / "findings/followups/p").mkdir(parents=True)
                (root / "findings/p.md").write_text(f"---\nid: p\nlocation: {place}\n---\n")
                entry = root / "findings/followups/p/s.md"
                entry.write_text("---\nparent: p\nid: s\n---\n")
                (root / "d.csv").write_text("t,v\n1,2\n2,4\n")
                with redirect_stdout(io.StringIO()):
                    chart.main([str(entry), str(root / "d.csv"), "--x", "t", "--y", "v"])
                self.assertNotIn("viewer:", entry.read_text())
                self.assertEqual((root / "findings/followups/p/code/s/d.csv").is_file(), linked)
                self.assertEqual("made_from" in entry.read_text(), linked)
                if linked:
                    self.assertEqual(self.problems(root, entry)[0], [])

    def test_says_when_it_thins_or_drops(self):
        meta, _, out = self.run_chart("t,v\n" + "".join(f"{i},{i % 7}\n" for i in range(4000)), "--x", "t", "--y", "v")
        self.assertEqual(len(meta["viewer_data"]["plot"]["series"][0]["points"]), 1500)
        self.assertIn("1500 of 4000", out)

    def test_wrong_column_names_the_real_ones(self):
        with self.assertRaises(SystemExit) as e:
            self.run_chart("t,v\n1,2\n", "--x", "time", "--y", "v")
        self.assertIn("t, v", str(e.exception))


class CheckerTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.findings = self.root / "findings"
        self.findings.mkdir()
        self.enterContext(patch.multiple(checker, REPO_ROOT=self.root, FINDINGS_DIR=self.findings))

    def write(self, slug, **fields):
        path = self.findings / (slug + ".md")
        meta = dict(id=slug, kind="test", discoverer="@demo", claim="Test", short_description="Test")
        meta.update(fields)
        path.write_text("---\n" + yaml.safe_dump(meta) + "---\n")
        return path

    def check(self, *paths):
        output = io.StringIO()
        with patch.object(sys, "argv", ["check", "--offline", *map(str, paths)]), redirect_stdout(output):
            result = checker.main()
        return result, output.getvalue()

    def test_parse_once_per_run_and_keep_matches(self):
        self.write("one", identifiers=["TIC 123456"], coords=dict(ra_deg=359.9, dec_deg=0))
        self.write("two", identifiers={"tic": 123456}, moving=True, coords=dict(ra_deg=0.1, dec_deg=0))
        with patch.object(checker, "parse_frontmatter", wraps=checker.parse_frontmatter) as parse:
            result, out = self.check()
            self.assertEqual(parse.call_count, 2)
        self.assertEqual(result, 0)
        self.assertEqual(out.count("sky proximity"), 2)
        self.assertEqual(out.count("shared identifier"), 2)
        self.write("two", id="ONE")
        result, out = self.check()
        self.assertEqual(result, 1)
        self.assertIn("duplicate", out)

    def test_orbit_batches(self):
        orbit = dict(a=43, e=0.2, i=7, node=50, peri=20)
        csv = self.findings / "batch.csv"
        csv.write_text("a_au,e,i_deg,node_deg,peri_deg\n43,0.2,7,50,20\n")
        (self.findings / "batch.json").write_text('[{"a":43,"e":0.2,"i":7,"node":50,"peri":20}]')
        for data in [
            dict(orbits=[orbit]), dict(orbits_file="findings/batch.csv"),
            dict(orbits_file="findings/batch.json"),
            dict(el=dict(orbit, M0=60, n=0.1, epoch=2450000), obs_jd=[2450001, 2450002]),
            dict(dots=[[30, 10], [20, 30, 40], {"x": 1, "y": 2, "z": 3}]),
        ]:
            self.write("batch", viewer="solar-orbit", viewer_data=data)
            result, output = self.check()
            self.assertEqual(result, 0, output)

    def test_invalid_orbits(self):
        (self.findings / "bad.csv").write_text("a,e,i,node,peri\n43,nan,7,50,20\n")
        for data in [
            dict(el={}, obs_jd="bad"), dict(orbits=[]), dict(orbits_file="findings/missing.csv"),
            dict(orbits_file="findings/bad.csv"), dict(dots=[[12, 91]]),
        ]:
            self.write("batch", viewer="solar-orbit", viewer_data=data)
            self.assertEqual(self.check()[0], 1)

    def test_coordinates_and_plot_rows(self):
        self.write("demo", viewer="sky-cutout", coords=dict(ra_deg=25, dec_deg=117))
        self.assertEqual(self.check()[0], 1)
        for points, expected in [([[1, 2], [2, 3, 0.4]], 0), (["nonsense"], 1),
                                 ([[1, float("nan")]], 1), ([[True, 2]], 1)]:
            self.write("demo", viewer="graph", plot={"series": [{"label": "Demo", "points": points}]})
            self.assertEqual(self.check()[0], expected)


class CatalogTests(unittest.TestCase):
    def test_host_kind_and_nearby_galaxy(self):
        self.assertFalse(checker.is_host_star_finding({"kind": "hypervelocity-and-runaway-stars"}))
        self.assertTrue(checker.is_host_star_finding({"kind": "rv_candidate"}))
        for otype, dec, expected in [("G", 0.007, "MATCH_FOUND"), ("*", 0, "HOST_CATALOGUED")]:
            data = f"main_id,otype,ra,dec\nExample,{otype},0,{dec}\n"
            with patch.object(checker, "http_get_text", return_value=data):
                self.assertEqual(checker.check_simbad(0, 0, host_star_claim=True)[0], expected)

    def test_fourth_companion_visible(self):
        data = "main_id,otype,ra,dec\na,*,0,0\nb,*,0,.001\nc,*,0,.002\nd,EB*,0,.003\n"
        with patch.object(checker, "http_get_text", return_value=data):
            status, detail = checker.check_simbad(0, 0, host_star_claim=True)
        self.assertEqual(status, "MATCH_FOUND")
        self.assertIn("EB*", detail)

    def test_gaia_requires_complete_search(self):
        header = "source_id,ra,dec\n"
        for data in ["", "<html>error</html>", header + "1,2\n",
                     header + "".join(f"{n},0,0\n" for n in range(101))]:
            with patch.object(checker, "http_get_text", return_value=data):
                self.assertEqual(checker.check_gaia_dr4_exoplanets(0, 0)[0], "UNAVAILABLE")
        with patch.object(checker, "http_get_text", return_value=header):
            self.assertEqual(checker.check_gaia_dr4_exoplanets(0, 0)[0], "CLEAR")

    def test_sixth_gaia_source(self):
        from urllib.parse import unquote_plus
        cone = "source_id,ra,dec\n" + "".join(f"{n},0,0\n" for n in range(1, 7))
        planets = "source_id,gaia_candidate_id,gaia_confirmed_id,solution_type\n6,demo,,orbit\n"
        with patch.object(checker, "http_get_text", side_effect=[cone, planets]) as get:
            self.assertEqual(checker.check_gaia_dr4_exoplanets(0, 0)[0], "MATCH_FOUND")
            self.assertIn("IN (1, 2, 3, 4, 5, 6)", unquote_plus(get.call_args.args[0]))
