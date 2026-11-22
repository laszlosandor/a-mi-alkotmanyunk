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
