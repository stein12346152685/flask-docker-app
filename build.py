"""Render the Flask page to static files in public/ for Vercel (or any static host)."""
import shutil
from pathlib import Path
from app import app

out = Path("public")
shutil.rmtree(out, ignore_errors=True)
shutil.copytree("static", out / "static")
html = app.test_client().get("/").get_data(as_text=True)
(out / "index.html").write_text(html, encoding="utf-8")
print("built", out / "index.html")
