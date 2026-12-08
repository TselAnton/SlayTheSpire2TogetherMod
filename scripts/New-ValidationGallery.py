"""Build a local QA gallery from untouched game captures; optionally make contact sheets."""
import argparse
import hashlib
import html
import json
import re
import shutil
import zipfile
from pathlib import Path

parser = argparse.ArgumentParser()
parser.add_argument("--contacts", action="store_true")
parser.add_argument("--archive", action="store_true")
args = parser.parse_args()
root = Path(__file__).resolve().parents[1]
folder = root / "artifacts/validation-1.4.1"
files = sorted(folder.glob("lab-*.png"))
run = json.loads((folder / "run.json").read_text(encoding="utf-8-sig"))
files = [p for p in files if p.stat().st_mtime >= run["started_unix"]]
pairs = []
used = set()
later_sources = set()
for source in files:
    if not source.stem.endswith("-source"):
        continue
    demo = source.with_name(source.name.replace("-source.png", ".png"))
    if demo in files and source.stat().st_mtime > demo.stat().st_mtime:
        later_sources.add(source)
        continue  # A later fixture reused the source name; never present it as an A/B pair.
    if demo in files:
        name = demo.stem.removeprefix("lab-")
        pairs.append((name, source, demo))
        used.update([source, demo])
dll = root / "artifacts/lab/mods/Sts2Demo/Sts2Demo.dll"
digest = hashlib.sha256(dll.read_bytes()).hexdigest().upper()
if digest != run["dll_sha256"]:
    raise SystemExit("Lab DLL changed since this run; refusing to label screenshots with an untested hash")
manifest = {"version": "1.4.1", "dll_sha256": digest, "run": run,
            "method": "Native isolated game, synthetic peers; activity source replayed as sender 2. Not Steam two-client evidence.",
            "images": [{"file": p.name, "sha256": hashlib.sha256(p.read_bytes()).hexdigest(),
                        "modified_unix": p.stat().st_mtime} for p in files]}
(folder / "screenshots.json").write_text(json.dumps(manifest, indent=2), encoding="utf-8")
shutil.copyfile(root / "docs/RELEASE_1.4.1.md", folder / "RELEASE_1.4.1.md")
parts = ["""<!doctype html><html lang="ru"><meta charset="utf-8"><title>Friend View 1.4.1 — проверка</title>
<style>body{background:#111820;color:#ecf1f5;font:16px system-ui;margin:24px}a{color:#8ad8ff}nav{display:flex;gap:14px;flex-wrap:wrap}.pair{display:grid;grid-template-columns:1fr 1fr;gap:12px}figure{margin:0}img{width:100%;height:auto}section{margin:36px 0}figcaption{padding:8px}code{overflow-wrap:anywhere}@media(max-width:800px){.pair{grid-template-columns:1fr}}</style>
<h1>Friend View 1.4.1 — кадры проверки</h1>
<p>Слева — исходное штатное окно, справа — DEMO. Кадры сохранены реальной игрой без ретуши. Это изолированный лабораторный запуск с синтетическими участниками: для проверки рендера состояние исходного окна воспроизводится от имени игрока 2. В лаборатории четыре персонажа; автоматическое переключение проверяется на штатном наборе готовности. Отдельные кадры reward-owner проверяют разные награды игроков 1, 2 и 3. Галерея не доказывает работу между двумя Steam-клиентами.</p>
<p>Фазы декоративных анимаций между кадрами различаются. Точные результаты и ограничения — в <a href="RELEASE_1.4.1.md">отчёте RELEASE_1.4.1.md</a>.</p>""",
         f"<p>DLL тестовой копии: <code>{digest}</code>. <a href='screenshots.json'>Хеши и время снимков</a>.</p><nav>"]
parts.extend(f"<a href='#{html.escape(n)}'>{html.escape(n)}</a>" for n, _, _ in pairs)
parts.append("</nav>")
def figure(path, label):
    return f"<figure><figcaption>{html.escape(label)}</figcaption><a href='{path.name}'><img loading='lazy' src='{path.name}' alt='{html.escape(label)}'></a></figure>"
