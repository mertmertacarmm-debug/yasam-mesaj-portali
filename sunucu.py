import threading, time
﻿import http.server, socketserver, os, urllib.parse, urllib.request, re, html, json, random

PORT = int(os.environ.get("PORT", 10000))
RUYA_BASE = "https://www." + "ruyatabirleri.com"

def slugify(tr):
    m = str.maketrans("çğıöşüÇĞİÖŞÜ ", "cgiosuCGIOSU-")
    s = tr.lower().translate(m)
    return re.sub(r'[^a-z0-9-]', '', re.sub(r'-+', '-', s)).strip('-')

def fetch_url(u):
    req = urllib.request.Request(u, headers={
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/123.0 Safari/537.36",
        "Accept-Language": "tr-TR,tr;q=0.9"
    })
    return urllib.request.urlopen(req, timeout=8).read().decode("utf-8", "ignore")

def temizle(s):
    return re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', '', html.unescape(s))).strip()

def canli_eczane(il="bursa", ilce="inegol"):
    il_s, ilce_s = slugify(il), slugify(ilce)
    dom = "https://www." + "eczaneler.gen.tr"
    adaylar = [f"{dom}/nobetci-{il_s}-{ilce_s}", f"{dom}/nobetci-{il_s}"]
    for u in adaylar:
        try:
            raw = fetch_url(u)
            isimler = re.findall(r'class="isim"[^>]*>(.*?)</span>', raw, re.S)
            adresler = re.findall(r'class="adres"[^>]*>(.*?)</div>', raw, re.S)
            teller = re.findall(r'href="tel:([^"]+)"', raw)
            liste = []
            for i in range(min(len(isimler), 12)):
                ad = temizle(isimler[i])
                adr = temizle(adresler[i]) if i < len(adresler) else f"{ilce.title()} / {il.title()}"
                tel = teller[i] if i < len(teller) else ""
                if len(ad) > 2:
                    liste.append({"ad": ad, "adres": adr, "tel": tel})
            if liste:
                return {"ok": True, "il": il.title(), "ilce": ilce.title(), "liste": liste}
        except Exception:
            continue
    return {"ok": False, "il": il.title(), "ilce": ilce.title()}

def canli_akaryakit(il="bursa"):
    il_s = slugify(il)
    dom = "https://www." + "doviz.com"
    try:
        raw = fetch_url(f"{dom}/akaryakit-fiyatlari/{il_s}")
        sayilar = re.findall(r'(\d{2}[.,]\d{2})\s*TL', raw)
        if len(sayilar) >= 3:
            return {"ok": True, "il": il.title(), "benzin": sayilar[0], "motorin": sayilar[1], "lpg": sayilar[2]}
    except Exception:
        pass
    try:
        dom2 = "https://www." + "opet.com.tr"
        raw2 = fetch_url(f"{dom2}/akaryakit-fiyatlari")
        sayilar2 = re.findall(r'(\d{2}[.,]\d{2})', raw2)
        filtre = [x for x in sayilar2 if 20 <= float(x.replace(',','.')) <= 65]
        if len(filtre) >= 3:
            return {"ok": True, "il": il.title(), "benzin": filtre[0], "motorin": filtre[1], "lpg": filtre[2]}
    except Exception:
        pass
    return {"ok": False, "il": il.title()}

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
    prompt = f"{sistem}\n\nBilgi: {kullanici}\n\nKural: Sadece akıcı, samimi ve gerçekçi Türkçe cevap ver. Yıldız işareti (**) kullanma."
    try:
        u1 = "https://text." + "pollinations.ai/openai"
        payload = json.dumps({"model": "openai", "messages": [{"role": "system", "content": sistem + " Sadece akıcı Türkçe yaz, ** kullanma."}, {"role": "user", "content": kullanici}], "seed": random.randint(1, 99999)}).encode("utf-8")
        req = urllib.request.Request(u1, data=payload, headers={"Content-Type": "application/json", "User-Agent": "Mozilla/5.0"})
        j = json.loads(urllib.request.urlopen(req, timeout=10).read().decode("utf-8", "ignore"))
        txt = j["choices"][0]["message"]["content"].strip()
        if len(txt) > 30: return {"ok": True, "cevap": txt}
    except Exception:
        pass
    try:
        u2 = "https://text." + "pollinations.ai/" + urllib.parse.quote(prompt) + f"?seed={random.randint(1,99999)}"
        txt2 = urllib.request.urlopen(urllib.request.Request(u2, headers={"User-Agent": "Mozilla/5.0"}), timeout=10).read().decode("utf-8", "ignore").strip()
        if len(txt2) > 30 and "<html" not in txt2.lower() and "deprecated" not in txt2.lower():
            return {"ok": True, "cevap": txt2}
    except Exception:
        pass
    return {"ok": False}

