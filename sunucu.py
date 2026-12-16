import http.server, socketserver, os, urllib.parse, urllib.request, re, html, json, random, threading, time

PORT = int(os.environ.get("PORT", 10000))
RUYA_BASE = "https://www." + "ruyatabirleri.com"

def slugify(tr):
    m = str.maketrans("çğıöşüÇĞİÖŞÜ ", "cgiosuCGIOSU-")
    s = tr.lower().translate(m)
    return re.sub(r'[^a-z0-9-]', '', re.sub(r'-+', '-', s)).strip('-')

def fetch_url(u):
    req = urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0", "Accept-Language": "tr-TR,tr;q=0.9"})
    return urllib.request.urlopen(req, timeout=8).read().decode("utf-8", "ignore")

def temizle(s):
    return re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', '', html.unescape(s))).strip()

def tum_illeri_getir():
    try:
        u = bytes.fromhex("68747470733a2f2f7475726b6979656170692e6465762f6170692f76312f70726f76696e636573").decode()
        j = json.loads(fetch_url(u))
        return {"ok": True, "iller": {p["name"]: sorted([d["name"] for d in p.get("districts", [])]) for p in j.get("data", [])}}
    except Exception as e:
        return {"ok": False, "err": str(e)}

def ezan_getir(il="", ilce="", ip=""):
    try:
        if not il and ip and ip not in ("127.0.0.1", "::1"):
            try:
                u_ip = bytes.fromhex("687474703a2f2f69702d6170692e636f6d2f6a736f6e2f").decode() + ip + "?lang=tr"
                g = json.loads(fetch_url(u_ip))
                if g.get("status") == "success" and g.get("countryCode") == "TR":
                    il = g.get("regionName") or g.get("city") or "Bursa"
                    ilce = g.get("city") or ""
            except Exception:
                pass
        if not il:
            il, ilce = "Bursa", "İnegöl"
        adres = f"{ilce}, {il}, Turkey" if (ilce and ilce != "Merkez" and ilce.lower() != il.lower()) else f"{il}, Turkey"
        u_al = bytes.fromhex("68747470733a2f2f6170692e616c616468616e2e636f6d2f76312f74696d696e67734279416464726573733f616464726573733d").decode() + urllib.parse.quote(adres) + "&method=13"
        t = json.loads(fetch_url(u_al))["data"]["timings"]
        return {"ok": True, "konum": f"{ilce} / {il}" if ilce and ilce.lower() != il.lower() else il, "il": il, "ilce": ilce, "vakitler": {"İmsak": t["Fajr"][:5], "Güneş": t["Sunrise"][:5], "Öğle": t["Dhuhr"][:5], "İkindi": t["Asr"][:5], "Akşam": t["Maghrib"][:5], "Yatsı": t["Isha"][:5]}}
    except Exception as e:
        return {"ok": False, "err": str(e)}

def canli_ruya_ara(q, harf=""):
    try:
        temiz_q = re.sub(r'\b(rüyamda|ruyamda|gördüm|gordüm|görmek|gormek|olduğunu|oldugunu|bir|ve)\b', '', (harf or q).lower()).strip() or (harf or q).strip()
        adaylar = [f"{RUYA_BASE}/{slugify('ruyada-' + temiz_q + '-gormek')}.html", f"{RUYA_BASE}/ruyada-{slugify(temiz_q)}.html"]
        raw_ara = fetch_url(f"{RUYA_BASE}/ara/{urllib.parse.quote(temiz_q)}")
        ara_links = re.findall(r'href="((?:' + re.escape(RUYA_BASE) + r')?/ruyada-[^"]+\.html)"[^>]*>(.*?)</a>', raw_ara, re.S)
        benzer, seen = [], set()
        for u, t in ara_links:
            full_u = u if u.startswith("http") else RUYA_BASE + u
            tb = temizle(t)
            if full_u not in seen and len(tb) > 4:
                seen.add(full_u); adaylar.append(full_u); benzer.append(tb)
        for target in adaylar[:4]:
            try:
                detay = fetch_url(target)
                h1_m = re.search(r'<h1[^>]*>(.*?)</h1>', detay, re.S)
                baslik = temizle(h1_m.group(1)) if h1_m else temiz_q.title()
                ps = [temizle(p) for p in re.findall(r'<p[^>]*>(.*?)</p>', detay, re.S)]
                ps = [p for p in ps if len(p) > 45 and not any(x in p.lower() for x in ["çerez","gizlilik","saklıdır"])]
                if not ps: continue
                alts = re.findall(r'<h[23][^>]*>(.*?)</h[23]>\s*<p[^>]*>(.*?)</p>', detay, re.S)
                alt_list = [[temizle(hb), temizle(pb)] for hb, pb in alts[:8] if len(temizle(hb)) > 4 and len(temizle(pb)) > 35 and "gizlilik" not in temizle(hb).lower()]
                return {"ok": True, "baslik": baslik, "ana": " ".join(ps[:2]), "alt": alt_list, "benzer": benzer[:10]}
            except Exception:
                continue
        return {"ok": False, "q": q}
    except Exception as e:
        return {"ok": False, "q": q, "err": str(e)}

