#!/usr/bin/env python3
"""Deterministic multi-language README & MCP FAQ sync and drift-check tool.

Zero external dependencies beyond Python stdlib and PyYAML (already locked in uv.lock).

Usage:
    python scripts/readme_sync.py sync --scope meta [--dry-run]
    python scripts/readme_sync.py sync --scope sponsors [--dry-run]
    python scripts/readme_sync.py check [--scope all|meta|sponsors] [--strict] [--check-commit-boundary]
"""

from __future__ import annotations

import argparse
import re
import struct
import subprocess
import sys
import unicodedata
from pathlib import Path
from typing import Any
from urllib.parse import quote

import yaml

ROOT = Path(__file__).resolve().parent.parent
META_YAML = ROOT / "scripts" / "readme_meta.yaml"
SPONSORS_YAML = ROOT / "scripts" / "readme_sponsors.yaml"
MCP_SERVER_PY = ROOT / "mcp_server" / "server.py"

EXPECTED_BANNER_SIZE = (1400, 300)

META_COMMENT_RE = re.compile(
    r"<!--\s*readme-meta:\s*([^>]+?)\s*-->"
)


def read_text_with_eol(path: Path) -> tuple[str, str]:
    raw = path.read_bytes()
    eol = "\r\n" if b"\r\n" in raw else "\n"
    text = raw.decode("utf-8").replace("\r\n", "\n")
    return text, eol


def write_text_with_eol(path: Path, text: str, eol: str) -> None:
    content = text.replace("\r\n", "\n")
    if eol == "\r\n":
        content = content.replace("\n", "\r\n")
    path.write_bytes(content.encode("utf-8"))


def load_yaml(path: Path) -> dict[str, Any]:
    with path.open("r", encoding="utf-8") as fp:
        return yaml.safe_load(fp) or {}


def read_versions() -> tuple[str, str, str]:
    app_ver = (ROOT / "version").read_text(encoding="utf-8").strip()
    mcp_ver = (ROOT / "version_mcp").read_text(encoding="utf-8").strip()
    license_text = (ROOT / "LICENSE").read_text(encoding="utf-8", errors="ignore")
    if "GNU GENERAL PUBLIC LICENSE" in license_text and "Version 3" in license_text:
        license_badge = "GPL--3.0"
    else:
        license_badge = "GPL--3.0"
    return app_ver, mcp_ver, license_badge


def inspect_mcp_server() -> tuple[list[str], int]:
    """Return (sorted tool names, resource count) from mcp_server/server.py."""
    text = MCP_SERVER_PY.read_text(encoding="utf-8")
    tools: list[str] = []
    lines = text.splitlines()
    for idx, line in enumerate(lines):
        if re.match(r"^\s*@mcp\.tool\b", line):
            for nxt in lines[idx + 1 : idx + 6]:
                m = re.match(r"^\s*(?:async\s+)?def\s+([a-zA-Z_][a-zA-Z0-9_]*)\s*\(", nxt)
                if m:
                    tools.append(m.group(1))
                    break
    resources = len(re.findall(r"^\s*@mcp\.resource\b", text, re.M))
    return tools, resources


def parse_readme_meta_comment(text: str) -> dict[str, str]:
    m = META_COMMENT_RE.search(text)
    if not m:
        return {}
    result: dict[str, str] = {}
    for token in m.group(1).split():
        if "=" in token:
            k, v = token.split("=", 1)
            result[k.strip()] = v.strip()
    return result


def parse_semver(ver: str) -> tuple[int, int, int] | None:
    m = re.match(r"^v?(\d+)\.(\d+)\.(\d+)$", ver.strip())
    if not m:
        return None
    return int(m.group(1)), int(m.group(2)), int(m.group(3))


