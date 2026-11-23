import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
from urllib.parse import parse_qs, urlsplit

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import constitute_client as client


class ConstituteClientTests(unittest.TestCase):
    def test_ranked_aliases_only_return_an_in_force_edition(self):
        entries = [
            {"country_id": "United_Kingdom_of_Great_Britain_and_Northern_Ireland__the",
             "id": "UK", "in_force": True, "is_draft": "false"},
            {"country_id": "Ireland", "id": "Old", "in_force": False},
            {"country_id": "Ireland", "id": "Draft", "in_force": "true", "is_draft": True},
            {"country_id": "Iceland", "id": "Iceland", "in_force": True},
        ]
        with patch.object(client, "fetch_constitutions", return_value=entries):
            result = client.resolve_peer_cons_ids(["UK", "Ireland", "Iceland"])
        self.assertEqual(result["UK"]["cons_id"], "UK")
        self.assertIsNone(result["Ireland"])
        self.assertEqual(result["Iceland"]["cons_id"], "Iceland")

    def test_offline_topic_and_request_specific_section_cache(self):
        with tempfile.TemporaryDirectory() as tmp:
            directory = Path(tmp)
            (directory / "topics.xml").write_text('''
                <topics xmlns:rdf="http://www.w3.org/1999/02/22-rdf-syntax-ns#"
                        xmlns:rdfs="http://www.w3.org/2000/01/rdf-schema#">
                    <Topic rdf:about="http://www.constituteproject.org/ontology/freecomp">
                        <rdfs:label xml:lang="es">Competencia</rdfs:label>
                        <rdfs:label xml:lang="en">Competition</rdfs:label>
                    </Topic>
                </topics>''', encoding="utf-8")
            (directory / "sec_freecomp_en_2.json").write_text('["stale"]', encoding="utf-8")

            def response(url):
                ids = parse_qs(urlsplit(url).query)["cons_id"]
                return json.dumps(ids).encode()

            with (patch.object(client, "XML_DIR", directory),
                  patch.object(client, "CACHE_DIR", directory),
                  patch.object(client, "http_get", side_effect=response) as http):
                self.assertEqual(client.fetch_topics()["freecomp"]["label"], "Competition")
                for ids in (["DK", "SI"], ["DK", "LT"], ["SI", "DK"], ["DK", "SI"]):
                    self.assertEqual(client.sections_topic_search("freecomp", ids), ids)
                self.assertEqual(http.call_count, 3)
