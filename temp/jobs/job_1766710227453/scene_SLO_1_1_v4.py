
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

class MyScene(ThreeDScene):
    def construct(self):
        # NO HEADER - Handled by UI
        
        # --- PREMIUM STYLE CONFIG ---
        self.camera.background_color = "#0f172a" # Dark Slate (SaaS Look)
        Text.set_default(font="Arial", color=WHITE) # Sans-Serif Default
        
        # Style Constants (Available to AI)
        PRIMARY = "#3b82f6"   # Vibrant Blue
        SECONDARY = "#10b981" # Emerald Green
        ACCENT = "#8b5cf6"    # Violet
        TEXT_COLOR = "#f8fafc" # Off-white

        
        # Main Content
        The code failed because item.animate(...) was called like a function to pass run_time and rate_func. In Manim Community, .animate is a property that returns an _AnimationBuilder and cannot be called with arguments. Arguments like run_time and rate_func should be passed to the self.play() call or handled via specific animation classes.
        Here is the corrected code:
                # Scene 1: The Magic Wavy Water - Part 1
                # Duration: ~12.188s
                # 1. Setup the environment
                # We simulate a top-down view of the pond.
                water_plane = Rectangle(
                    width=16, height=9, 
                    color=BLUE_E, fill_opacity=0.2, stroke_width=0
                )
                pebble = Dot(radius=0.15, color=GREY_B)
                pebble.move_to(UP * 2)  # Start above
                # Prepare text labels
                text_ripples = Text("Ripples", font_size=36, color=BLUE).to_edge(UP)
                text_atom = Text("Atomic Cloud", font_size=36, color=TEAL).to_edge(UP)
                # 2. Animation: Pebble Drop
                self.add(water_plane)
                self.wait(0.5)
                # Drop the pebble to the center (ORIGIN)
                self.play(
                    pebble.animate.move_to(ORIGIN).set_opacity(0),
                    run_time=1.5,
                    rate_func=linear
                )
                # 3. Animation: The Ripples
                # We create concentric circles that expand and fade
                ripples = VGroup()
                for i in range(5):
                    ripple = Circle(radius=0.1, color=BLUE_C, stroke_width=4)
                    ripple.set_stroke(opacity=1)
                    ripples.add(ripple)
                # Animate ripples expanding
                # We use a LaggedStart to make them come out one by one
                # FIX: Removed arguments from .animate property call. 
                # Moved rate_func to the play call.
                ripple_anims = [
                    item.animate.scale(25).set_stroke(opacity=0)
                    for item in ripples
                ]
                self.play(FadeIn(text_ripples))
                self.play(
                    LaggedStart(*ripple_anims, lag_ratio=0.4),
                    run_time=4.5,
                    rate_func=ease_out_sine
                )
                # 4. Prepare the Atomic Cloud (Quantum Model)
                # A dense nucleus and a fuzzy electron cloud
                nucleus = Dot(radius=0.1, color=WHITE)
                # Create a "fuzzy" cloud using many concentric circles with low opacity
                cloud_layers = VGroup()
                for i in range(25):
                    # Inner layers are denser/brighter, outer are faint
                    radius = 0.2 + (i * 0.15)
                    opacity = 0.4 * (0.85 ** i)
                    layer = Circle(radius=radius, color=TEAL, stroke_width=2)
                    layer.set_stroke(opacity=opacity)
                    layer.set_fill(opacity=0)
                    cloud_layers.add(layer)
                atom_group = VGroup(cloud_layers, nucleus)
                # 5. Animation: Morph Ripples to Atom
                # We take the faded ripples (which are currently huge and invisible)
                # and transform them into the compact atomic cloud
                # We recreate a visible ripple state for the transform source to make it look good
                final_ripple_state = VGroup(*[
                    Circle(radius=0.5 + i*0.5, color=BLUE, stroke_opacity=0.5) 
                    for i in range(5)
                ])
                # Quick fade in of a static ripple pattern to bridge the gap
                self.play(FadeIn(final_ripple_state, run_time=0.5))
                self.remove(ripples) # Remove the old expanded ones
                self.play(
                    ReplacementTransform(final_ripple_state, atom_group),
                    ReplacementTransform(text_ripples, text_atom),
                    run_time=2.5
                )
                # 6. Final Polish: Breathing effect on the atom
                # Simulate the "wavy" nature of the atom
                self.play(
                    cloud_layers.animate.scale(1.1).set_stroke(opacity=0.5),
                    rate_func=there_and_back,
                    run_time=2.688
                )
                self.wait(0.5)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 5
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
