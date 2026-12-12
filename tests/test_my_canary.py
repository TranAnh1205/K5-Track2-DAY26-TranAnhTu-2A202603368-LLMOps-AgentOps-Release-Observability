from lab.canary import StickyRouter


def test_assignment_sticky_when_percent_increases():
    r = StickyRouter()
    r.set_percent(5)
    first = {f"s{i}": r.assign(f"s{i}") for i in range(300)}
    r.set_percent(50)
    assert all(r.assign(k) == v for k, v in first.items())


def test_abort_drains_existing_and_new_go_stable():
    r = StickyRouter()
    r.set_percent(100)
    r.assign("b"); r.assign("a")
    assert r.abort() == ["a", "b"]
    assert r.assign("a") == "canary"   # session cũ giữ nguyên
    assert r.assign("new") == "stable"
