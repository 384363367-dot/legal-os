from __future__ import annotations

import hashlib
import json
import subprocess
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path
from xml.etree import ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "skills"
RUN = SKILLS / "legal-os-template-runtime/scripts/template_runtime.py"
CAT = SKILLS / "legal-os-template-runtime/references/template-catalog.json"
W = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
NS = {"w": W}
PLEADING_TYPES = {
    "civil-complaint",
    "civil-answer",
    "arbitration-application",
    "arbitration-answer",
    "labor-arbitration-application",
    "labor-arbitration-answer",
}


class PublicUnregisteredResolutionTests(unittest.TestCase):
    def resolve(self, catalog: Path, document_type: str, *args: str):
        return subprocess.run(
            [
                sys.executable, str(RUN), "resolve",
                "--document-type", document_type,
                "--skills-root", str(SKILLS),
                "--catalog", str(catalog),
                *args,
            ],
            capture_output=True,
            text=True,
        )

    def write_catalog(self, directory: Path, templates: list[dict]) -> Path:
        path = directory / "catalog.json"
        path.write_text(json.dumps({"templates": templates}), encoding="utf-8")
        return path

    def entry(self, path: Path, *, template_id="TEST-TEMPLATE", priority=100, digest=None, status="approved"):
        return {
            "id": template_id,
            "document_type": "civil-answer",
            "skill": "legal-os-litigation",
            "relative_path": str(path),
            "priority": priority,
            "status": status,
            "approval_state": "approved",
            "sha256": digest or hashlib.sha256(path.read_bytes()).hexdigest(),
        }

    def test_opt_in_returns_distinct_unregistered_status_without_template_claim(self):
        with tempfile.TemporaryDirectory() as temp:
            directory = Path(temp)
            catalog = self.write_catalog(directory, [])

            blocked = self.resolve(catalog, "civil-answer")
            self.assertEqual((blocked.returncode, json.loads(blocked.stdout)["status"]), (2, "TEMPLATE_REQUIRED"))

            allowed = self.resolve(catalog, "civil-answer", "--allow-unregistered")
            result = json.loads(allowed.stdout)
            self.assertEqual((allowed.returncode, result["status"]), (0, "TEMPLATE_UNREGISTERED"))
            self.assertEqual(result["reason"], "no applicable registration")
            self.assertNotIn("path", result)
            self.assertNotIn("sha256", result)
            self.assertNotIn("template_id", result)

    def test_registered_failure_states_never_become_unregistered(self):
        with tempfile.TemporaryDirectory() as temp:
            directory = Path(temp)
            source = directory / "template.docx"
            source.write_bytes(b"public synthetic template")

            candidate = self.entry(source, status="candidate")
            catalog = self.write_catalog(directory, [candidate])
            result = self.resolve(catalog, "civil-answer", "--allow-unregistered")
            self.assertEqual((result.returncode, json.loads(result.stdout)["status"]), (2, "TEMPLATE_REQUIRED"))

            bad_hash = self.entry(source, digest="0" * 64)
            catalog = self.write_catalog(directory, [bad_hash])
            result = self.resolve(catalog, "civil-answer", "--allow-unregistered")
            self.assertEqual((result.returncode, json.loads(result.stdout)["status"]), (3, "TEMPLATE_INTEGRITY_FAIL"))

            missing = self.entry(source)
            missing["relative_path"] = str(directory / "missing-template.docx")
            catalog = self.write_catalog(directory, [missing])
            result = self.resolve(catalog, "civil-answer", "--allow-unregistered")
            self.assertEqual((result.returncode, json.loads(result.stdout)["status"]), (3, "TEMPLATE_INTEGRITY_FAIL"))

            duplicate = self.entry(source, template_id="TEST-DUPLICATE")
            catalog = self.write_catalog(directory, [self.entry(source), duplicate])
            result = self.resolve(catalog, "civil-answer", "--allow-unregistered")
            self.assertEqual((result.returncode, json.loads(result.stdout)["status"]), (4, "TEMPLATE_AMBIGUOUS"))

    def test_unregistered_primary_still_validates_requested_paired_catalogue(self):
        with tempfile.TemporaryDirectory() as temp:
            directory = Path(temp)
            source = directory / "catalogue.docx"
            source.write_bytes(b"public synthetic catalogue")
            catalogue_entry = self.entry(source, template_id="TEST-CATALOGUE")
            catalogue_entry["document_type"] = "evidence-catalog"
            catalogue_entry.pop("sha256")
            catalog = self.write_catalog(directory, [catalogue_entry])

            result = self.resolve(
                catalog,
                "civil-answer",
                "--allow-unregistered",
                "--with-evidence-catalog",
            )
            payload = json.loads(result.stdout)
            self.assertEqual((result.returncode, payload["status"]), (3, "TEMPLATE_INTEGRITY_FAIL"))
            self.assertEqual(payload["required_by_document_type"], "civil-answer")

    def test_explicit_user_template_keeps_selection_priority(self):
        with tempfile.TemporaryDirectory() as temp:
            directory = Path(temp)
            source = directory / "user-template.docx"
            source.write_bytes(b"explicit user template")
            catalog = self.write_catalog(directory, [])

            result = self.resolve(
                catalog,
                "civil-answer",
                "--explicit-template", str(source),
                "--allow-unregistered",
            )
            payload = json.loads(result.stdout)
            self.assertEqual((result.returncode, payload["status"]), (0, "SELECTED"))
            self.assertEqual(payload["template_scope"], "explicit-user-template")
            self.assertEqual(payload["sha256"], hashlib.sha256(source.read_bytes()).hexdigest())


