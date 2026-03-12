from syntax_surgeon import web


def test_index_get():
    client = web.app.test_client()
    resp = client.get("/")
    assert resp.status_code == 200
    assert b"Syntax Surgeon Preview" in resp.data


def test_index_post_valid():
    client = web.app.test_client()
    code = "x=1"
    resp = client.post("/", data={"code": code})
    assert resp.status_code == 200
    assert b"Formatted code" in resp.data


def test_index_post_invalid():
    client = web.app.test_client()
    code = "x="
    resp = client.post("/", data={"code": code})
    assert b"Syntax error detected" in resp.data