for name, source, demo in pairs:
    parts.append(f"<section id='{name}'><h2>{name}</h2><div class='pair'>" + figure(source, "Исходное окно") + figure(demo, "DEMO") + "</div></section>")
parts.append("<h2>Дополнительные сценарии и управление</h2><div class='pair'>")
for path in files:
    if path not in used:
        parts.append(figure(path, path.stem.removeprefix("lab-") + (" — другой этап прогона, не парное сравнение" if path in later_sources else "")))
parts.append("</div></html>")
(folder / "index.html").write_text("\n".join(parts), encoding="utf-8")
if args.contacts:
    from PIL import Image, ImageDraw
    for start in range(0, len(pairs), 4):
        batch = pairs[start:start + 4]
        sheet = Image.new("RGB", (1280, len(batch) * 388), "#111820")
        draw = ImageDraw.Draw(sheet)
        for row, (name, source, demo) in enumerate(batch):
            draw.text((8, row * 388 + 5), name + " | source / DEMO", fill="white")
            for col, path in enumerate([source, demo]):
                with Image.open(path) as im:
                    sheet.paste(im.resize((640, 360)), (col * 640, row * 388 + 28))
        sheet.save(folder / f"contact-{start // 4 + 1:02}.jpg", quality=92)
    extras = [path for path in files if path not in used]
    for start in range(0, len(extras), 12):
        batch = extras[start:start + 12]
        sheet = Image.new("RGB", (1280, ((len(batch) + 1) // 2) * 388), "#111820")
        draw = ImageDraw.Draw(sheet)
        for i, path in enumerate(batch):
            col, row = i % 2, i // 2
            draw.text((col * 640 + 8, row * 388 + 5), path.stem.removeprefix("lab-"), fill="white")
            with Image.open(path) as im:
                sheet.paste(im.resize((640, 360)), (col * 640, row * 388 + 28))
        sheet.save(folder / f"extras-{start // 12 + 1:02}.jpg", quality=92)
if args.archive:
    with zipfile.ZipFile(root / "dist/FriendView-1.4.1-validation.zip", "w", zipfile.ZIP_DEFLATED) as archive:
        evidence = files + [folder / name for name in ["index.html", "screenshots.json", "run.json", "lab-current.log", "RELEASE_1.4.1.md"]]
        if (folder / "pre-release-checks.txt").exists():
            evidence.append(folder / "pre-release-checks.txt")
        stress_manifest = folder / "stress-run.json"
        if stress_manifest.exists() and json.loads(stress_manifest.read_text(encoding="utf-8-sig"))["dll_sha256"] == digest:
            evidence.extend([stress_manifest, folder / "lab-stress.log"])
        startup_manifest = folder / "startup-runs.json"
        if startup_manifest.exists() and json.loads(startup_manifest.read_text(encoding="utf-8-sig"))["dll_sha256"] == digest:
            evidence.append(startup_manifest)
            evidence.extend(folder / result["log"] for result in json.loads(startup_manifest.read_text(encoding="utf-8-sig"))["results"])
        native_manifest = folder / "native-startup/results.json"
        if native_manifest.exists():
            native_run = json.loads(native_manifest.read_text(encoding="utf-8-sig"))
            if native_run["dll_sha256"] == digest:
                evidence.append(native_manifest)
                evidence.extend(native_manifest.parent / result["log"] for result in native_run["results"])
        for path in evidence:
            if path.suffix in {'.log', '.txt'}:
                # Keep raw evidence locally; public logs omit machine/account identifiers.
                raw = path.read_bytes()
                contents = raw.decode('utf-16' if raw.startswith((b'\xff\xfe', b'\xfe\xff')) else 'utf-8-sig', errors='replace')
                contents = re.sub(r'(?i)[A-Z]:[\\/]+Users[\\/]+[^\\/\s]+', '<USER_HOME>', contents)
                contents = re.sub(r'\b7656119\d{10}\b', '<STEAM_ID>', contents)
                archive.writestr(path.relative_to(folder).as_posix(), '[Public copy: machine home paths and Steam IDs redacted.]\n' + contents)
            else:
                archive.write(path, path.relative_to(folder).as_posix())
print(f"Gallery: {folder / 'index.html'}; {len(pairs)} pairs; {len(files)} screenshots")
