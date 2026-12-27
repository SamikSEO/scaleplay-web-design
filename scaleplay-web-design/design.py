"""ScalePlay 2.0. Run with --help. No client data is written to the distribution."""
import argparse
import json
import re
from pathlib import Path
from urllib.parse import urlparse

BASE = Path(__file__).resolve().parent
PRESETS = {
    "creator": ("#FAF5E9 #153929 #AC3820", "Anton / DM Sans", "Portrait cover, campaign index, booking path"),
    "saas": ("#F7FAFF #102544 #174ABE", "Manrope / Inter", "Product task, annotated proof, demo form"),
    "finance": ("#FAFAF5 #112C3A #166353", "Source Serif 4 / IBM Plex Sans", "Decision summary, terms table, next step"),
    "health": ("#F3FAF9 #123833 #00665A", "Lora / Atkinson Hyperlegible", "Service finder, practitioner details, appointment"),
    "fashion": ("#F5EFE6 #221A19 #813345", "Bodoni Moda / Work Sans", "Lookbook spreads, garment detail, availability"),
    "hospitality": ("#FFF8EB #342A1B #75411E", "Fraunces / Karla", "Property view, room comparison, dates"),
    "architecture": ("#F1F1EE #202624 #364F83", "Space Grotesk / Source Sans 3", "Project grid, plans and scale, enquiry"),
    "education": ("#FFFBEE #22263E #47398B", "Literata / Nunito Sans", "Learning outcome, lesson preview, enrollment"),
    "industrial": ("#F4F6F6 #10263A #9B3814", "Barlow Condensed / IBM Plex Sans", "Application, specifications, quote request")
}


RESOURCES = [
    ("Claude Code Templates", "https://www.aitmpl.com/", "frontend react next tailwind components", "Fit components to the existing framework and preserve its tokens."),
    ("Composio awesome-claude-skills", "https://github.com/ComposioHQ/awesome-claude-skills", "document canvas themes agent workflows", "Select one relevant workflow and compare permissions with the task."),
    ("Kubai Icons", "https://github.com/kubai087/kubai-icons", "animated icons svg motion", "Match optical size and stroke. Pair unfamiliar icons with labels and supply a still state."),
    ("Notion AI Skills", "https://www.notion.com/skills-templates", "document summaries briefs content", "Structure the decision, evidence, owner and next action before styling."),
    ("Get Claude Skills", "https://getclaudeskills.com/categories/design", "wireframe slides diagrams brand document", "Sketch the hierarchy before adding visual effects."),
    ("Open Design Agent Kit", "https://github.com/feimacode/open-design-agent-kit", "poster social pptx slides document landing", "Carry one visual identity across formats and recompose for each ratio."),
    ("UI UX Pro Max", "https://github.com/nextlevelbuilder/ui-ux-pro-max-skill", "palette typography chart frontend", "Check type coverage and color contrast using actual client copy."),
    ("TypeUI", "https://www.typeui.sh/docs", "style themes aesthetic typography", "Compare two directions on identical content and keep the one that improves reading."),
    ("VoltAgent awesome-claude-design", "https://github.com/VoltAgent/awesome-claude-design", "design.md brand tokens system", "Translate approved decisions into a portable brief without copying another brand.")
]


def resources(query):
    matches = [r for r in RESOURCES if query.casefold() in " ".join((r[0],r[2])).casefold()]
    if not matches:
        raise ValueError("No match. Run resources without a filter.")
    for name, url, tags, action in matches:
        print(f"{name} ({tags})\n{url}\n{action}\n")


def profile(args):
    home = Path.home() / ".scaleplay" / "clients"
    if not re.fullmatch("[a-z][a-z0-9-]{0,47}", args.client):
        raise ValueError("Use a short lowercase client slug")
    path = home / (args.client + ".json")
    if args.preset:
        colors, fonts, layout = PRESETS[args.preset]
        home.mkdir(parents=True, exist_ok=True, mode=0o700)
        draft = dict(client=args.client, approved=False, industry=args.preset,
                     palette=dict(zip(["paper", "ink", "accent"], colors.split())),
                     type=fonts, layout=layout, voice="", constraints=[], decisions=[])
        with path.open("x", encoding="utf8") as f:
            json.dump(draft, f, indent=2)
    data = json.loads(path.read_text(encoding="utf8"))
    if data["client"] != args.client or type(data["approved"]) is not bool:
        raise ValueError("Check the client and approval fields")
    if args.export:
        if not data["approved"]:
            raise ValueError("Only export an approved profile")
        target = args.export.resolve()
        if target.is_relative_to(BASE):
            raise ValueError("Export outside the skill directory")
        lines = ["# " + args.client + " design system", "", "## Palette", ""]
        for key in ("paper", "ink", "accent"):
            color = data["palette"][key]
            if not re.fullmatch("#[a-fA-F0-9]{6}", color):
                raise ValueError("Check palette values")
            lines.append("- " + key + " " + color)
        for field in ("type", "layout", "voice", "constraints", "decisions"):
            value = data[field]
            if value:
                lines.extend(["", "## " + field.title(), ""])
                lines.extend(["- " + v for v in value] if isinstance(value,list) else [value])
        with target.open("x", encoding="utf8") as f:
            f.write("\n".join(lines) + "\n")
        print(target)
        return
    print(path, "APPROVED" if data["approved"] else "DRAFT", json.dumps(data, indent=2), sep="\n")


