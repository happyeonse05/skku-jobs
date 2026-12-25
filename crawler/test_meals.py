# -*- coding: utf-8 -*-
"""python crawler/test_meals.py — 끼니 제목이 메뉴에 섞이지 않는지 확인"""
import meals

class R:
    text = "<div>중식</div><div>공통</div><div>11:30~13:30</div><div>칼국수,배추김치</div><div>*6,000*</div><div>석식</div><div>공통</div><div>17:30~19:00</div><div>계란찜,석식용 도시락</div>"
    apparent_encoding = "utf-8"
    def raise_for_status(self): pass

meals.requests.get = lambda *a, **k: R()
got = meals.crawl_day(meals.TODAY)
assert got == {"lunch": ["칼국수", "배추김치"], "dinner": ["계란찜", "석식용 도시락"]}, got
print("ok", got)
