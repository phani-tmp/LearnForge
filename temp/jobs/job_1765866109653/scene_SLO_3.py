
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
        # Inner logic for the Scene
        # Concept: Visualizing the 'Cosmic Balloon' expansion from a specific point of view
        # to show that every point looks like the center.
        # 1. Setup Objects
        # Background Grid (Space)
        grid = NumberPlane(
            x_range=[-20, 20, 1],
            y_range=[-20, 20, 1],
            background_line_style={
                "stroke_color": BLUE_E,
                "stroke_width": 2,
                "stroke_opacity": 0.6
            }
        )
        # The "Expansion Factor" tracker
        # We use this to drive the movement of galaxies and the stretching of the grid
        expansion_tracker = ValueTracker(1.0)
        # The Observer Coin (YOU) - Fixed at center
        # Using simple geometry for coins
        observer_coin = Circle(radius=0.4, color=YELLOW, fill_opacity=1, fill_color=GOLD)
        observer_rim = Circle(radius=0.4, color=YELLOW_E, stroke_width=4)
        observer_label = Text("YOU", font_size=20, color=BLACK).move_to(observer_coin.get_center())
        observer_group = VGroup(observer_coin, observer_rim, observer_label)
        observer_group.z_index = 10  # Ensure it stays on top
        # Other Coins (Galaxies)
        # We place them at specific initial positions
        coin_positions = [
            UP * 2,
            UR * 2.5,
            RIGHT * 3,
            DR * 2,
            DOWN * 2.5,
            DL * 3,
            LEFT * 2,
            UL * 2.5
        ]
        other_coins = VGroup()
        initial_vectors = [] # Store initial vectors to calculate expansion
        for pos in coin_positions:
            coin = Circle(radius=0.4, color=YELLOW, fill_opacity=1, fill_color=GOLD)
            rim = Circle(radius=0.4, color=YELLOW_E, stroke_width=4)
            # Adding a simple distinct mark on other coins
            mark = Text("$", font_size=24, color=BLACK).move_to(coin.get_center())
            coin_group = VGroup(coin, rim, mark)
            # Move to initial position
            coin_group.move_to(pos)
            other_coins.add(coin_group)
            initial_vectors.append(pos)
        # Text Overlay
        text_center = Text("EVERYWHERE is the center", font_size=42, color=WHITE)
        text_center.to_edge(UP)
        text_center.add_background_rectangle(opacity=0.8, buff=0.2)
        # 2. Define Updaters for Animation
        # The grid scales up to show space stretching
        # We use a lambda to scale the grid based on the tracker
        grid.add_updater(lambda m: m.restore().scale(expansion_tracker.get_value()))
        grid.save_state() # Save initial state for restore()
        # The other coins move away from the center
        # Note: The coins themselves do NOT expand (galaxies are gravitationally bound),
        # only the distance between them expands.
        for i, coin_grp in enumerate(other_coins):
            # Create a localized updater for each coin to avoid closure issues
            def update_coin(mob, idx=i):
                new_pos = initial_vectors[idx] * expansion_tracker.get_value()
                mob.move_to(new_pos)
            coin_grp.add_updater(update_coin)
        # 3. Animation Sequence (Total ~13.89s)
        # Phase 1: Intro (2s)
        self.play(
            Create(grid),
            FadeIn(observer_group, scale=0.5),
            FadeIn(other_coins, lag_ratio=0.1),
            run_time=2
        )
        # Phase 2: The Expansion begins (Narrative: "Space is stretching everywhere...")
        # We animate the tracker. The updaters handle the visuals.
        self.wait(0.5)
        # Start expansion slowly
        self.play(
            expansion_tracker.animate.set_value(1.5),
            run_time=3.5,
            rate_func=linear
        )
        # Phase 3: Text and continued expansion (Narrative: "No single center point...")
        self.play(
            Write(text_center),
            expansion_tracker.animate.set_value(2.2),
            run_time=3.0,
            rate_func=linear
        )
        # Phase 4: Final stretch and conclusion (Narrative: "Expansion happening everywhere...")
        # Show arrows pointing away to emphasize velocity
        arrows = VGroup()
        for coin_grp in other_coins:
            # Vector from center to coin
            direction = coin_grp.get_center() - ORIGIN
            # Create arrow starting at coin, pointing outward
            arrow = Arrow(
                start=coin_grp.get_center(), 
                end=coin_grp.get_center() + normalize(direction), 
                color=RED, 
                buff=0.1
            )
            arrows.add(arrow)
        self.play(
            FadeIn(arrows),
            expansion_tracker.animate.set_value(3.0),
            run_time=3.0,
            rate_func=linear
        )
        # Final hold to fill time (Total accumulated: 2 + 0.5 + 3.5 + 3.0 + 3.0 = 12.0s)
        # Need ~1.89s more
        self.play(
            FadeOut(arrows),
            FadeOut(grid),
            FadeOut(other_coins),
            FadeOut(observer_group),
            FadeOut(text_center),
            run_time=1.892
        )
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 13.892
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
