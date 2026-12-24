import random, datetime
from flask import Flask, jsonify, render_template, request, redirect, url_for

app = Flask(__name__)

QUOTES = [
    {"text": "If you can do it, do it. If you can't, DO IT HARDER.", "author": "MINDSET RULE #1"},
    {"text": "Stay hard! Nobody cares what you did yesterday. What are you doing today?", "author": "DAVID GOGGINS"},
    {"text": "Don't stop when you're tired. Stop when you're done.", "author": "DAVID GOGGINS"},
    {"text": "Discipline equals freedom. Wake up and get after it.", "author": "JOCKO WILLINK"},
    {"text": "Rest at the end, not in the middle.", "author": "KOBE BRYANT"},
    {"text": "Suffering is the true test of life. Embrace the suck.", "author": "DAVID GOGGINS"}
]

LEGENDS = [
    {"name": "DAVID GOGGINS", "tag": "STAY HARD", "quote": "Don't stop when you're tired, stop when you're done.", "image": "/static/images/david_goggins.png"},
    {"name": "JOCKO WILLINK", "tag": "DISCIPLINE = FREEDOM", "quote": "Don't expect to be motivated every day. You have to learn to be disciplined.", "image": "/static/images/jocko_willink.png"},
    {"name": "KOBE BRYANT", "tag": "MAMBA MENTALITY", "quote": "Great things come from hard work and perseverance. No excuses.", "image": "/static/images/kobe_bryant.png"},
    {"name": "RONNIE COLEMAN", "tag": "LIGHT WEIGHT BABY!", "quote": "The pain you feel today will be the strength you feel tomorrow.", "image": "/static/images/ronnie_coleman.png"},
    {"name": "ALEXANDROS THENICS", "tag": "NEVER GIVE UP", "quote": "Keep pushing until you've completely changed yourself.", "image": "/static/images/alexandros_thenics.png"},
    {"name": "BOBBY FISCHER", "tag": "CHESS GRANDMASTER", "quote": "My opponents make good moves too. Sometimes I don't take those things into consideration.", "image": "/static/images/bobby_fischer.png"}
]

LAST_SUBMISSION = {}

@app.route("/")
def index():
    return render_template("index.html", initial_quote=QUOTES[0], legends=LEGENDS)

@app.route("/api/quote")
def get_quote():
    return jsonify(random.choice(QUOTES))

@app.route("/submit-mission", methods=["POST"])
def submit_mission():
    global LAST_SUBMISSION
    name = request.form.get("name", "WARRIOR")
    goal = request.form.get("goal", "-")
    excuse = request.form.get("excuse", "-")
    days = ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"]
    plan = {d: request.form.get(d.lower(), "-") for d in days}

    print("\n" + "="*50)
    print(f"[NEW MISSION] {datetime.datetime.now().strftime('%H:%M:%S')} | {name.upper()}")
    print(f"GOAL  : {goal}")
    print(f"EXCUSE: {excuse}")
    for d, t in plan.items():
        if t.strip():
            print(f"  {d}: {t}")
    print("="*50 + "\n", flush=True)

    ai_answer = (
        f"LISTEN UP, {name.upper()}! STOP MAKING EXCUSES ABOUT '{excuse.upper()}'!\n\n"
        f"Your mission is '{goal}'. When your mind screams that you are tired, remember the 40% Rule: "
        f"you are only at 40% of your true capacity.\n\n"
        f"YOUR 3-STEP EXECUTION PLAN:\n"
        f"1. DESTROY '{excuse.upper()}': Attack your hardest task first thing tomorrow morning.\n"
        f"2. HONOR YOUR SUNDAY–SATURDAY PLAN: Every day on your schedule is non-negotiable.\n"
        f"3. OUTWORK YESTERDAY: If you can do it, do it. If you can't, DO IT HARDER. STAY HARD!"
    )
    LAST_SUBMISSION = {"name": name, "goal": goal, "excuse": excuse, "ai_answer": ai_answer}
    return redirect(url_for("ai_response"))

@app.route("/ai-response")
def ai_response():
    return render_template("ai_response.html", data=LAST_SUBMISSION)


@app.route("/googlef56544d8b23e3867.html")
def google_verify():
    return render_template("googlef56544d8b23e3867.html")


@app.route("/sitemap.xml")
def sitemap():
    xml = '<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"><url><loc>https://motivationxunknown.vercel.app/</loc><priority>1.0</priority></url></urlset>'
    return app.response_class(xml, mimetype="application/xml")

@app.route("/robots.txt")
def robots():
    txt = "User-agent: *\nAllow: /\nSitemap: https://motivationxunknown.vercel.app/sitemap.xml"
    return app.response_class(txt, mimetype="text/plain")

import os, time, hmac, hashlib
from flask import abort

# Anti-Brute-Force Tracker (Max 3 percobaan per 15 menit)
FAILED_ATTEMPTS = {}
MAX_ATTEMPTS = 3
LOCKOUT_SECONDS = 900

# Password diambil dari brankas Environment Variable Vercel (aman dari GitHub Public)
MASTER_PASS = os.environ.get("ADMIN_MASTER_PASS", "UNKNOWN_ROOT_2026")
SALT = b"mxu_hardened_salt_2026"
DERIVED_KEY = hashlib.pbkdf2_hmac("sha256", MASTER_PASS.encode("utf-8"), SALT, 600000)

