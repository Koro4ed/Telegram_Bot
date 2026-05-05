import fakeredis

def test_redis_store():
    r = fakeredis.FakeRedis()

    r.set("user:1", "token123")
    value = r.get("user:1")

    assert value == b"token123"
