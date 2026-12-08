# -*- coding: utf-8 -*-
"""產生〈百工百業〉全部課程：python3 jobgen.py [職業 id ...]
讀取 job_*.py 的 JOBS 清單，寫出 topics/job-<id>/、js/kjob.js，並更新 data/topics.js。"""
import io, os, sys, glob, types, importlib
import gen, kjob

HERE = os.path.dirname(os.path.abspath(__file__))
REQ = ["id", "n", "i", "en", "what", "where", "day", "rhy", "al", "tk", "tl", "path", "lic", "tr", "r", "pay", "car", "hard", "joy", "ill", "fut", "ai"]


def load():
    jobs = []
    for sec, _ in kjob.SECTORS:
        f = os.path.join(HERE, "job_%s.py" % sec)
        if not os.path.exists(f):
            continue
        m = importlib.import_module("job_%s" % sec)
        for j in m.JOBS:
            j["sec"] = sec
            miss = [k for k in REQ if k not in j]
            assert not miss, (j.get("id"), miss)
            assert len(j["r"]) == 6 and len(j["tk"]) == 3 and len(j["day"]) >= 5, j["id"]
            jobs.append(j)
    ids = [j["id"] for j in jobs]
    assert len(ids) == len(set(ids)), "duplicate ids"
    return jobs


def ensure_category():
    p = os.path.join(gen.REPO, "data", "topics.js")
    s = io.open(p, encoding="utf-8").read()
    if u'id: "jobs"' not in s:
        a = u'    { id: "growth", label: "自我成長", icon: "🌱" }'
        assert a in s
        s = s.replace(a, a + u',\n    { id: "jobs", label: "百工百業", icon: "👷" }', 1)
        io.open(p, "w", encoding="utf-8").write(s)


def main(only):
    jobs = load()
    ensure_category()
    kjob.write_js(gen.REPO, jobs)
    for j in jobs:
        if only and j["id"] not in only:
            continue
        T, M, R = kjob.build(j, jobs)
        name = "_job_" + j["id"].replace("-", "_")
        mod = types.ModuleType(name)
        mod.TOPIC, mod.MODULES, mod.REFERENCES = T, M, R
        sys.modules[name] = mod
        gen.build(name)
    print("jobs:", len(jobs))


if __name__ == "__main__":
    main(sys.argv[1:])
