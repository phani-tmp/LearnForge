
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
                # ---------------------------------------------------------
                # SCENE CONFIGURATION & ASSETS
                # ---------------------------------------------------------
                # 1. The Digital Brain (DeepSeek-V3 Representation)
                # Creating a network of nodes to represent the brain
                brain_nodes = VGroup()
                brain_connections = VGroup()
                # Create nodes in an ellipse shape to mimic a brain
                for i in range(30):
                    angle = i * (TAU / 30)
                    # Elliptical distribution
                    x = 2.5 * np.cos(angle)
                    y = 2.0 * np.sin(angle)
                    # Add some noise for organic look
                    if i % 2 == 0:
                        x *= 0.8
                        y *= 0.8
                    node = Dot(point=[x, y, 0], radius=0.08, color=TEAL)
                    brain_nodes.add(node)
                # Connect nodes
                for i in range(len(brain_nodes)):
                    # Connect to nearest neighbors
                    p1 = brain_nodes[i].get_center()
                    p2 = brain_nodes[(i + 1) % len(brain_nodes)].get_center()
                    p3 = brain_nodes[(i + 5) % len(brain_nodes)].get_center() # Cross connection
                    line1 = Line(p1, p2, stroke_width=1, stroke_opacity=0.6, color=BLUE)
                    line2 = Line(p1, p3, stroke_width=1, stroke_opacity=0.3, color=BLUE_E)
                    brain_connections.add(line1, line2)
                digital_brain = VGroup(brain_connections, brain_nodes).move_to(ORIGIN)
                # 2. Split Screen Assets
                divider = Line(UP * 4, DOWN * 4, stroke_width=2, color=WHITE)
                # Left Side: Traditional AI (Heavy Gear)
                gear_circle = Circle(radius=1.5, color=GREY_C, stroke_width=8)
                gear_teeth = VGroup()
                for t in range(0, 360, 45):
                    tooth = Square(side_length=0.6, color=GREY_C, fill_opacity=1).move_to(
                        (1.8 * np.cos(t * DEGREES)) * RIGHT + (1.8 * np.sin(t * DEGREES)) * UP
                    )
                    gear_teeth.add(tooth)
                heavy_gear = VGroup(gear_circle, gear_teeth).move_to(LEFT * 3.5)
                # Use Tex instead of MathTex(r"\text{...}") to avoid LaTeX compilation issues
                heavy_label = Tex(r"Traditional AI").scale(0.8).next_to(heavy_gear, DOWN)
                # Right Side: DeepSeek (Fast Circuit)
                circuit_group = VGroup()
                for _ in range(5):
                    # Create horizontal lines representing fast data flow
                    y_pos = np.random.uniform(-1.5, 1.5)
                    line = Line(LEFT, RIGHT).scale(1.5).move_to(RIGHT * 3.5 + UP * y_pos).set_color(TEAL)
                    circuit_group.add(line)
                # Use Tex instead of MathTex
                light_label = Tex(r"DeepSeek-V3").scale(0.8).next_to(circuit_group, DOWN).shift(DOWN*1.5) # Shifted to match gear label
                # 3. Text Overlays
                # Use Tex instead of MathTex for mixed numbers and text
                param_text = Tex(r"671", r" Billion Parameters", color=WHITE).scale(1.2)
                param_text[0].set_color(GOLD) # Highlight the number
                # Use Tex instead of MathTex
                efficiency_text = Tex(r"High Efficiency", color=TEAL).scale(1.5)
                # ---------------------------------------------------------
                # ANIMATION SEQUENCE (Total ~23 seconds)
                # ---------------------------------------------------------
                # Segment 1: Intro to the Digital Brain (0s - 7s)
                # Narration: "Imagine a supercomputer that rivals the smartest AI..."
                self.play(Create(brain_connections), run_time=3, rate_func=smooth)
                self.play(FadeIn(brain_nodes, scale=0.5), run_time=1)
                # Pulse effect to show it's "thinking"
                self.play(
                    digital_brain.animate.scale(1.05).set_color(TEAL_A),
                    run_time=1.5, 
                    rate_func=linear
                )
                self.play(digital_brain.animate.scale(1/1.05).set_color(BLUE), run_time=1.5)
                # Segment 2: Split Screen Comparison (7s - 15s)
                # Narration: "...costs a fraction... other models burn power..."
                # Transform brain into the Right side (Circuit) and fade in Left side
                self.play(
                    ReplacementTransform(digital_brain, circuit_group),
                    FadeIn(heavy_gear),
                    Create(divider),
                    Write(heavy_label),
                    Write(light_label),
                    run_time=2
                )
                # Animate the comparison
                # Gear turns slowly (Heavy/Slow)
                # Circuit flashes quickly (Light/Fast)
                # Create a loop for simultaneous animation
                for _ in range(2):
                    self.play(
                        Rotate(heavy_gear, angle=-PI/4, about_point=heavy_gear.get_center(), rate_func=linear),
                        LaggedStart(*[
                            ShowPassingFlash(
                                line.copy().set_color(YELLOW).set_stroke(width=4), 
                                time_width=0.3, 
                                run_time=1
                            )
                            for line in circuit_group
                        ], lag_ratio=0.1),
                        run_time=2
                    )
                # Segment 3: Parameters & Efficiency (15s - 23s)
                # Narration: "671 billion parameters... runs with incredible efficiency."
                # Fade out split screen elements slightly to focus on text
                self.play(
                    FadeOut(heavy_gear),
                    FadeOut(heavy_label),
                    FadeOut(divider),
                    circuit_group.animate.set_opacity(0.3),
                    light_label.animate.set_opacity(0.3),
                    run_time=1.5
                )
                # Show Parameter Count
                self.play(Write(param_text), run_time=2)
                self.wait(1)
                # Transform to Efficiency
                # We transform the text "671..." into "High Efficiency"
                self.play(
                    ReplacementTransform(param_text, efficiency_text),
                    # Make the background circuit glow briefly to emphasize efficiency
                    circuit_group.animate.set_opacity(1).set_color(GOLD),
                    run_time=2,
                    rate_func=smooth
                )
                # Final hold for narration about "smarter thinking"
                self.wait(2.5)
        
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