class PublicCizhiAssetTests(unittest.TestCase):
    def test_seven_catalogued_assets_have_two_character_cizhi_and_top_left_recipient(self):
        catalog = json.loads(CAT.read_text(encoding="utf-8"))
        selected = [
            item for item in catalog["templates"]
            if item.get("skill") == "legal-os-litigation"
            and item.get("document_type") in PLEADING_TYPES | {"litigation-format-guide"}
        ]
        self.assertEqual(len(selected), 7)
        self.assertEqual(
            {item["document_type"] for item in selected},
            PLEADING_TYPES | {"litigation-format-guide"},
        )

        guide_text = ""
        for item in selected:
            path = SKILLS / "legal-os-litigation" / item["relative_path"]
            with self.subTest(asset=path.name):
                self.assertEqual(hashlib.sha256(path.read_bytes()).hexdigest(), item["sha256"])
                with zipfile.ZipFile(path) as package:
                    document = ET.fromstring(package.read("word/document.xml"))
                    paragraphs = document.findall(".//w:body/w:p", NS)
                    if item["document_type"] == "litigation-format-guide":
                        guide_text = "".join(node.text or "" for node in document.findall(".//w:t", NS))
                        continue

                    texts = ["".join(node.text or "" for node in para.findall(".//w:t", NS)) for para in paragraphs]
                    indices = [index for index, text in enumerate(texts) if text == "此致"]
                    self.assertEqual(len(indices), 1)
                    index = indices[0]
                    ppr = paragraphs[index].find("w:pPr", NS)
                    indent = ppr.find("w:ind", NS) if ppr is not None else None
                    self.assertIsNotNone(indent)
                    # Two 16 pt characters are 640 twips. firstLineChars is absent when another editor saved the file.
                    self.assertIn(indent.attrib.get(f"{{{W}}}firstLine"), {"640", "641"})
                    self.assertIn(indent.attrib.get(f"{{{W}}}firstLineChars"), {None, "200"})

                    receiver_index = next(i for i in range(index + 1, len(texts)) if texts[i].strip())
                    self.assertRegex(texts[receiver_index], r"人民法院名称|仲裁机构名称|仲裁委员会名称")
                    receiver_ppr = paragraphs[receiver_index].find("w:pPr", NS)
                    receiver_style = receiver_ppr.find("w:pStyle", NS) if receiver_ppr is not None else None
                    self.assertIsNotNone(receiver_style)
                    # Editors may renumber style IDs, so resolve the style by its display name.
                    style_id = receiver_style.attrib.get(f"{{{W}}}val")
                    with zipfile.ZipFile(path) as package_styles:
                        styles = ET.fromstring(package_styles.read("word/styles.xml"))
                    names = [style.find("w:name", NS).attrib.get(f"{{{W}}}val") for style in styles.findall("w:style", NS)
                             if style.attrib.get(f"{{{W}}}styleId") == style_id]
                    self.assertEqual(names, ["Legal No Indent"])
                    self.assertIsNone(receiver_ppr.find("w:ind", NS))

        self.assertIn("“此致”单独成行时首行缩进两个汉字，下一行的受文法院、仲裁机构名称顶格不缩进", guide_text)
        self.assertNotIn("此致和落款不缩进", guide_text)
        # The guide keeps the on-demand evidence-catalogue rule from R8.
        self.assertIn("仅在用户要求或核实属于程序必需时，另行制作证据目录", guide_text)
        self.assertNotIn("成对生成", guide_text)
        self.assertNotIn("不得省略", guide_text)

    def test_registered_pleading_assets_share_the_format_a_title_body_and_margins(self):
        catalog = json.loads(CAT.read_text(encoding="utf-8"))
        selected = [item for item in catalog["templates"] if item.get("skill") == "legal-os-litigation"
                    and item.get("document_type") in PLEADING_TYPES | {"litigation-format-guide"}]
        self.assertEqual(len(selected), 7)
        for item in selected:
            path = SKILLS / "legal-os-litigation" / item["relative_path"]
            with self.subTest(asset=path.name), zipfile.ZipFile(path) as package:
                self.assertIsNone(package.testzip())
                document = package.read("word/document.xml").decode("utf-8")
                self.assertEqual(item["font_profile"], "title-fangzheng-xiaobiaosong-22pt-body-fangsong-gb2312-16pt")
                self.assertIn('w:eastAsia="方正小标宋简体"', document)
                self.assertIn('w:eastAsia="仿宋_GB2312"', document)
                margins = ET.fromstring(document.encode("utf-8")).find(".//w:pgMar", NS).attrib
                for side in ("top", "bottom", "right"):
                    self.assertEqual(margins[f"{{{W}}}{side}"], "1417", side)
                self.assertEqual(margins[f"{{{W}}}left"], "1587")


if __name__ == "__main__":
    unittest.main()
