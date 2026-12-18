"""Add the archived documentation notice to every archived page."""

NOTICE = """<div class="archive-doc-notice" role="note" aria-label="Archived documentation notice" markdown="1">

**You're viewing old documentation: Kepler v0.9.0 and below**

This page documents Kepler’s legacy eBPF-based architecture, replaced in
v0.10.0. These releases are no longer maintained or supported. For current
installation and configuration instructions, start with our
[installation guide](https://sustainable-computing.io/kepler/installation/guide/)
and [configuration guide](https://sustainable-computing.io/kepler/usage/configuration/).
Want the backstory? [Read about the v0.10.0 rewrite](https://sustainable-computing.io/blog/kepler-0-10-rewrite/).

</div>
"""

NOTICE_ZH = """<div class="archive-doc-notice" role="note" aria-label="旧版文档提示" markdown="1">

**您正在查看旧版文档：Kepler v0.9.0 及更早版本**

本页介绍 Kepler 早期基于 eBPF 的架构，该架构已在 v0.10.0 中被替换。这些版本已停止维护和支持。如需最新的安装和配置说明，请参阅我们的[安装指南](https://sustainable-computing.io/zh/kepler/installation/guide/)和[配置指南](https://sustainable-computing.io/zh/kepler/usage/configuration/)。想了解这次变化的背景？[阅读关于 v0.10.0 重写的博客文章](https://sustainable-computing.io/blog/kepler-0-10-rewrite/)。

</div>
"""


def on_page_markdown(markdown, *, page, config, **kwargs):
    """Prepend the notice to pages sourced from docs/archive/."""
    if page.file.src_uri.startswith("archive/"):
        notice = NOTICE_ZH if config.plugins["i18n"].current_language == "zh" else NOTICE
        return f"{notice}\n\n{markdown}"
    return markdown