def get_image_dimensions(path: Path) -> tuple[int, int] | None:
    """Parse PNG / JPEG / WebP dimensions directly from binary headers (stdlib only)."""
    data = path.read_bytes()
    # PNG
    if data[:8] == b"\x89PNG\r\n\x1a\n" and len(data) >= 24:
        w, h = struct.unpack(">II", data[16:24])
        return w, h
    # WebP (RIFF....WEBP)
    if data[:4] == b"RIFF" and data[8:12] == b"WEBP" and len(data) >= 30:
        chunk = data[12:16]
        if chunk == b"VP8X" and len(data) >= 30:
            w = 1 + int.from_bytes(data[24:27], "little")
            h = 1 + int.from_bytes(data[27:30], "little")
            return w, h
        if chunk == b"VP8 " and len(data) >= 30:
            # Start code 0x9d 0x01 0x2a at offset 23
            if data[23:26] == b"\x9d\x01\x2a":
                w = struct.unpack("<H", data[26:28])[0] & 0x3FFF
                h = struct.unpack("<H", data[28:30])[0] & 0x3FFF
                return w, h
        if chunk == b"VP8L" and len(data) >= 25:
            b0, b1, b2, b3 = data[21:25]
            w = 1 + (((b1 & 0x3F) << 8) | b0)
            h = 1 + (((b3 & 0x0F) << 10) | (b2 << 2) | ((b1 & 0xC0) >> 6))
            return w, h
    # JPEG
    if data[:2] == b"\xff\xd8":
        i = 2
        n = len(data)
        while i + 9 < n:
            if data[i] != 0xFF:
                i += 1
                continue
            while i < n and data[i] == 0xFF:
                i += 1
            if i >= n:
                break
            marker = data[i]
            i += 1
            if marker in (0xD8, 0xD9):
                continue
            if i + 2 > n:
                break
            seg_len = struct.unpack(">H", data[i : i + 2])[0]
            if marker in (0xC0, 0xC1, 0xC2, 0xC3, 0xC5, 0xC6, 0xC7, 0xC9, 0xCA, 0xCB, 0xCD, 0xCE, 0xCF):
                if i + 7 <= n:
                    h, w = struct.unpack(">HH", data[i + 3 : i + 7])
                    return w, h
            i += seg_len
    return None


# ---------------------------------------------------------------------------
# Block renderers
# ---------------------------------------------------------------------------


def render_banner(meta: dict[str, Any], lang: dict[str, Any]) -> str:
    repo = meta["repo"]
    src = meta["banner_src"]
    alt = lang["banner_alt"]
    return (
        '<p align="center">\n'
        f'  <a href="https://github.com/{repo}" title="TrendRadar">\n'
        f'    <img src="{src}" alt="{alt}" width="100%">\n'
        '  </a>\n'
        '</p>'
    )


def render_site_links(meta: dict[str, Any], lang: dict[str, Any]) -> str:
    base = meta["site_base"].rstrip("/")
    code = lang["code"]
    sl = lang["site_links"]
    return (
        f'<a href="{base}/{code}/" title="{sl["website_title"]}"><strong>{sl["website"]}</strong></a> · '
        f'<a href="{base}/{code}/docs/quick-start/" title="{sl["docs_title"]}"><strong>{sl["docs"]}</strong></a> · '
        f'<a href="{base}/{code}/docs/self-hosted-sources/" title="{sl["self_hosted_title"]}"><strong>{sl["self_hosted"]}</strong></a>'
    )


def render_rank_badges(meta: dict[str, Any]) -> str:
    ts_id = meta["trendshift_repo_id"]
    repo_enc = meta["repo"].replace("/", "%2F")
    repo_low = meta["repo_slug_lower"]
    repo_low_enc = repo_low.replace("/", "%2F")
    return (
        f'<a href="https://trendshift.io/repositories/{ts_id}?utm_source=trendshift-badge&amp;utm_medium=badge&amp;utm_campaign=badge-trendshift-{ts_id}" '
        f'target="_blank" rel="noopener noreferrer">'
        f'<img src="https://trendshift.io/api/badge/trendshift/repositories/{ts_id}/monthly" '
        f'alt="{repo_enc} | Trendshift" width="250" height="55"/></a>\n'
        f'<a href="https://www.star-history.com/?type=date&repos={repo_low_enc}" '
        f'target="_blank" rel="noopener noreferrer">'
        f'<picture><source media="(prefers-color-scheme: dark)" '
        f'srcset="https://api.star-history.com/badge?repo={repo_low}&theme=dark" />'
        f'<img alt="Star History Rank" src="https://api.star-history.com/badge?repo={repo_low}" '
        f'width="196" height="55" /></picture></a>'
    )


