import hashlib
import json
import unittest
from pathlib import Path
from zipfile import ZipFile


ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills" / "legal-os-correspondence"
CATALOG = ROOT / "skills" / "legal-os-template-runtime" / "references" / "template-catalog.json"

TEMPLATES = (
    "律师函_标准模板.docx",
    "催款及履约通知函_标准模板.docx",
    "回复函_标准模板.docx",
    "情况说明_标准模板.docx",
)
FORMAT_GUIDE = SKILL / "assets" / "templates" / "正式函件标准格式说明.docx"


class CorrespondenceV0814Tests(unittest.TestCase):
    def test_four_generic_templates_omit_opening_metadata_table(self):
        for name in TEMPLATES:
            with self.subTest(name=name), ZipFile(SKILL / "assets" / "templates" / name) as archive:
                document_xml = archive.read("word/document.xml")
            self.assertNotIn(b"<w:tbl", document_xml)

    def test_catalog_hashes_match_the_four_updated_templates(self):
        catalog = json.loads(CATALOG.read_text(encoding="utf-8"))
        entries = {
            entry["relative_path"]: entry
            for entry in catalog["templates"]
            if entry.get("skill") == "legal-os-correspondence"
        }
        for name in TEMPLATES:
            relative = f"assets/templates/{name}"
            with self.subTest(name=name):
                self.assertIn(relative, entries)
                actual = hashlib.sha256((SKILL / relative).read_bytes()).hexdigest()
                self.assertEqual(entries[relative]["sha256"], actual)

    def test_format_guide_matches_the_updated_correspondence_boundary(self):
        with ZipFile(FORMAT_GUIDE) as archive:
            document_xml = archive.read("word/document.xml")
        self.assertIn("四份通用标准函件不设置首页字段表".encode("utf-8"), document_xml)
        self.assertIn("“此致”单独成行时首行缩进两个汉字".encode("utf-8"), document_xml)


if __name__ == "__main__":
    unittest.main()
