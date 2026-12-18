# GitHub Actions에서 네이버 부동산 접속이 되는지 한 번만 시험 (요청 2건)
import json, sys, requests
UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/130.0.0.0 Safari/537.36")
B = "https://fin.land.naver.com"
s = requests.Session()
s.headers.update({"User-Agent": UA, "Accept": "application/json, text/plain, */*",
                  "Accept-Language": "ko-KR,ko;q=0.9", "Origin": B, "Referer": B + "/"})
ok = True
try:
    r = s.post(B + "/front-api/v1/complex/article/list", timeout=60,
               headers={"Referer": f"{B}/complexes/3299"},
               json={"complexNumber": 3299, "tradeTypes": ["A1"], "pyeongTypes": [], "dongNumbers": [],
                     "userChannelType": "PC", "articleSortType": "PRICE_ASC", "isNegotiable": False,
                     "size": 30, "page": 0})
    print("article/list status", r.status_code)
    try:
        n = len(r.json()["result"]["list"]); print("articles on page 1:", n); ok = ok and n > 0
    except Exception:
        print("body head:", r.text[:300]); ok = False
except Exception as e:
    print("article/list error", e); ok = False
try:
    print("naver main", requests.get("https://land.naver.com/", headers={"User-Agent": UA}, timeout=30).status_code)
except Exception as e:
    print("naver main error", e)
print("RESULT:", "OK" if ok else "BLOCKED")
sys.exit(0 if ok else 1)