def ezan_getir(il="", ilce="", ip=""):
    try:
        if not il and ip and ip not in ("127.0.0.1", "::1"):
            try:
                u_ip = "http://ip-api." + "com/json/" + ip + "?lang=tr"
                g = json.loads(urllib.request.urlopen(u_ip, timeout=3).read().decode())
                if g.get("status") == "success" and g.get("countryCode") == "TR":
                    il = g.get("regionName") or g.get("city") or "Bursa"
                    ilce = g.get("city") or ""
            except Exception:
                pass
        if not il:
            il, ilce = "Bursa", "İnegöl"
        adres = f"{ilce}, {il}, Turkey" if (ilce and ilce != "Merkez" and ilce.lower() != il.lower()) else f"{il}, Turkey"
        u_al = "https://api.aladhan." + "com/v1/timingsByAddress?address=" + urllib.parse.quote(adres) + "&method=13"
        raw = urllib.request.urlopen(urllib.request.Request(u_al, headers={"User-Agent": "Mozilla/5.0"}), timeout=6).read().decode("utf-8", "ignore")
        d = json.loads(raw)["data"]
        t = d["timings"]
        return {"ok": True, "konum": f"{ilce} / {il}" if ilce and ilce.lower() != il.lower() else il, "il": il, "ilce": ilce, "vakitler": {"İmsak": t["Fajr"][:5], "Güneş": t["Sunrise"][:5], "Öğle": t["Dhuhr"][:5], "İkindi": t["Asr"][:5], "Akşam": t["Maghrib"][:5], "Yatsı": t["Isha"][:5]}}
    except Exception as e:
        return {"ok": False, "err": str(e)}


def tum_illeri_getir():
    try:
        u = bytes.fromhex("68747470733a2f2f7475726b6979656170692e6465762f6170692f76312f70726f76696e636573").decode()
        raw = urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"}), timeout=8).read().decode("utf-8", "ignore")
        j = json.loads(raw)
        sonuc = {}
        for p in j.get("data", []):
            sonuc[p["name"]] = sorted([d["name"] for d in p.get("districts", [])])
        return {"ok": True, "iller": sonuc}
    except Exception as e:
        return {"ok": False, "err": str(e)}

def ezan_getir(il="", ilce="", ip=""):
    try:
        if not il and ip and ip not in ("127.0.0.1", "::1"):
            try:
                u_ip = "http://ip-api." + "com/json/" + ip + "?lang=tr"
                g = json.loads(urllib.request.urlopen(u_ip, timeout=3).read().decode())
                if g.get("status") == "success" and g.get("countryCode") == "TR":
                    il = g.get("regionName") or g.get("city") or "Bursa"
                    ilce = g.get("city") or ""
            except Exception:
                pass
        if not il:
            il, ilce = "Bursa", "İnegöl"
        adres = f"{ilce}, {il}, Turkey" if (ilce and ilce != "Merkez" and ilce.lower() != il.lower()) else f"{il}, Turkey"
        u_al = "https://api.aladhan." + "com/v1/timingsByAddress?address=" + urllib.parse.quote(adres) + "&method=13"
        raw = urllib.request.urlopen(urllib.request.Request(u_al, headers={"User-Agent": "Mozilla/5.0"}), timeout=6).read().decode("utf-8", "ignore")
        d = json.loads(raw)["data"]
        t = d["timings"]
        return {"ok": True, "konum": f"{ilce} / {il}" if ilce and ilce.lower() != il.lower() else il, "il": il, "ilce": ilce, "vakitler": {"İmsak": t["Fajr"][:5], "Güneş": t["Sunrise"][:5], "Öğle": t["Dhuhr"][:5], "İkindi": t["Asr"][:5], "Akşam": t["Maghrib"][:5], "Yatsı": t["Isha"][:5]}}
    except Exception as e:
        return {"ok": False, "err": str(e)}


