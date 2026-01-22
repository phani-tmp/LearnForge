
from manim import *
import numpy as np

class MyScene(Scene):
    def construct(self):
        # Header setup
        header = Text("Scene 1: Visualize the limitat", font_size=24, color=GRAY_C)
        header.to_corner(UL, buff=0.5)
        self.add(header)
        
        # Main Content
        # 1. Setup Text elements
        # Sentence: "The huge bear ate fish"
        word_texts = ["The", "huge", "bear", "ate", "fish"]
        words = VGroup(*[Text(w, font_size=40, color=WHITE) for w in word_texts])
        words.arrange(RIGHT, buff=0.6)
        # 2. Setup Sequential Indicator (Yellow Rectangle)
        scanner = Rectangle(height=0.8, width=1.2, color=YELLOW)
        scanner.move_to(words[0])
        # 3. Setup Attention Elements (Circles and Lines)
        # Focus is on "ate" (index 3), Context is "bear" (index 2) and "fish" (index 4)
        focus_index = 3
        context_indices = [2, 4]
        spotlights = VGroup()
        connections = VGroup()
        colors = [BLUE, GREEN]
        for i, idx in enumerate(context_indices):
            # Circle around context word
            circ = Circle(radius=0.55, color=colors[i])
            circ.move_to(words[idx])
            spotlights.add(circ)
            # Line connecting focus word "ate" to context words
            line = Line(
                start=words[focus_index].get_bottom() + DOWN*0.1,
                end=words[idx].get_bottom() + DOWN*0.1,
                color=colors[i]
            ).add_tip()
            connections.add(line)
        # --- ANIMATION SEQUENCE (Total ~7 seconds) ---
        # Phase 1: Sequential Processing (Writing and Scanning)
        self.play(Write(words), run_time=1.5)
        self.play(FadeIn(scanner), run_time=0.5)
        # Move scanner sequentially (The -> huge -> bear)
        for i in range(1, 3):
            self.play(scanner.animate.move_to(words[i]), run_time=0.5)
        # Phase 2: Transition to Parallel Attention
        # Scanner moves to verb "ate" and turns RED to indicate active processing
        self.play(
            scanner.animate.move_to(words[focus_index]).set_color(RED),
            run_time=0.8
        )
        # Phase 3: The "Spotlight" Effect
        # Show that "ate" attends to "bear" and "fish" simultaneously
        self.play(
            Create(spotlights),
            Create(connections),
            run_time=1.5
        )
        self.wait(2)
        
        # Transition
        self.wait(1)
        self.play(
            *[FadeOut(mob) for mob in self.mobjects if mob != header]
        )
