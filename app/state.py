import re

ASSET_KEYS = ["long_form", "script", "blog", "sources"]

ASSET_LABELS = {
    "long_form": "Long-form explanation",
    "script": "Script",
    "blog": "Blog post",
    "sources": "Sources sheet",
}

ASSET_FILENAMES = {
    "long_form": "long_form.docx",
    "script": "script.md",
    "blog": "blog.md",
    "sources": "sources.xlsx",
}

WORKING_STAGES = {"queued", "generating"}


def slugify(title):
    slug = re.sub(r"[^a-z0-9]+", "-", title.strip().lower()).strip("-")
    return slug or "problem"


def new_status(slug, title, checklist, reference_image_path):
    assets = {}
    for key in ASSET_KEYS:
        if checklist.get(key):
            assets[key] = {
                "status": "pending",
                "file": f"runs/{slug}/{ASSET_FILENAMES[key]}",
                "feedback": None,
            }
    return {
        "title": title,
        "checklist": checklist,
        "reference_image": reference_image_path,
        "stage": "queued",
        "assets": assets,
        "brief": None,
        "canva_folder": {"attempted": False, "created": False, "note": None},
    }


def enabled_assets(status):
    return [key for key in ASSET_KEYS if key in status["assets"]]


def all_assets_ready(status):
    keys = enabled_assets(status)
    return bool(keys) and all(status["assets"][k]["status"] == "ready" for k in keys)