def web(args, folder):
    from playwright.sync_api import sync_playwright
    url = args.source
    if Path(url).is_file():
        url = Path(url).resolve().as_uri()
    elif urlparse(url).scheme not in ("http", "https"):
        raise ValueError("Provide an existing HTML file or HTTP(S) URL")
    results = {}
    with sync_playwright() as pw:
        browser = pw.chromium.launch(channel=args.channel)
        try:
            for width in dict.fromkeys(args.widths):
                for motion in args.motion:
                    key = f"{width}-{motion}"
                    page = browser.new_page(viewport={"width": width, "height": args.height},
                                            reduced_motion=motion)
                    try:
                        response = page.goto(url, wait_until="domcontentloaded", timeout=30000)
                        if response and not response.ok:
                            raise RuntimeError(f"HTTP {response.status}")
                        if args.ready:
                            page.locator(args.ready).first.wait_for(state="visible", timeout=10000)
                        page.evaluate("() => Promise.race([document.fonts.ready,new Promise(r=>setTimeout(r,5000))])")
                        page.wait_for_timeout(args.wait)
                        if args.reference:
                            for i in range(3):
                                page.screenshot(path=str(folder / f"{key}-sample-{i}.png"))
                                page.wait_for_timeout(350)
                        data = page.evaluate((BASE / "audit.js").read_text(encoding="utf8"))
                        page.screenshot(path=str(folder / (key + ".png")), full_page=True)
                        if not data["metrics"]["textRects"]:
                            data["issues"].append(dict(kind="no-visible-text", where="body",
                                                       detail="Check screenshot and readiness", level="review"))
                        results[key] = data
                    finally:
                        page.close()
        finally:
            browser.close()
    return results


def compare(before, after):
    def entries(path):
        data = json.loads(Path(path).read_text(encoding="utf8"))
        return set(data), {(view, item["kind"], item["where"], item["detail"])
                           for view, result in data.items() for item in result["issues"]}
    a, old = entries(before)
    b, new = entries(after)
    if a != b:
        raise ValueError("Different page sets or viewport matrices. Re-run with matching settings.")
    print(json.dumps(dict(added=sorted(new-old), removed=sorted(old-new),
                          unchanged=len(old & new)), indent=2))


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    commands = cli.add_subparsers(dest="cmd", required=True)
    client = commands.add_parser("client")
    library = commands.add_parser("resources")
    library.add_argument("query", nargs="?", default="")
    client.add_argument("client")
    client.add_argument("--export", type=Path)
    client.add_argument("--preset", choices=PRESETS, help="Create a draft once. Omit to read.")
    diff = commands.add_parser("compare")
    diff.add_argument("before")
    diff.add_argument("after")
    for name in ("web", "document"):
        cmd = commands.add_parser(name)
        cmd.add_argument("source")
        cmd.add_argument("--out", required=True, type=Path, help="New private folder")
        cmd.add_argument("--strict", action="store_true", help="Return 1 for any finding")
        if name == "web":
            cmd.add_argument("--channel", choices=["chrome", "msedge"])
            cmd.add_argument("--wait", type=int, default=800)
            cmd.add_argument("--ready")
            cmd.add_argument("--reference", action="store_true", help="Sample three viewport frames")
            cmd.add_argument("--height", type=int, default=900)
            cmd.add_argument("--widths", nargs="+", type=int, default=[320,390,768,1024,1440])
            cmd.add_argument("--motion", nargs="+", choices=["reduce","no-preference"], default=["reduce"])
    args = cli.parse_args()
    if args.cmd == "resources":
        return resources(args.query)
    if args.cmd == "client":
        return profile(args)
    if args.cmd == "compare":
        return compare(args.before, args.after)
    folder = args.out.resolve()
    if folder.is_relative_to(BASE):
        cli.error("Keep reports outside the skill directory")
    folder.mkdir(parents=True, exist_ok=False, mode=0o700)
    if args.cmd == "web":
        data = web(args, folder)
    else:
        from document_audit import audit
        data = audit(Path(args.source), folder)
    (folder / "report.json").write_text(json.dumps(data, indent=2), encoding="utf8")
    count = sum(len(view["issues"]) for view in data.values())
    print(f"{len(data)} views, {count} findings. Inspect {folder}")
    if args.strict and count:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
