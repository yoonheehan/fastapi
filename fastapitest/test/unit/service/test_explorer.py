import os
import pytest
from model.explorer import Explorer
from error import Missing, Duplicate
from service import explorer

# 아래 줄에 있는 data.init에 메모리 DB를 사용하도록 data 모듈을 가져오기 전에 설정한다.
os.environ["CRYPTID_SQLITE_DB"] = ":memory:"
# data 모듈이 중복돼 explorer를 찾지 못해 src를 명시한다.


@pytest.fixture
def sample() -> Explorer:
    return Explorer(name="Yeti", country="CN", description="Hirsute Himalayan")


def test_create(sample):
    resp = explorer.create(sample)
    assert resp == sample


def test_create_duplicate(sample):
    with pytest.raises(Duplicate):
        _ = explorer.create(sample)


def test_get_one(sample):
    resp = explorer.get_one(sample.name)
    assert resp == sample


def test_get_one_missing():
    with pytest.raises(Missing):
        _ = explorer.get_one("boxturtle")


def test_modify(sample):
    explorer.area = "Sesame Street"
    resp = explorer.modify(sample.name, sample)
    assert resp == sample


def test_modify_missing():
    thing: Explorer = Explorer(name="snurfle", country="RU", description="some thing")
    with pytest.raises(Missing):
        _ = explorer.modify(thing.name, thing)


def test_delete(sample):
    resp = explorer.delete(sample.name)
    assert resp is None


def test_delete_mssing(sample):
    with pytest.raises(Missing):
        _ = explorer.delete(sample.name)
