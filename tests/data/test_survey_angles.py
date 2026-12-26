"""Only reviewed angles can replace a landmark's saved frame in a city survey."""

import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "compiler"))

import city_survey
from common import City, place_links


class SurveyAngles(unittest.TestCase):
    def setUp(self):
        self.model = dict(
            id="hall", file="landmarks/hall.bkm", name="Hall", group="building", order=1,
            center=[-79.38, 43.65], zoom=18, pitch=58, bearing=-10, altitude=16, frame=540,
        )
        self.files = {"site/city.json": "a" * 64, "site/landmarks/hall.bkm": "b" * 64}
        self.view = dict(manifest="a" * 64, mesh="b" * 64, pitch=50, bearing=15)

    def test_matching_view_changes_only_angles_in_model_and_catalog(self):
        result = city_survey.survey_view(self.model, {"hall": self.view}, self.files, "site")
        self.assertEqual(result, dict(self.model, pitch=50, bearing=15))
        self.assertEqual((self.model["pitch"], self.model["bearing"]), (58, -10))
        self.assertEqual(place_links([result]), [dict(place_links([self.model])[0], pitch=50, bearing=15)])

    def test_new_artwork_and_new_authored_views_take_precedence(self):
        self.assertIs(city_survey.survey_view(self.model, {}, self.files, "site"), self.model)
        for key in self.files:
            changed = {**self.files, key: "c" * 64}
            result = city_survey.survey_view(self.model, {"hall": self.view}, changed, "site")
            self.assertIs(result, self.model)

    def test_register_is_optional_and_cannot_move_a_model(self):
        with TemporaryDirectory() as tmp, patch.object(city_survey, "CONFIG", Path(tmp)):
            folder = Path(tmp) / "sightlines"
            folder.mkdir()
            path = folder / "sample.json"
            self.assertEqual(city_survey.survey_angles("sample"), {})
            path.write_text(json.dumps({"hall": self.view}))
            self.assertEqual(city_survey.survey_angles("sample"), {"hall": self.view})
            for change in (dict(zoom=17), dict(pitch=True), dict(pitch=90), dict(bearing=-181), dict(mesh="")):
                with self.subTest(change=change):
                    path.write_text(json.dumps({"hall": {**self.view, **change}}))
                    with self.assertRaises(ValueError):
                        city_survey.survey_angles("sample")
            with self.assertRaises(ValueError):
                city_survey.survey_angles("../sample")

    def test_region_uses_the_survey_id_and_pins_both_assets(self):
        with TemporaryDirectory() as tmp, patch.object(city_survey, "CONFIG", Path(tmp)):
            root = Path(tmp)
            assets = root / "assets"
            mesh = assets / "site" / self.model["file"]
            mesh.parent.mkdir(parents=True)
            mesh.write_bytes(b"fixture")
            source = assets / "site/city.json"
            model = dict(self.model, position=[0, 0, 0], masks=[])
            source.write_text(json.dumps(dict(id="site", origin=model["center"], landmarks=[model], attribution=[])))
            lot = dict(id="site", name="Hall", place={"id": "hall"}, replace=[])
            files = {str(f.relative_to(assets)): city_survey.sha(f) for f in (source, mesh)}
            (assets / "assets.json").write_text(
                json.dumps(dict(survey="sample", cities=[], lots=[dict(lot=lot)], files=files))
            )
            config = dict(
                id="pack-name", survey="sample", origin=model["center"], bounds=[-100] * 2 + [100] * 2,
                lots=["Hall"], regions=[],
            )
            folder = root / "sightlines"
            folder.mkdir()
            view = dict(self.view, manifest=city_survey.sha(source), mesh=city_survey.sha(mesh))
            (folder / "sample.json").write_text(json.dumps({"hall": view}))
            active = City("pack-name", config=config, cache=root / "cache", output=root / "out")
            [(saved, _)] = city_survey.regions(active, assets)
            self.assertEqual(saved, dict(model, bearing=15, pitch=50))
            self.assertEqual((active.out / model["file"]).read_bytes(), mesh.read_bytes())
            self.assertEqual(json.loads(source.read_text())["landmarks"], [model])

    def test_checked_in_views(self):
        for path in (city_survey.CONFIG / "sightlines").glob("*.json"):
            self.assertTrue(city_survey.survey_angles(path.stem))


if __name__ == "__main__":
    unittest.main()
