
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
                # Scene 2: The Architecture Explained: DeepSeekMoE and Fine-Grained Expert Specialization - Part 3
        # Narration: "Here is the clever part: not all experts are treated the same. DeepSeek uses 'Shared Experts' that are always active. These handle the common stuff—basic grammar, sentence structure, and general logic. They are the foundation that supports every single query."
        # Setup the Core (Shared Experts)
        core_radius = 1.2
        core = Circle(radius=core_radius, color=GOLD, fill_opacity=0.2).set_stroke(GOLD, width=6)
        core_text = Text("Shared Experts", font_size=24, color=GOLD).next_to(core, DOWN, buff=0.2)
        # Create a glow effect using concentric circles
        glow_circles = VGroup(*[
            Circle(radius=core_radius + i*0.15, color=GOLD, stroke_opacity=0.6 - i*0.1, stroke_width=2)
            for i in range(4)
        ])
        # Setup Abstract Symbols (Grammar & Logic)
        # Using MathTex for logic and grammar symbols
        symbols = VGroup(
            MathTex(r"\forall", color=YELLOW),
            MathTex(r"\text{Subj}", color=BLUE_C),
            MathTex(r"\implies", color=YELLOW),
            MathTex(r"\{ \dots \}", color=TEAL),
            MathTex(r"\exists", color=YELLOW),
            MathTex(r"\text{Verb}", color=BLUE_C),
            MathTex(r"\Sigma", color=TEAL),
            MathTex(r"?", color=RED_B)
        )
        # Position symbols in a circle around the core
        for i, mob in enumerate(symbols):
            angle = i * (TAU / len(symbols))
            mob.move_to(np.array([3.5 * np.cos(angle), 3.5 * np.sin(angle), 0]))
        # Setup Data Streams
        # Path entering from LEFT
        path_in = Line(LEFT * 8, core.get_left(), color=GREY_D)
        # Paths branching out to RIGHT
        path_out_top = Line(core.get_right(), RIGHT * 8 + UP * 2.5, color=GREY_D)
        path_out_mid = Line(core.get_right(), RIGHT * 8, color=GREY_D)
        path_out_bot = Line(core.get_right(), RIGHT * 8 + DOWN * 2.5, color=GREY_D)
        paths_out = VGroup(path_out_top, path_out_mid, path_out_bot)
        # Animation Sequence starts here
        # 1. Introduce the Shared Experts Core (approx 3s)
        # Pulse the core to show it's "always active"
        self.play(
            FadeIn(core),
            Create(glow_circles),
            Write(core_text),
            run_time=2,
            rate_func=smooth
        )
        # Continuous pulse animation for the core (simulated by scaling up and down slightly)
        self.play(
            core.animate.scale(1.05).set_rate_func(smooth),
            glow_circles.animate.scale(1.05).set_rate_func(smooth),
            run_time=1
        )
        # 2. Introduce Symbols (Grammar/Logic) (approx 4s)
        # They fade in and start orbiting
        self.play(
            FadeIn(symbols, shift=UP),
            run_time=1.5
        )
        # Start rotation of symbols. We use a ValueTracker or just Rotate in a loop, 
        # but to keep the scene linear and mix with other animations, we use a continuous updater or long rotation.
        # Since we need to animate data flow simultaneously, we'll use a Rotation object that runs alongside.
        self.play(
            Rotate(symbols, angle=PI/4, about_point=ORIGIN, rate_func=linear),
            core.animate.scale(1/1.05).set_rate_func(smooth), # Return scale to normal
            glow_circles.animate.scale(1/1.05).set_rate_func(smooth),
            run_time=2.5
        )
        # 3. Data Flow Animation (approx 9-10s)
        # Create packets (dots) that flow In -> Core -> Out
        packets = VGroup()
        animations = []
        # Generate several waves of packets
        for i in range(12):
            # Create a dot
            dot = Dot(radius=0.08, color=WHITE)
            dot.move_to(path_in.get_start())
            # Choose a random exit path
            exit_path = paths_out[i % 3]
            # Create the path for this specific dot: In -> Core (wait/process) -> Out
            # Note: To make it look like it goes through the core, we can just trace the lines.
            # We will use MoveAlongPath.
            # Visual trick: Dot moves to core center, changes color to GOLD, then moves out
            # Calculate timings based on 'i' to stagger them
            # We add these to a list to play simultaneously or use lag_ratio in a Successsion,
            # but since we are in the main flow, we construct the sequence manually.
            pass
        # Since we cannot easily spawn dynamic animations in a loop without a custom updater in this snippet constraint,
        # We will create a VGroup of dots and animate them with a lag_ratio using LaggedStart or similar.
        # Let's define the travel path as one continuous bezier or polyline for visual smoothness
        # But splitting it is better for the "processing" pause effect.
        # Simplified visual flow:
        # Stream entering
        stream_in = DashedLine(LEFT*7, core.get_left(), dash_length=0.2).set_color(GREY)
        # Streams exiting
        stream_out_1 = DashedLine(core.get_right(), RIGHT*7+UP*2, dash_length=0.2).set_color(GREY)
        stream_out_2 = DashedLine(core.get_right(), RIGHT*7, dash_length=0.2).set_color(GREY)
        stream_out_3 = DashedLine(core.get_right(), RIGHT*7+DOWN*2, dash_length=0.2).set_color(GREY)
        self.add(stream_in, stream_out_1, stream_out_2, stream_out_3)
        self.play(
            Create(stream_in), 
            Create(stream_out_1), 
            Create(stream_out_2), 
            Create(stream_out_3),
            run_time=1.5
        )
        # Create a large group of dots to flow
        dots_in = VGroup(*[Dot(color=WHITE, radius=0.06) for _ in range(15)])
        dots_out = VGroup(*[Dot(color=GOLD, radius=0.06) for _ in range(15)])
        # Arrange dots on the input line initially (off screen or at start)
        for dot in dots_in:
            dot.move_to(LEFT * 8)
        # Animation: Move dots continuously
        # We will simulate the flow by animating a value tracker or just moving the group.
        # A cleaner way for Manim without classes is creating individual animations.
        total_flow_time = 8.0
        # Rotate symbols continuously during flow
        self.play(
            Rotate(symbols, angle=PI, about_point=ORIGIN, rate_func=linear),
            # Pulse core
            core.animate.set_fill(opacity=0.4),
            # Simulate flow with multiple MoveAlongPath with lags
            AnimationGroup(
                *[
                    SequentialAnimation(
                        MoveAlongPath(dots_in[k], path_in, rate_func=linear, run_time=1.5),
                        Wait(0.1), # Processing time
                        MoveAlongPath(dots_out[k], paths_out[k % 3], rate_func=linear, run_time=1.5),
                    )
                    for k in range(15)
                ],
                lag_ratio=0.3
            ),
            run_time=total_flow_time
        )
        # Final subtle pulse to finish the scene
        self.play(
            core.animate.set_fill(opacity=0.2),
            FadeOut(dots_in),
            FadeOut(dots_out),
            run_time=1.2
        )
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 16.772
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
