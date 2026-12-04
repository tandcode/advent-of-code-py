import pytest


def pytest_addoption(parser):
    parser.addoption("--year", action="append", default=[], help="only this year (repeatable), e.g. --year 2025")
    parser.addoption("--day", action="append", default=[], help="only this day (repeatable), e.g. --day 8 --day 9")


def pytest_collection_modifyitems(config, items):
    years = set(config.getoption("--year"))
    days = {f"d{int(d):02d}" for d in config.getoption("--day")}
    if not (years or days):
        return
    keep, drop = [], []
    for item in items:
        p = getattr(item, "callspec", None) and item.callspec.params
        ok = p and (not years or p["year"] in years) and (not days or p["day"] in days)
        (keep if ok else drop).append(item)
    config.hook.pytest_deselected(items=drop)
    items[:] = keep


# Not pytest_terminal_summary: PyCharm runs pytest with --no-summary, which skips that hook.
@pytest.hookimpl(wrapper=True, tryfirst=True)
def pytest_sessionfinish(session):
    yield
    terminalreporter = session.config.pluginmanager.get_plugin("terminalreporter")
    if terminalreporter is None:
        return
    reports = [
        r
        for outcome in ("passed", "failed")
        for r in terminalreporter.stats.get(outcome, [])
        if r.when == "call"
    ]
    if not reports:
        return
    terminalreporter.section("runtimes")
    for r in sorted(reports, key=lambda r: r.nodeid):
        terminalreporter.write_line(f"{r.duration * 1000:10.2f} ms  {r.outcome:6}  {r.nodeid}")
    terminalreporter.write_line(f"{sum(r.duration for r in reports) * 1000:10.2f} ms  total")
