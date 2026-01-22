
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
        # Create a ValueTracker to control the expansion (inflation)
        # Start with a small radius (deflated)
        radius_tracker = ValueTracker(1.5)
        # 1. VISUAL SETUP: The Balloon and Coins
        # We use always_redraw to ensure the geometry updates dynamically as radius changes
        # This simulates the "glue" effect - the angular position stays fixed, but spatial position changes
        # The Balloon Surface (Space)
        balloon = always_redraw(lambda: Circle(
            radius=radius_tracker.get_value(),
            color=PURPLE_E,
            fill_color=PURPLE_A,
            fill_opacity=0.3,
            stroke_width=4
        ).move_to(ORIGIN))
        # The Coins (Galaxies)
        # We place 5 coins at specific angles. They are "glued" (fixed angles).
        # Note: The Dot radius is fixed (0.12), so the coins don't grow, only the space between them.
        angles = [0, 72, 144, 216, 288]
        coins = VGroup()
        coin_labels = VGroup()
        for i, angle in enumerate(angles):
            # Calculate position based on current radius and fixed angle
            # We use a function to capture the specific angle for the lambda
            def get_coin_pos(a=angle):
                r = radius_tracker.get_value()
                return np.array([
                    r * np.cos(a * DEGREES),
                    r * np.sin(a * DEGREES),
                    0
                ])
            # Create the coin
            coin = always_redraw(lambda pos_func=get_coin_pos: Dot(
                point=pos_func(),
                color=GOLD,
                radius=0.12, # Fixed size, doesn't scale
                stroke_width=1,
                stroke_color=YELLOW
            ))
            coins.add(coin)
        # 2. NARRATION PHASE 1: "Imagine galaxies are coins glued to a balloon."
        # Setup text
        title_text = Text("The Cosmic Balloon", font_size=36, color=WHITE).to_edge(UP)
        analogy_text = Text("Coins = Galaxies\nRubber = Space", font_size=24, color=GREY_B).to_edge(UL)
        self.play(
            FadeIn(title_text),
            Create(balloon),
            FadeIn(coins),
            run_time=2
        )
        self.play(Write(analogy_text), run_time=1.5)
        # 3. NARRATION PHASE 2: "As you blow it up, the coins don't actually move across the surface."
        # We highlight two specific coins to track
        coin_a = coins[0] # At 0 degrees
        coin_b = coins[1] # At 72 degrees
        # Create a visual indicator for the "Rubber" between them
        rubber_segment = always_redraw(lambda: Arc(
            radius=radius_tracker.get_value(),
            start_angle=0 * DEGREES,
            angle=72 * DEGREES,
            color=RED, # Highlight color
            stroke_width=6
        ).move_to(ORIGIN))
        # Text indicating the action
        action_text = Text("Inflation...", font_size=32, color=YELLOW).next_to(balloon, DOWN)
        self.play(
            Create(rubber_segment),
            FadeIn(action_text),
            run_time=1
        )
        # INFLATION ANIMATION
        # Expand radius from 1.5 to 3.2 over 5 seconds
        self.play(
            radius_tracker.animate.set_value(3.2),
            action_text.animate.next_to(ORIGIN, DOWN, buff=3.5), # Move text out of way
            run_time=5,
            rate_func=linear
        )
        # 4. NARRATION PHASE 3: "The rubber between them stretches, pushing them apart."
        # Visualize the distance measurement
        # We use a brace that updates its length dynamically
        dist_brace = always_redraw(lambda: BraceBetweenPoints(
            coin_a.get_center(),
            coin_b.get_center(),
            direction=UR
        ))
        dist_text = Text("Distance Increases", font_size=24, color=RED).next_to(dist_brace, UR)
        static_text = Text("Coins stay fixed\non the rubber", font_size=24, color=GOLD).to_edge(DL)
        self.play(
            FadeIn(dist_brace),
            Write(dist_text),
            run_time=1.5
        )
        # Slight pause to let the concept sink in
        self.play(
            Write(static_text),
            rubber_segment.animate.set_stroke(opacity=0.5), # Dim the highlight slightly
            run_time=2
        )
        # 5. CONCLUSION
        # Final polish
        final_text = Text("Space Expands -> Galaxies Drift", font_size=32, color=BLUE).to_edge(DOWN)
        self.play(
            ReplacementTransform(action_text, final_text),
            run_time=1.5
        )
        self.wait(0.3)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 14.828
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
