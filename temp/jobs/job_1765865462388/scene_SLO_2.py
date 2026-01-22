
from manim import *
import numpy as np
import random
import math

# Optional imports (will work if installed)
try:
    from manim_physics import *
except ImportError:
    pass
try:
    from manim_ml.neural_network import NeuralNetwork, FeedForwardLayer
except ImportError:
    pass

class MyScene(MovingCameraScene):
    def construct(self):
        # NO HEADER - Handled by UI
        
        # Main Content
        # Create the main title for the family
        hominidae_title = Text("Family Hominidae", font_size=48, color=YELLOW)
        hominidae_title.to_edge(UP, buff=1.0)
        # Create the visual representations for the 5 species (Portraits)
        # Since we cannot use external images, we use styled rectangles with text
        species_data = [
            ("Orangutan", ORANGE),
            ("Gorilla", GREY),
            ("Chimp", MAROON),
            ("Bonobo", PURPLE),
            ("Human", BLUE)
        ]
        portraits = VGroup()
        for name, color in species_data:
            # Create a frame for the 'portrait'
            frame = RoundedRectangle(corner_radius=0.2, height=2.0, width=2.2, color=color, fill_opacity=0.2)
            # Name label
            label = Text(name, font_size=24, color=WHITE).next_to(frame, DOWN, buff=0.2)
            # Placeholder for the face (simple geometry)
            face = Circle(radius=0.6, color=color, fill_opacity=0.5)
            # Group individual portrait elements
            portrait_group = VGroup(frame, face, label)
            portraits.add(portrait_group)
        # Arrange the portraits horizontally
        portraits.arrange(RIGHT, buff=0.4)
        portraits.move_to(DOWN * 0.5)
        # Create the tree structure (cladogram lines)
        # A simple comb structure for visual clarity in the short timeframe
        tree_top = hominidae_title.get_bottom() + DOWN * 0.5
        tree_lines = VGroup()
        # Main vertical stem from title
        stem = Line(hominidae_title.get_bottom(), tree_top, color=WHITE)
        tree_lines.add(stem)
        # Horizontal bar spanning the width of the portraits
        # Get x-coordinates of first and last portrait
        left_x = portraits[0].get_top()[0]
        right_x = portraits[-1].get_top()[0]
        h_bar = Line(start=[left_x, tree_top[1], 0], end=[right_x, tree_top[1], 0], color=WHITE)
        tree_lines.add(h_bar)
        # Vertical drops to each portrait
        drops = VGroup()
        for portrait in portraits:
            top_point = portrait.get_top()
            # Connect from the horizontal bar down to the portrait
            connector = Line(start=[top_point[0], tree_top[1], 0], end=top_point, color=WHITE)
            drops.add(connector)
        tree_lines.add(drops)
        # Grouping bracket
        # Create a brace that encompasses all portraits
        great_apes_brace = Brace(portraits, direction=DOWN, buff=0.2)
        great_apes_text = Text("Great Apes", font_size=36, color=GREEN).next_to(great_apes_brace, DOWN)
        grouping = VGroup(great_apes_brace, great_apes_text)
        # --- ANIMATION SEQUENCE (Total ~12.5s) ---
        # 1. Zoom/Fade in the Family Title (Narr: "Zooming in further, we belong to the family Hominidae...")
        # Simulate zoom by scaling up from 0.5
        hominidae_title.scale(0.5)
        self.play(
            FadeIn(hominidae_title),
            hominidae_title.animate.scale(2.0),
            run_time=2.0
        )
        # 2. Draw the tree structure (Narr: "...also known as the Great Apes.")
        self.play(
            Create(tree_lines),
            run_time=2.0
        )
        # 3. Reveal portraits one by one (Narr: "This specific group includes orangutans, gorillas, chimpanzees, bonobos, and us—humans.")
        # Total time for this section approx 5 seconds
        for portrait in portraits:
            self.play(
                FadeIn(portrait, shift=DOWN * 0.5),
                run_time=0.8
            )
        # 4. Group them together (Narr: Visual reinforcement of the group)
        self.play(
            GrowFromCenter(great_apes_brace),
            Write(great_apes_text),
            run_time=2.0
        )
        # 5. Highlight Humans briefly to emphasize "Positioning Humans"
        human_portrait = portraits[-1]
        self.play(
            human_portrait.animate.scale(1.1).set_color(TEAL),
            run_time=1.0
        )
        # 6. Hold for remaining duration to reach ~12.5s
        self.wait(1.5)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 12.572
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
