"""Render the LCM baseline task report after an Ansible pull."""

from collections import defaultdict
from pathlib import Path

from ansible.plugins.callback import CallbackBase
from jinja2 import Environment, FileSystemLoader, StrictUndefined


DOCUMENTATION = """
name: lcm_pull_report
type: stdout
short_description: Print the LCM baseline task report
description:
  - Aggregate baseline task results by host and tag and render the pull report.
"""

STATUS_PRIORITY = {
    "NOT RUN": 0,
    "UNREACHABLE": 1,
    "FAILED": 2,
    "SKIPPED": 3,
    "OK": 4,
    "CHANGED": 5,
}

STATUS_WIDTH = 7

class _ReportStatuses(dict):
    def __missing__(self, key):
        return "NOT RUN".ljust(STATUS_WIDTH)

class CallbackModule(CallbackBase):
    CALLBACK_VERSION = 2.0
    CALLBACK_TYPE = "stdout"
    CALLBACK_NAME = "lcm_pull_report"

    def __init__(self):
        super().__init__()
        self._statuses = defaultdict(lambda: defaultdict(lambda: "NOT RUN"))

    def _record(self, result, status):
        task = result._task
        host = result._host.get_name()

        # A block can supply a report tag even when its children have distinct tags.
        statuses = self._statuses[host]
        tag = (task.name or "").rpartition("@")[2].strip()
        if STATUS_PRIORITY[status] > STATUS_PRIORITY[statuses[tag]]:
            statuses[tag] = status

    def v2_runner_on_ok(self, result):
        self._record(result, "CHANGED" if result.is_changed() else "OK")

    def v2_runner_on_skipped(self, result):
        self._record(result, "SKIPPED")

    def v2_runner_on_failed(self, result, ignore_errors=False):
        self._record(result, "FAILED")

    def v2_runner_on_unreachable(self, result):
        self._record(result, "UNREACHABLE")

    def v2_playbook_on_no_hosts_matched(self):
        self._display.display("No hosts matched.", stderr=True)

    def v2_playbook_on_stats(self, stats):
        assets_dir = Path(__file__).resolve().parents[1]
        env = Environment(loader=FileSystemLoader(assets_dir), undefined=StrictUndefined)
        template = env.get_template("ansible-pull-report.j2")
        hosts = sorted(stats.processed.keys() | self._statuses.keys())

        for host in hosts:
            if len(hosts) > 1:
                self._display.display(f"Host {host}")

            # Pad only when rendering, so the template sees the same
            # fixed-width values it always did.
            padded_status = {
                tag: status.ljust(STATUS_WIDTH)
                for tag, status in self._statuses[host].items()
            }
            self._display.display(template.render(pull_status=padded_status))