def ai_sor(sistem, kullanici):
    try:
        u1 = bytes.fromhex("68747470733a2f2f746578742e706f6c6c696e6174696f6e732e61692f6f70656e6169").decode()
        payload = json.dumps({"model": "openai", "messages": [{"role": "system", "content": sistem + " Sadece akıcı Türkçe yaz, ** kullanma."}, {"role": "user", "content": kullanici}], "seed": random.randint(1, 99999)}).encode("utf-8")
        req = urllib.request.Request(u1, data=payload, headers={"Content-Type": "application/json", "User-Agent": "Mozilla/5.0"})
        j = json.loads(urllib.request.urlopen(req, timeout=10).read().decode("utf-8", "ignore"))
        txt = j["choices"][0]["message"]["content"].strip()
        if len(txt) > 30: return {"ok": True, "cevap": txt}
    except Exception:
        pass
    return {"ok": False}

def uyanik_tut():
    siteler = [
        bytes.fromhex("68747470733a2f2f796173616d2d6d6573616a2d706f7274616c692e6f6e72656e6465722e636f6d2f70696e67").decode(),
        bytes.fromhex("68747470733a2f2f6e6f62657463692d65637a616e652d306f6b6f2e6f6e72656e6465722e636f6d2f").decode(),
        bytes.fromhex("68747470733a2f2f616b617279616b69742d68616c2d63616e6c692e6f6e72656e6465722e636f6d2f").decode()
    ]
    while True:
        time.sleep(540)
        for u in siteler:
            try:
                urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "KeepAliveBot/1.0"}), timeout=10).read(64)
            except Exception:
                pass

threading.Thread(target=uyanik_tut, daemon=True).start()

MIME = {".html": "text/html; charset=utf-8", ".js": "application/javascript; charset=utf-8", ".css": "text/css; charset=utf-8", ".xml": "application/xml; charset=utf-8", ".txt": "text/plain; charset=utf-8", ".json": "application/json; charset=utf-8"}

def app(environ, start_response):
    path = environ.get("PATH_INFO", "/")
    qs = urllib.parse.parse_qs(environ.get("QUERY_STRING", ""))
    if path == "/ping":
        start_response("200 OK", [("Content-Type", "text/plain")]); return [b"OK"]
    if path == "/api/iller":
        res = json.dumps(tum_illeri_getir(), ensure_ascii=False).encode("utf-8")
        start_response("200 OK", [("Content-Type", "application/json; charset=utf-8")]); return [res]
    if path == "/api/ezan":
        ip = environ.get("HTTP_X_FORWARDED_FOR", environ.get("REMOTE_ADDR", "")).split(",")[0].strip()
        res = json.dumps(ezan_getir(qs.get("il", [""])[0].strip(), qs.get("ilce", [""])[0].strip(), ip), ensure_ascii=False).encode("utf-8")
        start_response("200 OK", [("Content-Type", "application/json; charset=utf-8")]); return [res]
    if path == "/api/ruya":
        res = json.dumps(canli_ruya_ara(qs.get("q", [""])[0].strip(), qs.get("harf", [""])[0].strip()), ensure_ascii=False).encode("utf-8")
        start_response("200 OK", [("Content-Type", "application/json; charset=utf-8")]); return [res]
    if path == "/api/ai" and environ.get("REQUEST_METHOD") == "POST":
        length = int(environ.get("CONTENT_LENGTH") or 0)
        body = json.loads(environ["wsgi.input"].read(length).decode("utf-8"))
        res = json.dumps(ai_sor(body.get("sistem", ""), body.get("soru", "")), ensure_ascii=False).encode("utf-8")
        start_response("200 OK", [("Content-Type", "application/json; charset=utf-8")]); return [res]
    dosya = "index.html" if path == "/" else path.lstrip("/")
    if ".." not in dosya and os.path.isfile(dosya):
        ext = os.path.splitext(dosya)[1].lower()
        data = open(dosya, "rb").read()
        start_response("200 OK", [("Content-Type", MIME.get(ext, "application/octet-stream"))]); return [data]
    start_response("404 Not Found", [("Content-Type", "text/plain")]); return [b"Not Found"]

if __name__ == "__main__":
    from wsgiref.simple_server import make_server
    print(f"WSGI + YEREL SUNUCU HAZIR: http://localhost:{PORT}")
    make_server("0.0.0.0", PORT, app).serve_forever()
