"""Tests for wary.cli module."""

import pytest
from click.testing import CliRunner

from wary import cli


@pytest.mark.parametrize("status", ["pass", "fail"])
def test_test_command_prints_the_result_of_each_dependent(monkeypatch, status):
    """The results are those of TestResult, keyed by ``downstream_package``."""

    class Orchestrator:
        def test_all_dependents(self, upstream, version, graph):
            return [
                {"downstream_package": name, "status": status} for name in ("one", "two")
            ]

    monkeypatch.setattr(cli, "DependencyGraph", dict)
    monkeypatch.setattr(cli, "TestOrchestrator", Orchestrator)
    result = CliRunner().invoke(cli.cli, ["test", "upstream", "1.0"])
    assert result.exception is None
    assert f"one: {status}" in result.output and f"two: {status}" in result.output
