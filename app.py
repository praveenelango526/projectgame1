from flask import Flask, render_template, request, jsonify
import random

app = Flask(__name__)

# ── Result vocabulary ──────────────────────────────────────────
TITLES = [
    "Chaotic Genius", "Certified Goblin", "Legendary Nap Champion",
    "Accidental Philosopher", "Professional Overthinker",
    "Midnight Snack Wizard", "Supreme Couch Athlete",
    "Unhinged Mastermind", "Emotional Support Human",
    "Galaxy-Brain Creature", "Sleep-Deprived Oracle",
    "Delightfully Feral Being",
]

EMOJIS = ["🐼","🦄","🧠","🌮","🔮","🦥","🐉","🌙","⚡","🎭","🦊","🪄"]

TRAITS = [
    ("genius",               "potato energy"),
    ("chaotic energy",       "unexpected wisdom"),
    ("main character vibes", "background NPC behavior"),
    ("galaxy brain",         "sleep deprivation"),
    ("pure chaos",           "accidental brilliance"),
    ("big dreams",           "zero plans"),
    ("snack-fueled ambition","delightful nonsense"),
    ("overthinking",         "under-sleeping"),
    ("certified legend",     "occasional disaster"),
    ("raw talent",           "questionable life choices"),
]

VERDICTS = [
    "Science cannot explain you, and honestly? Good.",
    "You are a limited edition. There is no manual.",
    "Your existence is chaotic neutral and we love it.",
    "Doctors are baffled. Astrologers have given up.",
    "You were built different. The blueprints are lost.",
    "A true enigma wrapped in snacks and bad decisions.",
    "Historians will argue about you for centuries.",
    "You are the plot twist nobody saw coming.",
    "Future generations will study your energy.",
    "You are simultaneously the problem and the solution.",
]

FOOD_REACTIONS = {
    "pizza":     ("🍕", "a true chaotic good soul"),
    "burger":    ("🍔", "dangerously confident"),
    "sushi":     ("🍣", "suspiciously sophisticated"),
    "tacos":     ("🌮", "built for adventure"),
    "noodles":   ("🍜", "emotionally complex"),
    "ice cream": ("🍦", "running on vibes and sugar"),
    "default":   ("🍽️", "a true culinary wildcard"),
}

SLEEP_REACTIONS = {
    "before 10": "You are either 70 years old or suspiciously well-adjusted.",
    "10-12pm":   "A reasonable human? In this economy?",
    "12-2am":    "A creature of the productive night.",
    "after 2am": "You have made peace with the void. The void respects you.",
}

SUPERPOWER_REACTIONS = {
    "fly":             "Sky's the limit — literally. Also great for avoiding traffic.",
    "invisible":       "You'd absolutely use this for snacks and eavesdropping.",
    "telepathy":       "Dangerous. You'd know everyone's snack opinions.",
    "time travel":     "You'd go back 5 minutes to grab more snacks.",
    "super strength":  "You'd open every stubborn jar. A true hero.",
    "infinite snacks": "The correct answer. The only answer.",
    "default":         "A wildcard power for a wildcard human.",
}

VIBE_REACTIONS = {
    "chaotic":  "embracing beautiful disorder",
    "chill":    "achieving what monks spend decades seeking",
    "confused": "asking the real questions",
    "iconic":   "absolutely right about that",
    "tired":    "deeply relatable and valid",
    "thriving": "actually doing it — an inspiration",
}


def get_food_info(ans):
    for k in FOOD_REACTIONS:
        if k in ans.lower():
            return FOOD_REACTIONS[k]
    return FOOD_REACTIONS["default"]

def get_sleep_reaction(ans):
    a = ans.lower()
    if "before 10" in a or "early" in a:   return SLEEP_REACTIONS["before 10"]
    if "after 2" in a or "3am" in a:       return SLEEP_REACTIONS["after 2am"]
    if "12" in a or "1am" in a:            return SLEEP_REACTIONS["12-2am"]
    return SLEEP_REACTIONS["10-12pm"]

def get_superpower_reaction(ans):
    a = ans.lower()
    for k in SUPERPOWER_REACTIONS:
        if k in a:
            return SUPERPOWER_REACTIONS[k]
    return SUPERPOWER_REACTIONS["default"]

def get_vibe_reaction(ans):
    a = ans.lower()
    for k in VIBE_REACTIONS:
        if k in a:
            return VIBE_REACTIONS[k]
    return "resonating on a unique frequency"

def generate_stats():
    a = random.randint(20, 60)
    b = random.randint(10, 100 - a - 10)
    c = 100 - a - b
    labels = random.sample([
        "genius", "gremlin energy", "snack dependency", "chaotic aura",
        "main character syndrome", "hidden talent", "nap potential",
        "overthinking", "pure vibes", "accidental wisdom"
    ], 3)
    return [
        {"label": labels[0], "value": a},
        {"label": labels[1], "value": b},
        {"label": labels[2], "value": c},
    ]


# ── Routes ─────────────────────────────────────────────────────
@app.route("/")
def index():
    return render_template("index.html")


@app.route("/api/result", methods=["POST"])
def generate_result():
    try:
        data       = request.get_json()
        name       = data.get("name",       "Mystery Human").strip() or "Mystery Human"
        food       = data.get("food",       "something mysterious")
        sleep      = data.get("sleep",      "who knows")
        superpower = data.get("superpower", "vibes")
        animal     = data.get("animal",     "a cryptid")
        weekend    = data.get("weekend",    "existing")
        vibe       = data.get("vibe",       "undefined")

        title        = random.choice(TITLES)
        emoji        = random.choice(EMOJIS)
        trait_a, trait_b = random.choice(TRAITS)
        verdict      = random.choice(VERDICTS)

        food_emoji, food_desc = get_food_info(food)
        sleep_line            = get_sleep_reaction(sleep)
        superpower_line       = get_superpower_reaction(superpower)
        vibe_line             = get_vibe_reaction(vibe)

        pct_a = random.randint(55, 85)
        pct_b = 100 - pct_a

        headline = (
            f"{name}, you are {pct_a}% {trait_a} "
            f"and {pct_b}% {trait_b} {emoji}"
        )

        analysis = [
            f"Your love for {food} {food_emoji} reveals you are {food_desc}.",
            f"Sleep schedule verdict: {sleep_line}",
            f"Chosen superpower: {superpower_line}",
            f"In a past life you were definitely {animal}. This explains everything.",
            f"Your ideal weekend ({weekend}) tells us you are chronically yourself. Iconic.",
            f"Current vibe is '{vibe}' — aka {vibe_line}.",
        ]

        return jsonify({
            "success":  True,
            "name":     name,
            "title":    title,
            "emoji":    emoji,
            "headline": headline,
            "verdict":  verdict,
            "analysis": analysis,
            "stats":    generate_stats(),
        })

    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500


if __name__ == "__main__":
    print("🎮 Quiz game starting…")
    print("📌 Visit: http://localhost:5000")
    app.run(debug=True)
