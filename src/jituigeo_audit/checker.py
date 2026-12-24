"""Core GEO (Generative Engine Optimization) HTML & AI crawler readiness checker."""

from __future__ import annotations

import json
import re
import urllib.error
import urllib.parse
import urllib.request
from dataclasses import asdict, dataclass, field
from html.parser import HTMLParser
from typing import Dict, List, Optional


AI_BOTS = ["Bingbot", "GPTBot", "OAI-SearchBot", "PerplexityBot", "ClaudeBot", "Baiduspider"]


class _StructureParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.in_title = False
        self.in_script = False
        self.in_style = False
        self.script_type = ""
        self.title = ""
        self.h1_count = 0
        self.h2_count = 0
        self.h3_count = 0
        self.table_count = 0
        self.json_ld_blocks: List[str] = []
        self._current_script: List[str] = []
        self.text_chunks: List[str] = []
        self.meta_description = ""

    def handle_starttag(self, tag: str, attrs: List[tuple[str, Optional[str]]]) -> None:
        t = tag.lower()
        attr_map = {k.lower(): (v or "") for k, v in attrs}
        if t == "title":
            self.in_title = True
        elif t == "h1":
            self.h1_count += 1
        elif t == "h2":
            self.h2_count += 1
        elif t == "h3":
            self.h3_count += 1
        elif t == "table":
            self.table_count += 1
        elif t == "meta" and attr_map.get("name", "").lower() == "description":
            self.meta_description = attr_map.get("content", "").strip()
        elif t == "script":
            self.in_script = True
            self.script_type = attr_map.get("type", "").lower()
            self._current_script = []
        elif t == "style":
            self.in_style = True

    def handle_endtag(self, tag: str) -> None:
        t = tag.lower()
        if t == "title":
            self.in_title = False
        elif t == "script":
            if "ld+json" in self.script_type:
                self.json_ld_blocks.append("".join(self._current_script).strip())
            self.in_script = False
            self.script_type = ""
        elif t == "style":
            self.in_style = False

    def handle_data(self, data: str) -> None:
        if self.in_title:
            self.title += data
        elif self.in_script:
            if "ld+json" in self.script_type:
                self._current_script.append(data)
        elif not self.in_style:
            cleaned = data.strip()
            if cleaned:
                self.text_chunks.append(cleaned)


@dataclass
class GeoAuditReport:
    url: str
    score: int
    title: str
    meta_description_length: int
    visible_text_chars: int
    ssr_friendly: bool
    h1_count: int
    h2_count: int
    h3_count: int
    table_count: int
    has_faq_pattern: bool
    json_ld_count: int
    has_llms_txt: Optional[bool] = None
    robots_blocked_bots: List[str] = field(default_factory=list)
    recommendations: List[str] = field(default_factory=list)

    def to_json(self) -> str:
        return json.dumps(asdict(self), ensure_ascii=False, indent=2)

    def to_markdown(self) -> str:
        lines = [
            f"# GEO Readiness Audit Report",
            f"- **Target URL**: {self.url}",
            f"- **Overall GEO Score**: **{self.score} / 100**",
            f"- **Title**: {self.title or '(missing)'}",
            "",
            "| Check Item | Value | Status |",
            "| :--- | :--- | :--- |",
            f"| Static Visible Text (SSR Check) | {self.visible_text_chars} chars | {'PASS' if self.ssr_friendly else 'WARN (Low static text / SPA risk)'} |",
            f"| Heading Hierarchy (H1/H2/H3) | {self.h1_count} / {self.h2_count} / {self.h3_count} | {'PASS' if self.h1_count >= 1 and self.h2_count >= 2 else 'IMPROVE'} |",
            f"| Comparison Tables (`<table>`) | {self.table_count} | {'PASS' if self.table_count >= 1 else 'IMPROVE'} |",
            f"| FAQ Q&A Pattern | {'Detected' if self.has_faq_pattern else 'Not found'} | {'PASS' if self.has_faq_pattern else 'IMPROVE'} |",
            f"| Schema.org JSON-LD | {self.json_ld_count} block(s) | {'PASS' if self.json_ld_count >= 1 else 'IMPROVE'} |",
            f"| `/llms.txt` Discovery File | {self.has_llms_txt} | {'PASS' if self.has_llms_txt else 'OPTIONAL'} |",
            f"| Blocked AI Crawlers (`robots.txt`) | {', '.join(self.robots_blocked_bots) or 'None'} | {'PASS' if not self.robots_blocked_bots else 'FAIL'} |",
            "",
            "## Actionable Recommendations",
        ]
        if not self.recommendations:
            lines.append("- Great job! Core GEO structural & crawler signals look healthy.")
        else:
            for idx, rec in enumerate(self.recommendations, 1):
                lines.append(f"{idx}. {rec}")
        return "\n".join(lines)