def render_feature_badges(meta: dict[str, Any], lang: dict[str, Any]) -> str:
    """Show what readers can follow, where to receive it and how to run it."""
    colors = meta["badge_colors"]
    labels = lang["badges"]
    docs = f"{meta['site_base'].rstrip('/')}/{lang['code']}/docs"
    full = lang["tier"] == "full"

    def link(topic: str) -> str:
        if full:
            return labels["links"][topic]
        if topic == "github-pages":
            return "README-EN.md#web-deployment"
        return f"{docs}/{topic}/"

    def badge(text: str, target: str, color: str, label: str = "", logo: str = "") -> str:
        # Shields uses hyphens as field separators and underscores as spaces.
        parts = [label, text] if label else [text]
        path = "-".join(quote(s.replace("-", "--").replace(" ", "_"), safe="") for s in parts)
        url = f"https://img.shields.io/badge/{path}-{colors[color]}?style=flat"
        if label:
            url += f"&labelColor={colors['label']}"
        if logo:
            url += f"&logo={logo}&logoColor=white"
        return f"[![{' '.join(parts)}]({url})]({target})"

    search, tracking = labels["search"]
    features = [
        badge(labels["rss"], link("rss"), "orange", "RSS", "rss"),
        badge(tracking, link("web-search"), "blue", search),
        badge(labels["filter"], link("ai-filter"), "indigo", "AI"),
        badge(labels["analysis"], link("ai-analysis"), "violet", "AI"),
        badge(labels["mcp"], "#mcp-clients", "berry", "MCP"),
    ]
    channels = {
        "wework": "WeCom", "personal-wechat": "WeChat", "feishu": "Feishu",
        "dingtalk": "DingTalk", "telegram": "Telegram", "email": "Email",
        "ntfy": "ntfy", "bark": "Bark", "slack": "Slack", "generic-webhook": "Webhook",
    }
    names = labels.get("names", {})
    notifications = [
        badge(
            labels["notification"], f"#{key}" if full else link("push-channels"),
            "neutral", label=names.get(key, name),
        )
        for key, name in channels.items()
    ]
    # Balance longer translations across two lines on GitHub.
    if labels.get("split_notifications"):
        notifications.insert(len(notifications) // 2, "<br>")

    deployments = [
        badge("GitHub Actions", "#github-actions" if full else link("github-actions"), "indigo", logo="githubactions"),
        badge("Docker", link("docker"), "blue", logo="docker"),
        badge(labels["local"], "#local-deploy" if full else link("local"), "teal", logo="python"),
        badge("GitHub Pages", link("github-pages"), "indigo", logo="github"),
        badge("Cloudflare Pages", "#cloudflare-deploy" if full else link("cloudflare"), "orange", logo="cloudflare"),
    ]
    return "\n\n".join("\n".join(row) for row in (features, notifications, deployments))


def render_core_badges(meta: dict[str, Any], app_ver: str, mcp_ver: str, license_badge: str) -> str:
    repo = meta["repo"]
    handle = meta["x_handle"]
    colors = meta["badge_colors"]
    style = f"style=flat&labelColor={colors['label']}"
    github = f"{style}&logo=github&logoColor=white"
    return "\n".join(
        [
            f"[![GitHub Stars](https://img.shields.io/github/stars/{repo}?{github}&color={colors['gold']})](https://github.com/{repo}/stargazers)",
            f"[![GitHub Forks](https://img.shields.io/github/forks/{repo}?{github}&color={colors['mint']})](https://github.com/{repo}/network/members)",
            f"[![Follow @{handle} on X](https://img.shields.io/badge/follow-{handle}-{colors['red']}"
            f"?style=flat-square&logo=x&logoColor=white)](https://x.com/{handle})",
            "<br>",
            f"[![License](https://img.shields.io/badge/license-{license_badge}-{colors['neutral']}.svg?{style})](LICENSE)",
            f"[![Version](https://img.shields.io/badge/version-v{app_ver}-{colors['violet']}.svg?{style})](https://github.com/{repo})",
            f"[![MCP](https://img.shields.io/badge/MCP-v{mcp_ver}-{colors['berry']}.svg?{style})](#mcp-clients)",
            render_docker_badges(meta),
        ]
    )


def render_docker_badges(meta: dict[str, Any]) -> str:
    colors = meta["badge_colors"]
    style = f"style=flat&labelColor={colors['label']}&color={colors['sky']}&logo=docker&logoColor=white"
    return "\n".join(
        f"[![{label} Docker Pulls](https://img.shields.io/docker/pulls/wantcat/{image}?{style}&label={label}%20Pulls)]"
        f"(https://hub.docker.com/r/wantcat/{image})"
        for image, label in (("trendradar", "TrendRadar"), ("trendradar-mcp", "MCP"))
    )


def render_lang_bar(meta: dict[str, Any], current_code: str, field: str) -> str:
    parts: list[str] = []
    for item in meta["languages"]:
        if item["code"] == current_code:
            parts.append(item["label"])
        else:
            parts.append(f"[{item['label']}]({item[field]})")
    return '<div align="center">\n\n' + " | ".join(parts) + "\n\n</div>"


def render_community_qr(lang: dict[str, Any]) -> str:
    qr = lang["community_qr"]
    return (
        '<div align="center">\n\n'
        f'| {qr["wechat_header"]} | {qr["qq_header"]} |\n'
        "| :---: | :---: |\n"
        f'| <img src="_image/weixin.png" width="500" title="{qr["wechat_title"]}"/> | '
        f'<img src="_image/qq-group.png" alt="{qr["qq_alt"]}" width="150"/> |\n\n'
        "</div>"
    )


def render_star_history(meta: dict[str, Any], lang: dict[str, Any]) -> str:
    repo_low = meta["repo_slug_lower"]
    repo_low_enc = repo_low.replace("/", "%2F")
    alt = lang["star_history_alt"]
    return (
        f'<a href="https://www.star-history.com/?type=date&repos={repo_low_enc}">\n'
        " <picture>\n"
        f'   <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos={repo_low}&type=date&theme=dark&legend=top-left" />\n'
        f'   <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos={repo_low}&type=date&legend=top-left" />\n'
        f'   <img alt="{alt}" src="https://api.star-history.com/chart?repos={repo_low}&type=date&legend=top-left" />\n'
        " </picture>\n"
        "</a>"
    )


def render_baseline_note(lang: dict[str, Any], text: str, app_ver: str, mcp_ver: str) -> str:
    tpl = lang.get("baseline_note")
    if not tpl:
        return ""
    meta_hdr = parse_readme_meta_comment(text)
    synced_app = meta_hdr.get("synced-app", f"v{app_ver}")
    synced_mcp = meta_hdr.get("synced-mcp", f"v{mcp_ver}")
    return tpl.format(synced_app=synced_app, synced_mcp=synced_mcp)


def render_mcp_faq_version(lang: dict[str, Any], mcp_ver: str, tool_count: int, resource_count: int) -> str:
    return lang["mcp_faq_version"].format(
        mcp_version=mcp_ver,
        tools=tool_count,
        resources=resource_count,
        readme=lang["readme"],
    )


def _pick_locale(mapping: dict[str, str] | str, code: str) -> str:
    if isinstance(mapping, str):
        return mapping
    if code in mapping and mapping[code]:
        return mapping[code]
    if "default" in mapping and mapping["default"]:
        return mapping["default"]
    if "en" in mapping and mapping["en"]:
        return mapping["en"]
    return next(iter(mapping.values()), "")


def render_sponsors(sponsors_cfg: dict[str, Any], code: str) -> str:
    blocks: list[str] = []
    for item in sponsors_cfg.get("sponsors") or []:
        if not item.get("enabled", True):
            continue
        url = _pick_locale(item["url"], code)
        banner = _pick_locale(item["banner"], code)
        alt = _pick_locale(item.get("alt", "Sponsor"), code)
        copy_text = _pick_locale(item.get("copy", ""), code).strip()
        piece = f'<a href="{url}"><img src="{banner}" alt="{alt}" width="100%"></a>'
        if copy_text:
            piece = f"{piece}\n\n{copy_text}"
        blocks.append(piece)
    cta = _pick_locale(sponsors_cfg["sponsor_cta"], code).strip()
    if cta:
        blocks.append(cta)
    return "\n\n".join(blocks)


def render_sanframe(sponsors_cfg: dict[str, Any], code: str) -> str:
    sf = sponsors_cfg["sanframe"]
    url = _pick_locale(sf["url"], code)
    privacy_url = _pick_locale(sf["privacy_url"], code)
    banner = sf["banner"]
    alt = _pick_locale(sf["alt"], code)
    body = _pick_locale(sf["body"], code).strip()
    footer = _pick_locale(sf["footer"], code).strip().format(url=url, privacy_url=privacy_url)
    return (
        f'<a href="{url}"><img src="{banner}" alt="{alt}" width="100%"></a>\n\n'
        f"{body}\n\n"
        f"{footer}"
    )


# ---------------------------------------------------------------------------
# Marker replacement
# ---------------------------------------------------------------------------


def replace_marker(text: str, name: str, new_body: str) -> tuple[str, bool]:
    pattern = re.compile(
        rf"(<!--\s*sync:{re.escape(name)}:start\s*-->\n)(.*?)(\n<!--\s*sync:{re.escape(name)}:end\s*-->)",
        re.S,
    )
    if not pattern.search(text):
        return text, False
    replaced = pattern.sub(lambda m: f"{m.group(1)}{new_body}{m.group(3)}", text, count=1)
    return replaced, True


def extract_marker(text: str, name: str) -> str | None:
    pattern = re.compile(
        rf"<!--\s*sync:{re.escape(name)}:start\s*-->\n(.*?)\n<!--\s*sync:{re.escape(name)}:end\s*-->",
        re.S,
    )
    m = pattern.search(text)
    return m.group(1) if m else None


# ---------------------------------------------------------------------------
# Markdown parsing helpers for checks
# ---------------------------------------------------------------------------


def strip_fenced_code_blocks(text: str) -> str:
    out: list[str] = []
    in_fence = False
    fence_char = ""
    for line in text.splitlines():
        m = re.match(r"^\s*(`{3,}|~{3,})", line)
        if m:
            ch = m.group(1)[0]
            if not in_fence:
                in_fence = True
                fence_char = ch
            elif ch == fence_char:
                in_fence = False
                fence_char = ""
            out.append("")
            continue
        out.append("" if in_fence else line)
    return "\n".join(out)


def github_slugify(heading: str) -> str:
    # Strip inline markdown links/code/emphasis lightly
    s = re.sub(r"`([^`]*)`", r"\1", heading)
    s = re.sub(r"!\[[^\]]*\]\([^)]+\)", "", s)
    s = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", s)
    s = re.sub(r"<[^>]+>", "", s)
    s = s.strip().lower()
    out: list[str] = []
    for ch in s:
        if ch == " " or ch == "-":
            out.append("-")
        elif ch == "_":
            out.append("_")
        else:
            cat = unicodedata.category(ch)
            if cat[0] in ("L", "N"):
                out.append(ch)
    return "".join(out)


def collect_anchors_and_headings(text: str) -> tuple[set[str], list[str], list[tuple[int, int, str]]]:
    """Return (valid_anchor_ids, ordered_explicit_ids, headings[(line, level, text)])."""
    cleaned = strip_fenced_code_blocks(text)
    anchors: set[str] = set()
    ordered_explicit: list[str] = []
    headings: list[tuple[int, int, str]] = []
    slug_counts: dict[str, int] = {}

    for idx, line in enumerate(cleaned.splitlines(), 1):
        for m in re.finditer(r'<[^>]+?\b(?:id|name)=["\']([^"\']+)["\']', line, re.I):
            aid = m.group(1).strip()
            anchors.add(aid)
            ordered_explicit.append(aid)
        hm = re.match(r"^(#{1,6})\s+(.*)$", line)
        if hm:
            lvl = len(hm.group(1))
            htxt = hm.group(2).strip()
            headings.append((idx, lvl, htxt))
            base = github_slugify(htxt)
            if base:
                cnt = slug_counts.get(base, 0)
                slug = base if cnt == 0 else f"{base}-{cnt}"
                slug_counts[base] = cnt + 1
                anchors.add(slug)
    return anchors, ordered_explicit, headings


# ---------------------------------------------------------------------------
# Commands: sync & check
# ---------------------------------------------------------------------------


def build_expected_blocks(
    meta: dict[str, Any],
    sponsors_cfg: dict[str, Any] | None,
    scope: str,
    app_ver: str,
    mcp_ver: str,
    license_badge: str,
    tool_count: int,
    resource_count: int,
) -> dict[Path, dict[str, str]]:
    """Build {file_path: {marker_name: rendered_content}} for the requested scope."""
    plan: dict[Path, dict[str, str]] = {}

    for lang in meta["languages"]:
        code = lang["code"]
        readme_path = ROOT / lang["readme"]
        faq_path = ROOT / lang["faq"]

        if scope in ("meta", "all"):
            r_blocks: dict[str, str] = {
                "banner": render_banner(meta, lang),
                "site-links": render_site_links(meta, lang),
                "feature-badges": render_feature_badges(meta, lang),
                "rank-badges": render_rank_badges(meta),
                "core-badges": render_core_badges(meta, app_ver, mcp_ver, license_badge),
                "lang-bar": render_lang_bar(meta, code, "readme"),
                "community-qr": render_community_qr(lang),
                "star-history": render_star_history(meta, lang),
            }
            if readme_path.exists() and lang.get("baseline_note"):
                text, _ = read_text_with_eol(readme_path)
                r_blocks["baseline-note"] = render_baseline_note(lang, text, app_ver, mcp_ver)
            plan.setdefault(readme_path, {}).update(r_blocks)

            f_blocks: dict[str, str] = {
                "lang-bar": render_lang_bar(meta, code, "faq"),
                "mcp-faq-version": render_mcp_faq_version(lang, mcp_ver, tool_count, resource_count),
            }
            plan.setdefault(faq_path, {}).update(f_blocks)

        if scope in ("sponsors", "all") and sponsors_cfg is not None:
            s_blocks: dict[str, str] = {
                "sponsors": render_sponsors(sponsors_cfg, code),
                "sanframe": render_sanframe(sponsors_cfg, code),
            }
            plan.setdefault(readme_path, {}).update(s_blocks)

    return plan


def cmd_sync(args: argparse.Namespace) -> int:
    meta = load_yaml(META_YAML)
    sponsors_cfg = load_yaml(SPONSORS_YAML) if SPONSORS_YAML.exists() else None
    if args.scope in ("sponsors", "all") and sponsors_cfg is None:
        print(f"ERROR: {SPONSORS_YAML.relative_to(ROOT)} not found.", file=sys.stderr)
        return 1

    app_ver, mcp_ver, license_badge = read_versions()
    tools, resource_count = inspect_mcp_server()
    plan = build_expected_blocks(
        meta, sponsors_cfg, args.scope, app_ver, mcp_ver, license_badge, len(tools), resource_count
    )

    changed_files: list[str] = []
    skipped_markers: list[str] = []

    for path, blocks in plan.items():
        if not path.exists():
            continue
        text, eol = read_text_with_eol(path)
        updated = text
        for marker, rendered in blocks.items():
            new_text, found = replace_marker(updated, marker, rendered)
            if not found:
                skipped_markers.append(f"{path.name}: missing marker '{marker}'")
            else:
                updated = new_text
        if updated != text:
            changed_files.append(path.name)
            if not args.dry_run:
                write_text_with_eol(path, updated, eol)

    mode = "[DRY-RUN] " if args.dry_run else ""
    if changed_files:
        print(f"{mode}Synced ({args.scope}) {len(changed_files)} file(s): {', '.join(changed_files)}")
    else:
        print(f"{mode}Already up to date ({args.scope}).")

    if skipped_markers:
        print(f"Note: {len(skipped_markers)} marker(s) not present yet:")
        for msg in skipped_markers:
            print(f"  - {msg}")
    return 0


def check_commit_boundary() -> list[str]:
    errors: list[str] = []
    try:
        out = subprocess.check_output(
            ["git", "diff", "--cached", "--name-only"], cwd=ROOT, text=True, encoding="utf-8"
        )
    except Exception:
        return errors
    staged = [line.strip() for line in out.splitlines() if line.strip()]
    if not staged:
        return errors
    has_sponsors_yaml = "scripts/readme_sponsors.yaml" in staged
    has_agents = "AGENTS.md" in staged
    if has_sponsors_yaml:
        allowed_prefixes = ("README", "_image/", "scripts/readme_sponsors.yaml")
        bad = [f for f in staged if not f.startswith(allowed_prefixes)]
        if bad:
            errors.append(
                f"Commit isolation violation: scripts/readme_sponsors.yaml staged with non-sponsor files: {', '.join(bad)}"
            )
    if has_agents and len(staged) > 1:
        errors.append(
            f"Commit isolation violation: AGENTS.md should be committed alone, found also staged: {', '.join(f for f in staged if f != 'AGENTS.md')}"
        )
    return errors


def cmd_check(args: argparse.Namespace) -> int:
    meta = load_yaml(META_YAML)
    sponsors_cfg = load_yaml(SPONSORS_YAML) if SPONSORS_YAML.exists() else None
    app_ver, mcp_ver, license_badge = read_versions()
    tools, resource_count = inspect_mcp_server()
    guard = meta.get("guardrails", {})

    errors: list[str] = []
    warnings: list[str] = []

    effective_scope = args.scope
    if effective_scope == "all" and sponsors_cfg is None:
        effective_scope = "meta"
    elif effective_scope == "sponsors" and sponsors_cfg is None:
        errors.append(f"Missing {SPONSORS_YAML.relative_to(ROOT)} for --scope sponsors.")
        effective_scope = "meta"

    plan = build_expected_blocks(
        meta, sponsors_cfg, effective_scope, app_ver, mcp_ver, license_badge, len(tools), resource_count
    )

    # 1. Marker freshness & completeness check
    for path, blocks in plan.items():
        if not path.exists():
            errors.append(f"Missing file: {path.name}")
            continue
        text, _ = read_text_with_eol(path)
        for marker, expected in blocks.items():
            actual = extract_marker(text, marker)
            if actual is None:
                errors.append(f"{path.name}: missing required sync marker '<!-- sync:{marker}:start/end -->'")
            elif actual != expected:
                errors.append(
                    f"{path.name}: marker '{marker}' is out of sync (run: python scripts/readme_sync.py sync --scope {effective_scope})"
                )

    # 2. Pre-parse anchors and headings for all README*.md files
    all_readme_files = sorted(ROOT.glob("README*.md"))
    anchors_by_file: dict[str, set[str]] = {}
    explicit_by_file: dict[str, list[str]] = {}
    headings_by_file: dict[str, list[tuple[int, int, str]]] = {}
    text_by_file: dict[str, str] = {}

    for p in all_readme_files:
        txt, _ = read_text_with_eol(p)
        text_by_file[p.name] = txt
        anc, exp, hds = collect_anchors_and_headings(txt)
        anchors_by_file[p.name] = anc
        explicit_by_file[p.name] = exp
        headings_by_file[p.name] = hds

    # 3. Image path & broken-link checks across all README*.md
    for fname, txt in text_by_file.items():
        cleaned = strip_fenced_code_blocks(txt)

        # Forbidden broken GitHub default-tab EN changelog link
        if "?tab=readme-ov-file#-changelog" in cleaned:
            errors.append(f"{fname}: contains broken default-README anchor '?tab=readme-ov-file#-changelog'")

        # Non-ZH files must not link to Chinese fragment anchors
        if fname not in ("README.md", "README-MCP-FAQ.md", "README-Cherry-Studio.md"):
            for cm in re.finditer(r"\[[^\]]*\]\(([^)\s]+#[^)\s]*[\u4e00-\u9fff][^)\s]*)\)", cleaned):
                errors.append(f"{fname}: non-ZH file links to Chinese anchor '{cm.group(1)}'")

        # Check local images
        for m in re.finditer(r'!\[[^\]]*\]\(([^)]+)\)|<img[^>]+src=["\']([^"\']+)["\']', cleaned, re.I):
            src = (m.group(1) or m.group(2) or "").strip()
            if not src or src.startswith(("http://", "https://", "data:")):
                continue
            if src.startswith("/_image/"):
                errors.append(f"{fname}: leading slash in image path '{src}' (use '_image/...')")
                src_check = src.lstrip("/")
            else:
                src_check = src
            if not (ROOT / src_check).exists():
                errors.append(f"{fname}: missing local image '{src}'")

        # Flatten linked badges so [![label](image)](target) checks the destination too.
        links = re.sub(r"\[!\[[^\]]*\]\([^)]+\)\]", "[image]", cleaned)
        for m in re.finditer(r"\[[^\]]*\]\(([^)\s]+)\)", links):
            target = m.group(1).strip()
            if target.startswith(("http://", "https://", "mailto:")):
                continue
            if target.startswith("#"):
                frag = target[1:]
                if frag and frag not in anchors_by_file[fname]:
                    errors.append(f"{fname}: broken internal anchor '#{frag}'")
            elif re.match(r"^README[A-Za-z0-9_.-]*\.md(?:#.*)?$", target):
                if "#" in target:
                    tf, frag = target.split("#", 1)
                    if tf not in anchors_by_file:
                        errors.append(f"{fname}: missing target file '{tf}'")
                    elif frag and frag not in anchors_by_file[tf]:
                        errors.append(f"{fname}: broken cross-file anchor '{target}'")
                else:
                    if target not in anchors_by_file:
                        errors.append(f"{fname}: missing target file '{target}'")

    # 4. Concise README & MCP FAQ structural parity, guardrails & drift checks
    concise_h2_counts: dict[str, int] = {}
    faq_h2_counts: dict[str, int] = {}
    req_readme_anchors: list[str] = guard.get("concise_required_anchors", [])
    req_faq_anchors: list[str] = guard.get("faq_concise_required_anchors", [])
    max_readme_lines = int(guard.get("concise_max_lines", 550))
    max_faq_lines = int(guard.get("faq_concise_max_lines", 480))
    minor_warn = int(guard.get("minor_drift_warn", 2))
    cur_app_sv = parse_semver(app_ver)
    cur_mcp_sv = parse_semver(mcp_ver)

    for lang in meta["languages"]:
        code = lang["code"]
        rname = lang["readme"]
        fname = lang["faq"]

        if lang["tier"] == "concise":
            # Main concise README checks
            rtxt = text_by_file.get(rname, "")
            rclean = strip_fenced_code_blocks(rtxt)
            line_cnt = len(rtxt.splitlines())
            if line_cnt > max_readme_lines:
                errors.append(f"{rname}: {line_cnt} lines exceeds concise guardrail ({max_readme_lines})")

            # No links to Chinese README.md# anchors
            if re.search(r"README\.md#", rclean):
                errors.append(f"{rname}: non-ZH README must not link to Chinese 'README.md#' anchor")

            # Required anchors in exact order
            exp_ids = explicit_by_file.get(rname, [])
            pos = -1
            for req in req_readme_anchors:
                if req not in exp_ids:
                    errors.append(f"{rname}: missing required anchor '<a id=\"{req}\"></a>'")
                else:
                    idx = exp_ids.index(req)
                    if idx < pos:
                        errors.append(f"{rname}: anchor '{req}' is out of canonical section order")
                    pos = idx

            h2s = [h for h in headings_by_file.get(rname, []) if h[1] == 2]
            concise_h2_counts[rname] = len(h2s)

            # Meta drift check
            hdr = parse_readme_meta_comment(rtxt)
            if not hdr:
                errors.append(f"{rname}: missing top '<!-- readme-meta: ... -->' comment")
            else:
                if hdr.get("lang") != code:
                    errors.append(f"{rname}: readme-meta lang='{hdr.get('lang')}' expected '{code}'")
                synced_app_sv = parse_semver(hdr.get("synced-app", ""))
                synced_mcp_sv = parse_semver(hdr.get("synced-mcp", ""))
                if synced_app_sv and cur_app_sv:
                    if synced_app_sv[0] < cur_app_sv[0] or (
                        synced_app_sv[0] == cur_app_sv[0] and (cur_app_sv[1] - synced_app_sv[1]) >= minor_warn
                    ):
                        warnings.append(
                            f"{rname}: synced-app={hdr.get('synced-app')} lags behind version v{app_ver}"
                        )
                if synced_mcp_sv and cur_mcp_sv:
                    if synced_mcp_sv[0] < cur_mcp_sv[0] or (
                        synced_mcp_sv[0] == cur_mcp_sv[0] and (cur_mcp_sv[1] - synced_mcp_sv[1]) >= 1
                    ):
                        warnings.append(
                            f"{rname}: synced-mcp={hdr.get('synced-mcp')} lags behind version_mcp v{mcp_ver}"
                        )

            # Concise MCP FAQ checks
            ftxt = text_by_file.get(fname, "")
            fclean = strip_fenced_code_blocks(ftxt)
            f_lines = len(ftxt.splitlines())
            if f_lines > max_faq_lines:
                errors.append(f"{fname}: {f_lines} lines exceeds concise FAQ guardrail ({max_faq_lines})")
            if re.search(r"README\.md#", fclean):
                errors.append(f"{fname}: non-ZH MCP FAQ must not link to Chinese 'README.md#' anchor")

            f_exp = explicit_by_file.get(fname, [])
            f_pos = -1
            for req in req_faq_anchors:
                if req not in f_exp:
                    errors.append(f"{fname}: missing required FAQ anchor '<a id=\"{req}\"></a>'")
                else:
                    idx = f_exp.index(req)
                    if idx < f_pos:
                        errors.append(f"{fname}: FAQ anchor '{req}' is out of canonical order")
                    f_pos = idx

            for tool in tools:
                if tool not in ftxt:
                    errors.append(f"{fname}: missing MCP tool '{tool}'")

            f_h2s = [h for h in headings_by_file.get(fname, []) if h[1] == 2]
            faq_h2_counts[fname] = len(f_h2s)

    if len(set(concise_h2_counts.values())) > 1:
        errors.append(f"Concise README H2 count mismatch across languages: {concise_h2_counts}")
    if len(set(faq_h2_counts.values())) > 1:
        errors.append(f"Concise MCP FAQ H2 count mismatch across languages: {faq_h2_counts}")

    # 5. Sponsor banner dimension checks (1400 x 300 default rule)
    if effective_scope in ("sponsors", "all") and sponsors_cfg is not None:
        for item in sponsors_cfg.get("sponsors") or []:
            if not item.get("enabled", True):
                continue
            banners = item.get("banner")
            banner_paths = (
                [banners] if isinstance(banners, str) else list(dict.fromkeys(banners.values()))
            )
            allow_custom = bool(item.get("allow_custom_size", False))
            for rel in banner_paths:
                bp = ROOT / rel
                if not bp.exists():
                    errors.append(f"Sponsor '{item.get('id')}': missing banner image '{rel}'")
                    continue
                dims = get_image_dimensions(bp)
                if dims is None:
                    errors.append(f"Sponsor '{item.get('id')}': could not parse image dimensions for '{rel}'")
                elif not allow_custom and dims != EXPECTED_BANNER_SIZE:
                    errors.append(
                        f"Sponsor '{item.get('id')}': banner '{rel}' is {dims[0]}x{dims[1]}, "
                        f"expected {EXPECTED_BANNER_SIZE[0]}x{EXPECTED_BANNER_SIZE[1]} "
                        f"(set allow_custom_size: true only for explicit merchant exceptions)"
                    )

    # 6. Optional staged commit boundary check
    if args.check_commit_boundary:
        errors.extend(check_commit_boundary())

    # Summary
    print(
        f"Checked {len(all_readme_files)} README files | app=v{app_ver} mcp=v{mcp_ver} "
        f"({len(tools)} tools, {resource_count} resources) | scope={effective_scope}"
    )
    if concise_h2_counts:
        print(f"  Concise README H2 counts: {concise_h2_counts}")
    if faq_h2_counts:
        print(f"  Concise MCP FAQ H2 counts: {faq_h2_counts}")

    for w in warnings:
        print(f"WARNING: {w}")
    for e in errors:
        print(f"ERROR: {e}")

    if errors or (args.strict and warnings):
        print(f"FAILED: {len(errors)} error(s), {len(warnings)} warning(s).")
        return 1

    print(f"OK: 0 errors, {len(warnings)} warning(s).")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="TrendRadar multi-language README sync & check tool")
    sub = parser.add_subparsers(dest="command", required=True)

    p_sync = sub.add_parser("sync", help="Synchronize managed blocks across README files")
    p_sync.add_argument("--scope", choices=["meta", "sponsors", "all"], required=True)
    p_sync.add_argument("--dry-run", action="store_true")
    p_sync.set_defaults(func=cmd_sync)

    p_chk = sub.add_parser("check", help="Validate README sync state, anchors, images, and parity")
    p_chk.add_argument("--scope", choices=["all", "meta", "sponsors"], default="all")
    p_chk.add_argument("--strict", action="store_true")
    p_chk.add_argument("--check-commit-boundary", action="store_true")
    p_chk.set_defaults(func=cmd_check)

    args = parser.parse_args()
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())
