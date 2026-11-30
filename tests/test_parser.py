from src.parser import parse_line

VALID = '192.168.1.10 - - [10/Oct/2026:13:55:36 +0530] "GET /index.html HTTP/1.1" 200 2326'


def test_valid_line_fields():
    r = parse_line(VALID)
    assert r["ip"] == "192.168.1.10"
    assert r["method"] == "GET"
    assert r["path"] == "/index.html"
    assert r["status"] == 200
    assert r["size"] == 2326


def test_status_and_size_are_ints():
    r = parse_line(VALID)
    assert isinstance(r["status"], int) and isinstance(r["size"], int)


def test_garbage_returns_none():
    assert parse_line("this is not a valid log line") is None


def test_empty_returns_none():
    assert parse_line("") is None


def test_dash_size_becomes_zero():
    line = '10.0.0.1 - - [10/Oct/2026:13:55:36 +0530] "GET / HTTP/1.1" 304 -'
    assert parse_line(line)["size"] == 0
