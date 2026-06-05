"""Mock WeRead data for testing without an API key."""
from datetime import date, timedelta
import random

random.seed(42)

BOOKSHELF = [
    {"title": "百年孤独", "author": "加西亚·马尔克斯", "category": "文学小说",
     "total_pages": 480, "progress": 0.85, "reading_time": 720},
    {"title": "活着", "author": "余华", "category": "文学小说",
     "total_pages": 200, "progress": 1.0, "reading_time": 450},
    {"title": "投资最重要的事", "author": "霍华德·马克斯", "category": "商业",
     "total_pages": 280, "progress": 0.95, "reading_time": 540},
    {"title": "穷查理宝典", "author": "查理·芒格", "category": "商业",
     "total_pages": 560, "progress": 0.42, "reading_time": 380},
    {"title": "刻意练习", "author": "安德斯·艾利克森", "category": "心理",
     "total_pages": 320, "progress": 1.0, "reading_time": 410},
    {"title": "三体", "author": "刘慈欣", "category": "科技",
     "total_pages": 400, "progress": 0.75, "reading_time": 680},
    {"title": "万历十五年", "author": "黄仁宇", "category": "历史",
     "total_pages": 360, "progress": 0.60, "reading_time": 520},
    {"title": "原则", "author": "瑞·达利欧", "category": "商业",
     "total_pages": 540, "progress": 1.0, "reading_time": 820},
]

HIGHLIGHTS = [
    {"book_title": "投资最重要的事", "text": "风险不是波动率,风险是永久亏损的可能性。",
     "chapter": "第五章", "date": "2026-05-28"},
    {"book_title": "穷查理宝典", "text": "反过来想,总是反过来想。",
     "chapter": "第三章", "date": "2026-05-25"},
    {"book_title": "百年孤独", "text": "时间是好生意的朋友,坏生意的敌人。",
     "chapter": "第七章", "date": "2026-05-22"},
    {"book_title": "原则", "text": "判断比智商重要,纪律比判断重要。",
     "chapter": "第二章", "date": "2026-05-20"},
    {"book_title": "刻意练习", "text": "专注于过程,结果会自然到来。",
     "chapter": "第四章", "date": "2026-05-15"},
    {"book_title": "活着", "text": "人是为活着本身而活着,而不是为活着之外的任何事物。",
     "chapter": "第八章", "date": "2026-05-10"},
]


def _gen_daily():
    data = {}
    today = date.today()
    start = today - timedelta(days=60)
    d = start
    while d <= today:
        if random.random() < 0.7:
            data[d.isoformat()] = {
                "minutes": random.choices(
                    [random.randint(5,25), random.randint(20,55),
                     random.randint(45,95), random.randint(85,160)],
                    weights=[40, 30, 20, 10]
                )[0],
                "books_read": random.choice([1, 1, 2]),
                "highlights_added": random.randint(0, 6),
            }
        d += timedelta(days=1)
    return data


DAILY_STATS = _gen_daily()
