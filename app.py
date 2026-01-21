from flask import Flask, render_template, request, jsonify
import re

app = Flask(__name__)

# ---------------- CONTEXT MEMORY ---------------- #
LAST_TOPIC = {"topic": None}

# ---------------- UTILITIES ---------------- #
def clean(text):
    return re.sub(r"[^a-z0-9\s]", "", text.lower()).strip()

def contains_any(text, phrases):
    return any(p in text for p in phrases)

# ---------------- GREETINGS ---------------- #
GREETINGS = {"hi", "hello", "hey", "yo", "good morning", "good afternoon", "good evening"}

# ---------------- STROKES WITH ENUMERATIONS ---------------- #
STROKES = {
    "freestyle": """🏊 Freestyle (Front Crawl)

Freestyle is the fastest competitive stroke. It uses alternating arms and a flutter kick.
It is ideal for speed and endurance.

Basics:
1. Keep your body streamlined.
2. Alternate arm strokes continuously.
3. Flutter kick for propulsion.
4. Turn your head sideways to breathe.
""",
    "backstroke": """🏊 Backstroke

Backstroke is swum on your back with alternating arm movements and flutter kicks.
Breathing is easier since your face is above water.

Basics:
1. Maintain a straight, relaxed body.
2. Alternate arm strokes continuously.
3. Flutter kick for propulsion.
4. Keep head still and eyes on the ceiling.
""",
    "breaststroke": """🏊 Breaststroke

Breaststroke is a slower, energy-efficient stroke with a frog kick and symmetrical arm movement.
Great for beginners.

Basics:
1. Glide after each stroke.
2. Frog kick with feet turned outward.
3. Arms move symmetrically in a circle.
4. Breathe at the start of the pull.
""",
    "butterfly": """🏊 Butterfly

Butterfly is the most demanding stroke, using dolphin kicks and simultaneous arm movement.
Requires strength and timing.

Basics:
1. Wave-like body undulation.
2. Both arms move simultaneously over water.
3. Dolphin kick from hips to feet.
4. Time breathing with arm recovery.
""",
    "sidestroke": """🏊 Sidestroke

Sidestroke is swum on the side, mainly used in lifesaving.

Basics:
1. One arm pulls, one arm rests.
2. Scissor kick for propulsion.
3. Keep head above water.
4. Useful for towing another person.
""",
    "elementary backstroke": """🏊 Elementary Backstroke

A relaxed, survival stroke for floating and conserving energy.

Basics:
1. Glide after every stroke.
2. Simple arm movement in a circle.
3. Frog-like kick.
4. Keep face above water.
"""
}

# ---------------- COMPARISONS ---------------- #
COMPARISONS = {
    "hardest": "🔥 Hardest Stroke: Butterfly. Requires high strength, coordination, and precise timing.",
    "easiest": "🌱 Easiest Stroke: Breaststroke. Slow pace and natural breathing make it beginner-friendly.",
    "fastest": "⚡ Fastest Stroke: Freestyle. Streamlined and continuous propulsion maximizes speed.",
    "slowest": "🐢 Slowest Stroke: Breaststroke. Wide arm and leg movements increase water resistance.",
    "most tiring": "💥 Most Tiring Stroke: Butterfly. Engages nearly every muscle group intensely.",
    "best beginner": "🏊 Best for Beginners: Breaststroke. Easy breathing, slow pace, and control make learning simpler."
}

# ---------------- BEGINNER TIPS ---------------- #
BEGINNER_TIPS = """🌊 Beginner Swimming Tips

1. Start in shallow water to build confidence.
2. Learn to float before swimming longer distances.
3. Practice rhythmic breathing.
4. Focus on technique, not speed.
5. Use kickboards or pull buoys for drills.
6. Relax your body and mind in the water.
"""