def _check_robots_disallow(robots_txt: str) -> List[str]:
    blocked: List[str] = []
    current_agents: List[str] = []
    for raw_line in robots_txt.splitlines():
        line = raw_line.split("#", 1)[0].strip()
        if not line or ":" not in line:
            continue
        key, val = [p.strip() for p in line.split(":", 1)]
        kl = key.lower()
        if kl == "user-agent":
            current_agents = [val]
        elif kl == "disallow" and val == "/":
            for agent in current_agents:
                if agent == "*":
                    return list(AI_BOTS)
                for bot in AI_BOTS:
                    if bot.lower() == agent.lower() and bot not in blocked:
                        blocked.append(bot)
    return blocked


def audit_html(
    html: str,
    url: str = "inline://html",
    has_llms_txt: Optional[bool] = None,
    robots_txt: Optional[str] = None,
) -> GeoAuditReport:
    parser = _StructureParser()
    parser.feed(html)
    visible_text = " ".join(parser.text_chunks)
    text_len = len(visible_text)
    ssr_friendly = text_len >= 400
    has_faq = bool(re.search(r"(FAQ|常见问题|Q1[:：]|Frequently Asked Questions)", visible_text, re.I))
    blocked_bots = _check_robots_disallow(robots_txt) if robots_txt else []

    score = 0
    recs: List[str] = []

    if parser.title.strip():
        score += 10
    else:
        recs.append("Add a descriptive `<title>` aligned with natural-language AI search queries.")

    if len(parser.meta_description) >= 30:
        score += 10
    else:
        recs.append("Provide a concise `<meta name='description'>` (50-160 chars) summarizing core entities.")

    if ssr_friendly:
        score += 25
    else:
        recs.append("Static HTML text is too short (<400 chars). Use SSR/SSG instead of client-only SPA rendering so AI crawlers (Bingbot/DeepSeek) can index the full body.")

    if parser.h1_count >= 1 and parser.h2_count >= 2:
        score += 15
    else:
        recs.append("Structure the page with 1 `<h1>` and multiple `<h2>` sections for RAG chunk-friendly extraction.")

    if parser.table_count >= 1:
        score += 10
    else:
        recs.append("Add structured HTML `<table>` comparisons (pricing, specs, or capability matrices) to improve LLM citation probability.")

    if has_faq:
        score += 10
    else:
        recs.append("Add a BLUF-style FAQ section (`Q1/Q2...`) directly answering high-intent long-tail queries.")

    if len(parser.json_ld_blocks) >= 1:
        score += 10
    else:
        recs.append("Embed Schema.org JSON-LD (`Organization`, `SoftwareApplication`, or `FAQPage`) to strengthen entity disambiguation.")

    if not blocked_bots:
        score += 10
    else:
        recs.append(f"Unblock AI search crawlers in `robots.txt`: {', '.join(blocked_bots)}.")

    if has_llms_txt is False:
        recs.append("Consider publishing `/llms.txt` at your site root to guide LLM crawlers to authoritative product & pricing docs.")

    return GeoAuditReport(
        url=url,
        score=min(score, 100),
        title=parser.title.strip(),
        meta_description_length=len(parser.meta_description),
        visible_text_chars=text_len,
        ssr_friendly=ssr_friendly,
        h1_count=parser.h1_count,
        h2_count=parser.h2_count,
        h3_count=parser.h3_count,
        table_count=parser.table_count,
        has_faq_pattern=has_faq,
        json_ld_count=len(parser.json_ld_blocks),
        has_llms_txt=has_llms_txt,
        robots_blocked_bots=blocked_bots,
        recommendations=recs,
    )


def _fetch_text(url: str, timeout: int = 12) -> Optional[str]:
    req = urllib.request.Request(url, headers={"User-Agent": "JiTuiGEO-Audit/1.0 (+https://www.jituigeo.cn)"})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            if resp.status >= 400:
                return None
            return resp.read().decode("utf-8", errors="replace")
    except (urllib.error.URLError, TimeoutError, ValueError):
        return None


def audit_url(url: str, timeout: int = 12) -> GeoAuditReport:
    if not url.startswith(("http://", "https://")):
        url = "https://" + url
    html = _fetch_text(url, timeout=timeout)
    if html is None:
        raise RuntimeError(f"Failed to fetch URL: {url}")
    parsed = urllib.parse.urlparse(url)
    root = f"{parsed.scheme}://{parsed.netloc}"
    robots_txt = _fetch_text(f"{root}/robots.txt", timeout=timeout)
    llms_txt = _fetch_text(f"{root}/llms.txt", timeout=timeout)
    return audit_html(
        html=html,
        url=url,
        has_llms_txt=bool(llms_txt and len(llms_txt.strip()) > 20),
        robots_txt=robots_txt,
    )
