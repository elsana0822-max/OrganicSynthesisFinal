from pathlib import Path
from zipfile import ZipFile
import hashlib, json, re
import xml.etree.ElementTree as ET

HERE = Path(__file__).resolve().parents[1]
docx = HERE / "verification" / "docx_smoke_experiment07_v2.docx"
out = HERE / "verification" / "docx_smoke_experiment07_v2_check.json"
with ZipFile(docx) as archive:
    document = archive.read("word/document.xml").decode("utf-8")
    styles_xml = archive.read("word/styles.xml")
    styles = styles_xml.decode("utf-8")
    images = [name for name in archive.namelist() if name.startswith("word/media/")]
    all_xml = document + styles
    sizes = sorted({int(value) for value in re.findall(r'<w:sz w:val="(\d+)"', all_xml)})
    assert any("\uac00" <= char <= "\ud7a3" for char in document), "Korean text missing"
    assert document.count("<w:tbl>") == 1, "Expected one rendered Markdown table"
    assert len(images) == 1, f"Expected one embedded image, got {len(images)}"
    assert 22 in sizes, f"11 pt run/style size missing: {sizes}"
    assert "\ub9d1\uc740 \uace0\ub515" in all_xml, "East Asian font missing"
    tree = ET.fromstring(styles_xml)
    ns = {"w": "http://schemas.openxmlformats.org/wordprocessingml/2006/main"}
    style_sizes = {}
    for style_id in ("Normal", "Title", "Heading1", "Heading2", "Heading3", "Caption"):
        style = tree.find(f'.//w:style[@w:styleId="{style_id}"]', ns)
        rpr = style.find("w:rPr", ns) if style is not None else None
        size = rpr.find("w:sz", ns) if rpr is not None else None
        style_sizes[style_id] = size.attrib.get(f'{{{ns["w"]}}}val') if size is not None else None
    assert all(value == "22" for value in style_sizes.values()), f"Body/heading styles are not 11 pt: {style_sizes}"
result = {
    "status": "passed",
    "table_count": 1,
    "embedded_image_count": len(images),
    "font_sizes_half_points": sizes,
    "body_and_heading_style_sizes_half_points": style_sizes,
    "body_11pt_verified": 22 in sizes,
    "korean_text_verified": True,
    "east_asia_font_verified": True,
    "docx_sha256": hashlib.sha256(docx.read_bytes()).hexdigest(),
    "final_report": False,
    "page_count_verified": False,
}
out.write_text(json.dumps(result, ensure_ascii=True, indent=2) + "\n", encoding="utf-8")
print(json.dumps(result, ensure_ascii=True))
