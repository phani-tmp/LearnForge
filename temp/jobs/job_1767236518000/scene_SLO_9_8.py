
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
                # --- PART 1: FARMER & FERTILIZERS (0s - 8s) ---
        # 1. Background Setup (Field in Andhra Pradesh context)
        # Using simple geometry for the field
        sky = Rectangle(width=16, height=8, color=BLUE_A, fill_opacity=0.5).to_edge(UP)
        field = Rectangle(width=16, height=4, color=GREEN_C, fill_opacity=0.8).to_edge(DOWN)
        background = VGroup(sky, field)
        self.add(background)
        # 2. Farmer Character (Geometric)
        # Head
        f_head = Circle(radius=0.25, color=WHITE, fill_opacity=1).shift(UP*0.5 + LEFT*4)
        # Body
        f_body = Line(f_head.get_bottom(), f_head.get_bottom() + DOWN*1.2, color=WHITE)
        # Limbs
        f_arm_l = Line(f_body.get_top() + DOWN*0.3, f_body.get_top() + DOWN*0.6 + LEFT*0.4, color=WHITE)
        f_arm_r = Line(f_body.get_top() + DOWN*0.3, f_body.get_top() + DOWN*0.6 + RIGHT*0.4, color=WHITE)
        f_leg_l = Line(f_body.get_bottom(), f_body.get_bottom() + DOWN*0.6 + LEFT*0.2, color=WHITE)
        f_leg_r = Line(f_body.get_bottom(), f_body.get_bottom() + DOWN*0.6 + RIGHT*0.2, color=WHITE)
        farmer = VGroup(f_head, f_body, f_arm_l, f_arm_r, f_leg_l, f_leg_r)
        # Fertilizer "Bag" and Particles
        bag = Circle(radius=0.2, color="#A52A2A", fill_opacity=1).move_to(f_arm_r.get_end())
        farmer.add(bag)
        # 3. Animation: Farmer spreading fertilizer
        # Create particles that will fall
        particles = VGroup()
        for i in range(20):
            p = Dot(radius=0.04, color=WHITE)
            # Randomize start slightly around the bag relative position
            p.move_to(bag.get_center()) 
            particles.add(p)
        # Animate Farmer moving Right and particles falling
        self.play(FadeIn(farmer), run_time=1)
        # We move the farmer and animate particles simultaneously
        # Particles fall from the bag's moving position
        # Simulation of spreading:
        # We animate the farmer shifting right, and particles appearing and falling
        def update_particles(mob, alpha):
            # Simple effect: reveal particles over time and move them down
            n = len(mob)
            active_n = int(n * alpha)
            for i in range(active_n):
                mob[i].set_opacity(1)
                # Fall down relative to their creation point (simulated)
                # Since we can't easily track dynamic creation in a simple transform,
                # we cheat by moving them with the farmer then dropping them.
                pass
        # Simplified approach: Move farmer, leave trail of dots
        trail_dots = VGroup()
        for i in range(10):
            d = Dot(color=WHITE, radius=0.05).move_to(bag.get_center() + RIGHT*i*0.6 + DOWN*0.5)
            trail_dots.add(d)
        self.play(
            farmer.animate.shift(RIGHT*6),
            ShowIncreasingSubsets(trail_dots),
            run_time=4,
            rate_func=linear
        )
        # 4. Chemical Formulas (Salts)
        # "Fertilizers are Salts"
        salt_text = MathTex(r"\text{Fertilizers} = \text{Salts}", color=YELLOW).to_edge(UP).add_background_rectangle()
        # Common fertilizer salts
        formulas = VGroup(
            MathTex(r"NH_4NO_3", color=WHITE),      # Ammonium Nitrate
            MathTex(r"(NH_4)_2SO_4", color=WHITE),  # Ammonium Sulfate
            MathTex(r"KCl", color=WHITE)            # Potassium Chloride
        ).arrange(RIGHT, buff=1).next_to(salt_text, DOWN).add_background_rectangle()
        self.play(Write(salt_text), FadeIn(formulas), run_time=2)
        # --- PART 2: ZOOM OUT TO STUDENT (8s - 14s) ---
        # 5. Create Student Scene Elements
        # Student writing notes
        desk = Rectangle(width=14, height=3, color=BROWN_C, fill_opacity=1).to_edge(DOWN)
        notebook = Rectangle(width=5, height=3.5, color=WHITE, fill_opacity=1).move_to(DOWN)
        student_arm = VGroup(
            Line(DR*3, notebook.get_center(), color=BLUE_D, stroke_width=15),
            Circle(radius=0.2, color=ORANGE, fill_opacity=1).move_to(notebook.get_center()) # Hand
        )
        pen = Line(notebook.get_center(), notebook.get_center() + UL*0.5, color=BLACK, stroke_width=4)
        student_scene = VGroup(desk, notebook, student_arm, pen)
        # 6. Transition
        # Group the field scene
        field_scene_group = VGroup(background, farmer, trail_dots, salt_text, formulas)
        # "Zoom out" effect: Scale field down into the notebook and fade in student desk
        self.play(
            field_scene_group.animate.scale(0.1).move_to(notebook.get_center()).set_opacity(0),
            FadeIn(student_scene),
            run_time=2,
            rate_func=smooth
        )
        # 7. Writing Animation
        # Create text lines on the notebook
        notes = VGroup(
            Line(notebook.get_corner(UL) + DR*0.5, notebook.get_corner(UR) + DL*0.5 + DOWN*0.2, color=BLACK),
            Line(notebook.get_corner(UL) + DR*0.5 + DOWN*0.5, notebook.get_corner(UR) + DL*0.5 + DOWN*0.7, color=BLACK),
            Line(notebook.get_corner(UL) + DR*0.5 + DOWN*1.0, notebook.get_corner(UR) + DL*0.5 + DOWN*1.2, color=BLACK)
        )
        self.play(
            Create(notes),
            Wiggle(pen, scale_value=1.2, rotation_angle=0.1 * PI), # Simulate writing motion
            run_time=3
        )
        # --- PART 3: CLOSING TEXT (14s - 18.7s) ---
        # 8. Clear and Show Final Message
        self.play(FadeOut(student_scene), FadeOut(notes), run_time=1)
        # Telugu and English Text
        # Note: Telugu rendering depends on system fonts. 
        # If squares appear, it means the font is missing in the render environment.
        # Using standard Text object which usually finds a fallback.
        msg_telugu = Text("సైన్స్ ప్రతిచోటా ఉంది", font_size=48, color=YELLOW).shift(UP*0.5)
        msg_english = Text("Science is Everywhere", font_size=40, color=WHITE).next_to(msg_telugu, DOWN)
        final_group = VGroup(msg_telugu, msg_english)
        self.play(Write(final_group), run_time=2.5)
        self.wait(1.2)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 18.764
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
