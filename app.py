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

if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=80)
