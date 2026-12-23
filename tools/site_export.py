# 채용 보드 db 내용 -> 공개용 보드(GitHub Pages)의 data.json
# 사용: python3 -I site_export.py <jobs 목록 파일> <meta 목록 파일> <출력 data.json>
#   목록 파일: db_list(as_file true) 결과 파일 (한 줄에 문서 하나: id, data, version ...)
# 화면에 쓰는 필드만 내보냄 (meta/excluded·paycheck 같은 내부 기록은 내보내지 않음)
import json, sys, datetime

FIELDS = ["company", "title", "sector", "size", "type", "location", "start", "end", "endNote", "pay", "salary", "sources", "firstSeen"]

def docs(path):
    out = []
    for line in open(path, encoding="utf-8"):
        i = line.find("{")
        if i < 0: continue
        try: d = json.loads(line[i:].strip())
        except ValueError: continue
        if isinstance(d, dict) and "id" in d and isinstance(d.get("data"), dict): out.append(d)
    return out

jobs = [dict(id=d["id"], **{k: d["data"].get(k) for k in FIELDS if d["data"].get(k) not in (None, "")}) for d in docs(sys.argv[1])]
for j in jobs:   # 링크는 https만
    j["sources"] = [{"site": s.get("site", ""), "url": s["url"]} for s in j.get("sources") or [] if str(s.get("url", "")).startswith("https://")]
status = next((d["data"] for d in docs(sys.argv[2]) if d["id"] in ("status", "meta/status")), {})
now = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=9))).strftime("%Y-%m-%d %H:%M")   # 서울 시각
data = {"lastRun": status.get("lastRun", ""), "newCount": status.get("newCount", 0), "exportedAt": now, "jobs": sorted(jobs, key=lambda j: j["id"])}
json.dump(data, open(sys.argv[3], "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
print(len(jobs), "jobs ->", sys.argv[3])
