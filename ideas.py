def create_original_meme(topic, style="Relatable Hinglish"):
    topic = topic.strip()
    if not topic:
        return "Topic enter karo."
    if style == "Relatable Hinglish":
        return (
            f"HOOK: POV: jab {topic} ka scene ho 😭\n"
            "SETUP: Main soch raha tha sab easy hoga...\n"
            "TWIST: Reality ne alag hi update de diya.\n"
            "CAPTION: Ye mere saath hi kyun hota hai? 💀"
        )
    if style == "Expectation vs Reality":
        return (
            f"EXPECTATION: {topic} — full smooth, no tension 😎\n"
            "REALITY: Plot twist! Sab ulta ho gaya 😂\n"
            "CAPTION: Expectation aur reality kabhi match nahi karte."
        )
    return (
        f"HOOK: Ek hot take about {topic} 👀\n"
        "SETUP: Sabka maanna hai ki ye simple hai...\n"
        "TWIST: Lekin asli story kuch aur hai.\n"
        "CAPTION: Agree ya disagree? Respectfully comment."
    )
