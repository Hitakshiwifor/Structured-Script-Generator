def create_explainer_script(summary: str) -> str:
    """
    Convert a summary into a simple explainer script with scene titles,
    narration, and visual suggestions.
    """
    sentences = [s.strip() for s in summary.split(".") if s.strip()]

    if len(sentences) < 3:
        while len(sentences) < 3:
            sentences.append("Additional supporting explanation")

    scene_1 = sentences[0]
    scene_2 = sentences[1]
    scene_3 = sentences[2]

    script = f"""
Scene 1: The Problem
Narration: {scene_1}.
Visual: Show a person or team struggling with a long, complex document.

Scene 2: The Solution
Narration: {scene_2}.
Visual: Show AI summarizing and highlighting the key points.

Scene 3: The Impact
Narration: {scene_3}.
Visual: Show a clean, simplified output such as a short explainer, slide, or training material.
""".strip()

    return script