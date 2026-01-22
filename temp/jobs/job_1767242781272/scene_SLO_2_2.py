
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
                # Setup the scene elements
        # 1. Fermat Representation (Placeholder for Portrait)
        fermat_frame = Rectangle(height=4, width=3, color=GOLD)
        fermat_label = Text("Pierre de Fermat", font_size=24, color=GOLD).next_to(fermat_frame, DOWN)
        fermat_group = VGroup(fermat_frame, fermat_label).to_edge(LEFT, buff=1)
        # 2. The Graph Setup
        ax = Axes(
            x_range=[0, 6, 1],
            y_range=[0, 6, 1],
            x_length=6,
            y_length=5,
            axis_config={"color": GREY, "include_tip": True}
        ).to_edge(RIGHT, buff=1)
        labels = ax.get_axis_labels(x_label="x", y_label="y")
        # Define the function (a simple parabola for visual clarity)
        def func(x):
            return 0.2 * (x - 2)**2 + 1.5
        curve = ax.plot(func, color=BLUE, x_range=[0, 5.5])
        curve_label = MathTex(r"f(x)").set_color(BLUE).next_to(curve, UP, buff=0.2)
        # 3. Points and Lines
        x_val = 2.0
        e_val = 1.5 # Exaggerated size for 'e' to be visible
        x_pos = ax.c2p(x_val, func(x_val))
        xe_pos = ax.c2p(x_val + e_val, func(x_val + e_val))
        # Vertical lines
        v_line_1 = ax.get_vertical_line(ax.i2gp(x_val, curve), line_func=Line, color=WHITE, stroke_width=2).set_opacity(0.5)
        v_line_2 = ax.get_vertical_line(ax.i2gp(x_val + e_val, curve), line_func=Line, color=YELLOW, stroke_width=2).set_opacity(0.5)
        # Dots
        dot_1 = Dot(point=ax.c2p(x_val, func(x_val)), color=WHITE)
        dot_2 = Dot(point=ax.c2p(x_val + e_val, func(x_val + e_val)), color=YELLOW)
        # Labels for x-axis
        label_x = MathTex(r"x").next_to(v_line_1, DOWN).scale(0.7)
        label_xe = MathTex(r"x+e").next_to(v_line_2, DOWN).scale(0.7)
        # The increment brace
        brace_e = BraceBetweenPoints(
            ax.c2p(x_val, 0), 
            ax.c2p(x_val + e_val, 0), 
            direction=DOWN,
            buff=0.4
        )
        label_e = brace_e.get_text(r"e").set_color(YELLOW)
        # 4. The Adequality Equation
        # "Adequality" often represented as pseudo-equality or approx
        equation = MathTex(
            r"f(x)", r"\approx", r"f(x+e)"
        ).scale(1.2).to_edge(UP).shift(RIGHT * 2)
        equation[0].set_color(BLUE) # f(x)
        equation[2].set_color(YELLOW) # f(x+e)
        # ANIMATION SEQUENCE (Total approx 11.5s)
        # Narrator: "Pierre de Fermat approached this with a technique called 'adequality.'"
        # Time: 0s - 3.5s
        self.play(
            FadeIn(fermat_group, shift=RIGHT),
            run_time=2,
            rate_func=linear
        )
        self.wait(1.5)
        # Narrator: "He compared the value of a function at a specific point..."
        # Time: 3.5s - 6.5s
        self.play(
            Create(ax),
            Write(labels),
            run_time=1.5,
            rate_func=smooth
        )
        self.play(
            Create(curve),
            FadeIn(v_line_1),
            FadeIn(dot_1),
            Write(label_x),
            run_time=1.5,
            rate_func=smooth
        )
        # Narrator: "...with its value after a tiny, almost negligible increment."
        # Time: 6.5s - 9.5s
        self.play(
            GrowFromPoint(brace_e, ax.c2p(x_val, 0)),
            Write(label_e),
            run_time=1,
            rate_func=smooth
        )
        self.play(
            FadeIn(v_line_2),
            FadeIn(dot_2),
            Write(label_xe),
            run_time=1,
            rate_func=smooth
        )
        self.wait(1)
        # Visual Equation appearing to match narration context
        # Time: 9.5s - 11.5s
        self.play(
            TransformFromCopy(dot_1, equation[0]),
            TransformFromCopy(dot_2, equation[2]),
            Write(equation[1]),
            run_time=1.5,
            rate_func=smooth
        )
        self.wait(0.588) # Pad to exact 11.588s
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 11.588
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