@app.after_request
def add_security_headers(response):
    response.headers["X-Frame-Options"] = "DENY"
    response.headers["X-Content-Type-Options"] = "nosniff"
    response.headers["Referrer-Policy"] = "strict-origin-when-cross-origin"
    return response

@app.route("/api/admin-auth", methods=["POST"])
def admin_auth():
    client_ip = request.headers.get("X-Forwarded-For", request.remote_addr or "unknown").split(",")[0].strip()
    now = time.time()

    # Cek apakah IP sedang dikunci karena brute-force
    record = FAILED_ATTEMPTS.get(client_ip, {"count": 0, "lock_until": 0})
    if now < record["lock_until"]:
        wait_min = int((record["lock_until"] - now) // 60) + 1
        return jsonify({"ok": False, "msg": f"IP LOCKED (BRUTE-FORCE DETECTED). Wait {wait_min}m."}), 429

    # Validasi ketat tipe data JSON (Anti-Injection)
    if not request.is_json:
        return jsonify({"ok": False, "msg": "Invalid payload format"}), 400
    data = request.get_json(silent=True)
    if not isinstance(data, dict):
        return jsonify({"ok": False, "msg": "Malformed request"}), 400

    pw = data.get("password", "")
    if not isinstance(pw, str) or len(pw) == 0 or len(pw) > 128:
        return jsonify({"ok": False, "msg": "Invalid passkey length"}), 400

    # Verifikasi PBKDF2 600.000 iterasi + Constant-Time Compare
    candidate_key = hashlib.pbkdf2_hmac("sha256", pw.encode("utf-8"), SALT, 600000)
    if hmac.compare_digest(candidate_key, DERIVED_KEY):
        FAILED_ATTEMPTS.pop(client_ip, None)
        return jsonify({"ok": True})

    # Catat kegagalan & kunci jika mencapai 3x salah
    record["count"] += 1
    if record["count"] >= MAX_ATTEMPTS:
        record["lock_until"] = now + LOCKOUT_SECONDS
        record["count"] = 0
    FAILED_ATTEMPTS[client_ip] = record
    time.sleep(1.2)  # Perlambat otomatis untuk menggagalkan script brute-force
    return jsonify({"ok": False, "msg": "INVALID PASSKEY"}), 401


import urllib.request, json as pyjson

FB_URL = "https://motivationxunknown-chat-default-rtdb.asia-southeast1.firebasedatabase.app"

def smart_ai_reply(msg):
    m = msg.lower()
    if any(k in m for k in ["siapa", "who", "unknown", "creator", "pencipta"]):
        return "[AI_NODE]: You are inside motivationxunknown, forged by The Unknown. Your message has been routed straight to the Creator's encrypted inbox."
    if any(k in m for k in ["motivasi", "malas", "capek", "tired", "give up", "menyerah"]):
        return "[AI_NODE]: Remember the 40% Rule. When your mind tells you to quit, you are only 40% done. Stay hard! (Forwarded to Creator)."
    if any(k in m for k in ["kali", "blackarch", "hack", "nmap", "linux", "cmd"]):
        return "[AI_NODE]: Use the 1:1 OS Terminals at the bottom of this site to practice your commands. Your message is also queued for the Creator."
    return "[AI_NODE]: Message received and forwarded directly to The Unknown (Creator). Stay disciplined while awaiting direct reply."

@app.route("/api/chat", methods=["GET", "POST"])
def handle_chat():
    db_endpoint = FB_URL + "/messages.json"
    if request.method == "GET":
        try:
            req = urllib.request.urlopen(db_endpoint, timeout=5)
            raw = pyjson.loads(req.read().decode("utf-8")) or {}
            items = [dict(v, id=k) for k, v in raw.items()]
            items.sort(key=lambda x: x.get("ts", 0))
            return jsonify({"ok": True, "messages": items[-50:]})
        except Exception:
            return jsonify({"ok": True, "messages": []})

    data = request.get_json(silent=True) or {}
    sender = str(data.get("sender", "Visitor"))[:30]
    text = str(data.get("text", "")).strip()[:500]
    is_creator = bool(data.get("is_creator", False))
    admin_pw = str(data.get("password", ""))

    if not text:
        return jsonify({"ok": False}), 400

    if is_creator:
        cand = hashlib.pbkdf2_hmac("sha256", admin_pw.encode("utf-8"), SALT, 600000)
        if not hmac.compare_digest(cand, DERIVED_KEY):
            return jsonify({"ok": False, "msg": "Unauthorized Creator"}), 401
        entry = {"sender": "THE UNKNOWN [CREATOR]", "text": text, "role": "creator", "ts": time.time()}
        req = urllib.request.Request(db_endpoint, data=pyjson.dumps(entry).encode("utf-8"), headers={"Content-Type": "application/json"}, method="POST")
        urllib.request.urlopen(req, timeout=5)
        return jsonify({"ok": True})

    now = time.time()
    user_entry = {"sender": sender, "text": text, "role": "user", "ts": now}
    ai_entry = {"sender": "UNKNOWN_AI", "text": smart_ai_reply(text), "role": "ai", "ts": now + 0.1}
    for item in [user_entry, ai_entry]:
        req = urllib.request.Request(db_endpoint, data=pyjson.dumps(item).encode("utf-8"), headers={"Content-Type": "application/json"}, method="POST")
        urllib.request.urlopen(req, timeout=5)
    return jsonify({"ok": True})

if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=80)