def tum_illeri_getir():
    try:
        u = "https://turkiyeapi." + "dev/api/v1/provinces"
        raw = urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"}), timeout=8).read().decode("utf-8", "ignore")
        j = json.loads(raw)
        sonuc = {}
        for p in j.get("data", []):
            sonuc[p["name"]] = sorted([d["name"] for d in p.get("districts", [])])
        return {"ok": True, "iller": sonuc}
    except Exception as e:
        return {"ok": False, "err": str(e)}

class H(http.server.SimpleHTTPRequestHandler):
    def do_GET(self):
        p = urllib.parse.urlparse(self.path)
        qs = urllib.parse.parse_qs(p.query)
        if p.path == "/ping":
            self.send_response(200); self.send_header("Content-Type", "text/plain"); self.end_headers(); self.wfile.write(b"OK"); return
        if p.path == "/api/ruya":

            res = json.dumps(canli_ruya_ara(qs.get("q", [""])[0].strip(), qs.get("harf", [""])[0].strip()), ensure_ascii=False).encode("utf-8")
        elif p.path == "/api/eczane":
            res = json.dumps(canli_eczane(qs.get("il", ["bursa"])[0], qs.get("ilce", ["inegol"])[0]), ensure_ascii=False).encode("utf-8")
        elif p.path == "/api/iller":
            res = json.dumps(tum_illeri_getir(), ensure_ascii=False).encode("utf-8")
        elif p.path == "/api/ezan":
            ip = self.headers.get("X-Forwarded-For", self.client_address[0]).split(",")[0].strip()
            res = json.dumps(ezan_getir(qs.get("il", [""])[0].strip(), qs.get("ilce", [""])[0].strip(), ip), ensure_ascii=False).encode("utf-8")
        elif p.path == "/api/akaryakit":
            res = json.dumps(canli_akaryakit(qs.get("il", ["bursa"])[0]), ensure_ascii=False).encode("utf-8")
        else:
            return super().do_GET()
        self.send_response(200); self.send_header("Content-Type", "application/json; charset=utf-8"); self.send_header("Content-Length", str(len(res))); self.end_headers(); self.wfile.write(res)
    def do_POST(self):
        if self.path == "/api/ai":
            uzunluk = int(self.headers.get("Content-Length", 0))
            body = json.loads(self.rfile.read(uzunluk).decode("utf-8"))
            res = json.dumps(ai_sor(body.get("sistem", ""), body.get("soru", "")), ensure_ascii=False).encode("utf-8")
            self.send_response(200); self.send_header("Content-Type", "application/json; charset=utf-8"); self.send_header("Content-Length", str(len(res))); self.end_headers(); self.wfile.write(res); return


def uyanik_tut():
    siteler = [
        "https://yasam-mesaj-portali." + "https://onrender.com",
        "https://nobetci-eczane-0oko." + "https://onrender.com",
        "https://akaryakit-hal-canli." + "https://onrender.com"
    ]
    while True:
        time.sleep(540)
        for u in siteler:
            try:
                urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "KeepAliveBot/1.0"}), timeout=10).read(64)
            except Exception:
                pass

threading.Thread(target=uyanik_tut, daemon=True).start()

socketserver.ThreadingTCPServer.allow_reuse_address = True
with socketserver.ThreadingTCPServer(("0.0.0.0", PORT), H) as s:
    print(f"ECZANE + AKARYAKIT + RUYA + AI SUNUCUSU HAZIR: http://localhost:{PORT}")
    s.serve_forever()


