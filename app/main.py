import os

from flask import Flask, abort, jsonify, redirect, render_template, request, url_for

from app.github_store import GitHubStore
from app.state import (
    ASSET_FILENAMES,
    ASSET_KEYS,
    ASSET_LABELS,
    WORKING_STAGES,
    all_assets_ready,
    enabled_assets,
    new_status,
    slugify,
)

app = Flask(__name__)


def get_store():
    return GitHubStore()


def status_path(slug):
    return f"runs/{slug}/status.json"


def github_file_url(path):
    repo = os.environ.get("GITHUB_REPO", "")
    branch = os.environ.get("GITHUB_BRANCH", "main")
    return f"https://github.com/{repo}/blob/{branch}/{path}"


def unique_slug(store, title):
    base = slugify(title)
    slug = base
    n = 2
    while store.read_bytes(status_path(slug))[0] is not None:
        slug = f"{base}-{n}"
        n += 1
    return slug


@app.route("/")
def index():
    return render_template("form.html", asset_labels=ASSET_LABELS, asset_keys=ASSET_KEYS)


@app.route("/submit", methods=["POST"])
def submit():
    title = request.form.get("title", "").strip()
    if not title:
        abort(400, "A problem title is required.")

    checklist = {key: (key in request.form.getlist("outputs")) for key in ASSET_KEYS}
    if not any(checklist.values()):
        abort(400, "Select at least one output.")

    store = get_store()
    slug = unique_slug(store, title)

    reference_image_path = None
    image = request.files.get("reference_image")
    if image and image.filename:
        ext = os.path.splitext(image.filename)[1] or ".png"
        reference_image_path = f"runs/{slug}/inputs/reference{ext}"
        store.write_bytes(reference_image_path, image.read(), f"Add reference image for {title}")

    status = new_status(slug, title, checklist, reference_image_path)
    store.write_json(status_path(slug), status, f"Queue run: {title}")

    return redirect(url_for("run_page", slug=slug))


@app.route("/runs/<slug>")
def run_page(slug):
    store = get_store()
    status, _ = store.read_json(status_path(slug))
    if status is None:
        abort(404)

    if status["stage"] in WORKING_STAGES:
        return render_template(
            "working.html", slug=slug, title=status["title"],
            message="Creating your outputs. The pipeline checks in once an hour, "
                     "so this can take up to an hour to start showing results.",
        )
    if status["stage"] == "brief_pending":
        return render_template(
            "working.html", slug=slug, title=status["title"],
            message="All assets approved. Generating your Claude Design brief, "
                     "again this runs on an hourly check-in so it can take up to an hour.",
        )
    if status["stage"] == "review":
        assets = [
            {
                "key": key,
                "label": ASSET_LABELS[key],
                "filename": ASSET_FILENAMES[key],
                "url": github_file_url(status["assets"][key]["file"]),
                **status["assets"][key],
            }
            for key in enabled_assets(status)
        ]
        return render_template("review.html", slug=slug, title=status["title"], assets=assets)
    if status["stage"] == "design_ready":
        brief_text = None
        if status.get("brief"):
            brief_text, _ = store.read_text(status["brief"])
        return render_template(
            "brief.html", slug=slug, title=status["title"],
            brief_text=brief_text, canva_folder=status.get("canva_folder"),
        )
    abort(500, f"Unknown stage: {status['stage']}")


@app.route("/runs/<slug>/status.json")
def run_status_json(slug):
    store = get_store()
    status, _ = store.read_json(status_path(slug))
    if status is None:
        abort(404)
    return jsonify(status)


@app.route("/runs/<slug>/assets/<asset>/approve", methods=["POST"])
def approve_asset(slug, asset):
    if asset not in ASSET_KEYS:
        abort(404)
    store = get_store()
    status, _ = store.read_json(status_path(slug))
    if status is None or asset not in status["assets"]:
        abort(404)

    status["assets"][asset]["status"] = "ready"
    status["assets"][asset]["feedback"] = None
    if status["stage"] == "review" and all_assets_ready(status):
        status["stage"] = "brief_pending"

    store.write_json(status_path(slug), status, f"Approve {asset} for {status['title']}")
    return redirect(url_for("run_page", slug=slug))


@app.route("/runs/<slug>/assets/<asset>/request-changes", methods=["POST"])
def request_changes(slug, asset):
    if asset not in ASSET_KEYS:
        abort(404)
    note = request.form.get("note", "").strip()
    if not note:
        abort(400, "Describe what needs to change.")

    store = get_store()
    status, _ = store.read_json(status_path(slug))
    if status is None or asset not in status["assets"]:
        abort(404)

    status["assets"][asset]["status"] = "changes_requested"
    status["assets"][asset]["feedback"] = note
    if status["stage"] == "brief_pending":
        status["stage"] = "review"

    store.write_json(status_path(slug), status, f"Request changes on {asset} for {status['title']}")
    return redirect(url_for("run_page", slug=slug))


if __name__ == "__main__":
    app.run(debug=True, port=5000)