# ---------------- FAMOUS SWIMMERS ---------------- #
SWIMMERS = {
    "international": {
        "Michael Phelps": "Most decorated Olympian with 23 gold medals. Known for butterfly and freestyle.",
        "Katie Ledecky": "Dominates long-distance freestyle events. Olympic and world champion.",
        "Caeleb Dressel": "Sprinter specializing in freestyle and butterfly. Multiple world records."
    },
    "philippines": {
        "Eric Buhain": "Multiple SEA Games gold medalist and national swimming icon.",
        "Akiko Thomson": "Former national swimmer and coach, successful in freestyle events.",
        "Jasmine Alkhaldi": "Current Filipino swimmer competing internationally in freestyle sprint."
    }
}

# ---------------- GEAR ---------------- #
GEAR = {
    "goggles": "Protect eyes and improve underwater visibility.",
    "swim cap": "Reduces drag, protects hair, keeps hair out of the face.",
    "swimsuit": "Comfortable and allows freedom of movement.",
    "kickboard": "Used to isolate legs and improve kick technique.",
    "pull buoy": "Isolates arms to strengthen upper body.",
    "fins": "Increase speed and improve kick technique."
}

# ---------------- OTHER TOPICS ---------------- #
RESPONSES = {
    "definition": "🌊 What is Swimming?\n\nSwimming is the ability to move through water using coordinated arm, leg, and breathing movements. It is a life-saving skill, a sport, and a full-body exercise that improves strength, endurance, and mental well-being.",
    "history": "🏛️ History of Swimming\n\nFrom ancient cave paintings to the Olympics, swimming evolved from survival to sport. It was practiced in Greece, Rome, and became a competitive sport in the 1800s.",
    "strokes_list": "🏊 Swimming Strokes\n\nThe main strokes are freestyle, backstroke, breaststroke, and butterfly. Other strokes include sidestroke and elementary backstroke.",
    "benefits": "💙 Benefits of Swimming\n\nSwimming improves cardiovascular health, builds endurance, strengthens muscles, reduces stress, and is suitable for all ages.",
    "gear_list": GEAR,
    "diet": "🥗 Balanced Diet for Swimmers\n\nCarbs for energy, protein for recovery, fruits and vegetables for nutrients, and proper hydration for endurance.",
    "exercise": "🏋️ Swimming Exercises\n\nIncludes interval sets, kick drills, pull sets, and sprint training for speed, strength, and technique.",
    "routine": "📅 Daily Swimming Routine\n\nWarm-up, technique drills, main set, cool-down, and stretching.",
    "competitions": "🏆 Swimming Competitions\n\nFrom school meets to Olympics. Includes local, national, and international events.",
    "rules": "📜 Swimming Rules\n\nFollow lane etiquette, proper starts and turns, correct stroke technique, and fair play."
}

