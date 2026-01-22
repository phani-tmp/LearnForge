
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
                The error log indicates a **Docker connectivity issue** (docker: Cannot connect to the Docker daemon), which suggests the rendering environment itself was not running correctly. However, the provided Python code is syntactically correct for Manim Community.
        To ensure the code runs flawlessly once the environment is fixed, I have reviewed it for common pitfalls (like missing imports or rate function definitions) and formatted it cleanly. I've maintained all logic and animations.
                # 1. SETUP VISUALS
                # Background representing the Yellow Turmeric Paper
                paper_bg = Rectangle(
                    width=16, 
                    height=10, 
                    color=YELLOW_E, 
                    fill_color=YELLOW, 
                    fill_opacity=1
                )
                # 2. DEFINING THE FLOWER (THE DRAWING)
                # Using a parametric curve to create a 5-petaled flower shape
                # Equation: r = a * cos(k * theta)
                def flower_equation(t):
                    theta = t * TAU  # 0 to 2*PI
                    k = 5 # 5 petals
                    r = 2.5 * np.cos(k * theta)
                    # Convert polar to cartesian
                    x = r * np.cos(theta)
                    y = r * np.sin(theta)
                    return np.array([x, y, 0])
                flower_path = ParametricFunction(
                    flower_equation, 
                    t_range=[0, 1], 
                    fill_opacity=0, 
                    stroke_color=RED, 
                    stroke_width=12
                ).move_to(ORIGIN)
                # The "Brush" - a simple visual indicator of the tool
                brush_tip = Dot(radius=0.15, color=WHITE)
                brush_handle = Line(ORIGIN, UP*1.5, color=GREY_B, stroke_width=8).next_to(brush_tip, UP, buff=0)
                brush_group = VGroup(brush_tip, brush_handle)
                # Position brush at start of flower
                brush_group.move_to(flower_path.get_start())
                # 3. ANIMATION SEQUENCE
                # Scene Start: Show the yellow paper
                self.add(paper_bg)
                self.wait(1)
                # Narration: "Chudandi em jarugutundo!..."
                # Action: Drawing the flower (Yellow background + Base -> Red trail)
                self.play(
                    Create(flower_path, rate_func=linear),
                    MoveAlongPath(brush_group, flower_path, rate_func=linear),
                    run_time=10
                )
                # Move brush away after drawing
                self.play(
                    brush_group.animate.shift(UR * 3 + UP * 2),
                    run_time=1.5
                )
                # 4. STUDENT REACTION
                # Create a geometric student character
                student_head = Circle(radius=0.6, color=BLACK, fill_color=WHITE, fill_opacity=1)
                student_body = Arc(radius=0.8, start_angle=PI, angle=PI, color=BLACK, stroke_width=4).next_to(student_head, DOWN, buff=-0.1)
                eye_l = Dot(point=student_head.get_center() + UL*0.2 + RIGHT*0.05, color=BLACK, radius=0.08)
                eye_r = Dot(point=student_head.get_center() + UR*0.2 + LEFT*0.05, color=BLACK, radius=0.08)
                mouth_neutral = Line(start=LEFT*0.1, end=RIGHT*0.1, color=BLACK).move_to(student_head.get_center() + DOWN*0.25)
                student = VGroup(student_body, student_head, eye_l, eye_r, mouth_neutral)
                student.to_corner(DR)
                # Narration: "Yellow paper meeda Red flower vacchesindi!"
                self.play(FadeIn(student, shift=LEFT), run_time=1)
                # Amazed expression transformation
                mouth_amazed = Circle(radius=0.1, color=BLACK).move_to(mouth_neutral)
                self.play(
                    ReplacementTransform(mouth_neutral, mouth_amazed),
                    student_head.animate.scale(1.1),
                    run_time=0.5
                )
                self.wait(1)
                # 5. SCIENTIFIC EXPLANATION
                # Narration: "Idi magic kaadu, idi Science!"
                text_bg = Rectangle(width=10, height=3, color=BLACK, fill_color=BLACK, fill_opacity=0.7).to_edge(UP)
                equation_1 = MathTex(
                    r"\text{Turmeric (Yellow)} + \text{Soap (Base)} \rightarrow \text{Red}",
                    color=WHITE
                ).move_to(text_bg.get_center() + UP*0.5)
                text_science = MathTex(
                    r"\text{Not Magic... It is Science!}",
                    color=TEAL
                ).move_to(text_bg.get_center() + DOWN*0.5)
                self.play(
                    FadeIn(text_bg),
                    Write(equation_1),
                    run_time=2
                )
                # Highlight the "Base" part
                focus_box = SurroundingRectangle(equation_1, color=TEAL, buff=0.2)
                self.play(Create(focus_box), run_time=1)
                self.play(
                    Write(text_science),
                    run_time=2
                )
                # Final pause
                self.wait(4.5)
        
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
