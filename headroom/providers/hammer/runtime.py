"""Runtime helpers for Hammer integrations."""

from __future__ import annotations

import os
from collections.abc import Mapping

from headroom.providers.claude import proxy_base_url as claude_proxy_base_url
from headroom.providers.codex import proxy_base_url as codex_proxy_base_url
from headroom.proxy.project_context import with_project_prefix


def build_launch_env(
    port: int,
    environ: Mapping[str, str] | None = None,
    project: str | None = None,
) -> tuple[dict[str, str], list[str]]:
    """Build environment variables for Hammer through the local proxy.

    Hammer reads ``OPENAI_BASE_URL`` and ``ANTHROPIC_BASE_URL`` directly at
    runtime (no config file rewrite needed). ``project`` (the wrap launch
    directory) is encoded as a ``/p/<name>`` base-URL prefix so the proxy can
    attribute savings per project, same as the Aider/Codex wrappers.
    """
    env = dict(environ or os.environ)
    openai_base_url = with_project_prefix(codex_proxy_base_url(port), project)
    anthropic_base_url = with_project_prefix(claude_proxy_base_url(port), project)
    env["OPENAI_BASE_URL"] = openai_base_url
    env["ANTHROPIC_BASE_URL"] = anthropic_base_url
    return env, [
        f"OPENAI_BASE_URL={openai_base_url}",
        f"ANTHROPIC_BASE_URL={anthropic_base_url}",
    ]
