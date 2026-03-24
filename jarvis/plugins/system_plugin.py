"""System information plugin."""

from __future__ import annotations

import platform

from jarvis.plugins.base import Plugin


class SystemPlugin(Plugin):
    name = "system"
    description = "Display system information"

    def execute(self, args: str) -> str:
        info = {
            "OS": f"{platform.system()} {platform.release()}",
            "Architecture": platform.machine(),
            "Python": platform.python_version(),
            "Hostname": platform.node(),
            "Processor": platform.processor() or "N/A",
        }
        lines = [f"  {k}: {v}" for k, v in info.items()]
        return "System Information\n" + "\n".join(lines)
