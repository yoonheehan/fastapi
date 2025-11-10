from .init import conn, curs, IntegrityError
from error import Missing, Duplicate
from model.creature import Creature

# 테이블 생성
curs.execute(
    """
    create table if not exists creature(
        name text primary key,
        description text,
        country text,
        area text,
        aka text
    )
    """
)


def row_to_model(row: tuple) -> Creature:
    name, description, country, area, aka = row
    return Creature(
        name=name,
        description=description,
        country=country,
        area=area,
        aka=aka,
    )


def model_to_dict(creature: Creature) -> dict:
    return creature.model_dump()


def get_one(name: str) -> Creature:
    qry = "select * from creature where name=:name"
    params = {"name": name}
    curs.execute(qry, params)
    row = curs.fetchone()
    if row:
        return row_to_model(row)
    else:
        raise Missing(msg=f"Creature {name} not found")


def get_all() -> list[Creature]:
    qry = "select * from creature"
    curs.execute(qry)
    rows = list(curs.fetchall())
    return [row_to_model(row) for row in rows]


def create(creature: Creature):
    if not creature:
        return None
    qry = """insert into creature
             (name, description, country, area, aka)
             values
             (:name, :description, :country, :area, :aka)"""
    params = model_to_dict(creature)
    try:
        curs.execute(qry, params)
    except IntegrityError:
        # name이 PK니까 이미 존재하면 Duplicate로 처리
        raise Duplicate(msg=f"Creature {creature.name} already exist")
    return get_one(creature.name)


def modify(name: str, creature: Creature):
    qry = """
        update creature
        set
            country = :country,
            name = :name,
            description = :description,
            area = :area,
            aka = :aka
        where name = :name_orig
    """
    params = model_to_dict(creature)
    # 여기서 name은 "원래 키(수정 대상)"으로 쓰고,
    # creature.name 은 "바꾸고 싶은 최종 name"
    params["name_orig"] = name

    curs.execute(qry, params)

    if curs.rowcount == 1:
        return get_one(creature.name)
    else:
        raise Missing(msg=f"Creature {name} not found")


def replace(creature: Creature):
    # 아직 의미 정의 안 된 것 같아서 explorer랑 동일하게 둠
    return creature


def delete(name: str):
    qry = "delete from creature where name = :name"
    params = {"name": name}
    curs.execute(qry, params)
    if curs.rowcount != 1:
        raise Missing(msg=f"Creature {name} not found")