# ---------------- RESPONSE ENGINE ---------------- #
def get_response(msg):
    msg_clean = clean(msg)

    # Greeting
    if msg_clean in GREETINGS:
        LAST_TOPIC["topic"] = None
        return "🌊 Hi! I’m SplashBot, your summer swimming guide. What would you like to explore today?"

    # Exit
    if contains_any(msg_clean, ["bye", "goodbye", "exit", "quit"]):
        LAST_TOPIC["topic"] = None
        return "🌊 Goodbye! Keep practicing and enjoy the water!"

    # Stroke definitions
    for stroke in STROKES:
        if stroke in msg_clean:
            LAST_TOPIC["topic"] = stroke
            return STROKES[stroke]

    # Comparisons
    for comp in COMPARISONS:
        if comp in msg_clean:
            LAST_TOPIC["topic"] = comp
            return COMPARISONS[comp]

    # Beginner tips
    if contains_any(msg_clean, ["beginner", "tips", "how to start"]):
        LAST_TOPIC["topic"] = "beginner"
        return BEGINNER_TIPS

    # Gear
    for gear_item in GEAR:
        if gear_item in msg_clean or "gear" in msg_clean:
            LAST_TOPIC["topic"] = "gear"
            gear_text = "🎒 Swimming Gear\n\nHere are some basics:\n"
            for k, v in GEAR.items():
                gear_text += f"• {k.title()} – {v}\n"
            return gear_text

    # Swimmers
    if contains_any(msg_clean, ["famous", "swimmers", "who"]):
        LAST_TOPIC["topic"] = "swimmers"
        swimmer_text = "🌍 Famous Swimmers\n\n"
        swimmer_text += "International:\n"
        for k, v in SWIMMERS["international"].items():
            swimmer_text += f"• {k} – {v}\n"
        swimmer_text += "\nPhilippines:\n"
        for k, v in SWIMMERS["philippines"].items():
            swimmer_text += f"• {k} – {v}\n"
        return swimmer_text

    # Diet, Exercise, Routine, Competitions, Rules
    if contains_any(msg_clean, ["diet", "food", "nutrition"]):
        LAST_TOPIC["topic"] = "diet"
        return RESPONSES["diet"]
    if contains_any(msg_clean, ["exercise", "workout", "training"]):
        LAST_TOPIC["topic"] = "exercise"
        return RESPONSES["exercise"]
    if contains_any(msg_clean, ["routine", "daily schedule"]):
        LAST_TOPIC["topic"] = "routine"
        return RESPONSES["routine"]
    if contains_any(msg_clean, ["competition", "contest"]):
        LAST_TOPIC["topic"] = "competitions"
        return RESPONSES["competitions"]
    if contains_any(msg_clean, ["rule", "regulations"]):
        LAST_TOPIC["topic"] = "rules"
        return RESPONSES["rules"]
    if contains_any(msg_clean, ["history", "timeline", "origin"]):
        LAST_TOPIC["topic"] = "history"
        return RESPONSES["history"]
    if contains_any(msg_clean, ["what is swimming", "definition"]):
        LAST_TOPIC["topic"] = "definition"
        return RESPONSES["definition"]
    if contains_any(msg_clean, ["strokes", "styles"]):
        LAST_TOPIC["topic"] = "strokes_list"
        return RESPONSES["strokes_list"]
    if contains_any(msg_clean, ["benefits", "advantages"]):
        LAST_TOPIC["topic"] = "benefits"
        return RESPONSES["benefits"]

    # Follow-up using memory
    if LAST_TOPIC["topic"] and contains_any(msg_clean, ["why", "how", "explain"]):
        topic = LAST_TOPIC["topic"]
        if topic in STROKES:
            return STROKES[topic]
        if topic in COMPARISONS:
            return COMPARISONS[topic]
        if topic == "beginner":
            return BEGINNER_TIPS
        if topic == "gear":
            gear_text = "🎒 Swimming Gear Details\n\n"
            for k, v in GEAR.items():
                gear_text += f"• {k.title()} – {v}\n"
            return gear_text
        if topic == "swimmers":
            swimmer_text = "🌍 Famous Swimmers\n\n"
            for k, v in SWIMMERS["international"].items():
                swimmer_text += f"• {k} – {v}\n"
            for k, v in SWIMMERS["philippines"].items():
                swimmer_text += f"• {k} – {v}\n"
            return swimmer_text
        if topic in RESPONSES:
            return RESPONSES[topic]

    # Fallback
    return """🤔 I might not have caught that clearly.

You can ask me about:
• A specific swimming stroke  
• Which stroke is hardest, fastest, or easiest  
• Beginner tips, diet, exercises, or routines  
• Swimming gear or famous swimmers  
• History, competitions, or rules  

Try asking naturally — I’m listening 🌊
"""

# ---------------- ROUTES ---------------- #
@app.route("/")
def index():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    user_msg = request.json.get("message", "")
    return jsonify({"reply": get_response(user_msg)})

# ---------------- RUN ---------------- #
from flask import Flask, render_template, request, jsonify
import os
import re

app = Flask(__name__)

# Your existing code for SplashBot goes here...
# ---------------- CONTEXT MEMORY ---------------- #
LAST_TOPIC = {"topic": None}

# ---------------- UTILITIES ---------------- #
def clean(text):
    return re.sub(r"[^a-z0-9\s]", "", text.lower()).strip()

# ---------------- All other functions and routes ---------------- #

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    user_msg = request.json.get("message", "")
    return jsonify({"reply": get_response(user_msg)})

# ---------------- RUN ---------------- #
if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))  # Use Render's assigned port
    app.run(host="0.0.0.0", port=port, debug=True)  # Bind to all interfaces
