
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
                # 1. SETUP OBJECTS
                # ----------------
                # Input Query
                query_text = Text("How do I fix my car?", font_size=32).to_edge(LEFT, buff=1.0)
                query_box = SurroundingRectangle(query_text, color=WHITE, buff=0.2)
                query_group = VGroup(query_box, query_text)
                # Shared Expert (General Practitioner) - Located Top Center-Left
                shared_rect = Rectangle(height=1.5, width=2.5, color=BLUE, fill_opacity=0.2)
                shared_label = Text("Shared Expert\n(GP)", font_size=20, color=BLUE_A).move_to(shared_rect.get_center())
                shared_group = VGroup(shared_rect, shared_label).shift(UP * 2 + LEFT * 1)
                # Router - Located Bottom Center-Left
                router_circle = Circle(radius=0.8, color=WHITE, fill_opacity=0.2)
                router_label = Text("Router", font_size=20).move_to(router_circle.get_center())
                router_group = VGroup(router_circle, router_label).shift(DOWN * 1.5 + LEFT * 1)
                # Routed Experts (Specialists) - Located Right side
                # 1. Doctor (Top)
                doc_box = Square(side_length=1.5, color=RED, fill_opacity=0.2)
                doc_icon = Text("Doctor", font_size=20, color=RED_A)
                doc_group = VGroup(doc_box, doc_icon).move_to(RIGHT * 4 + UP * 2.5)
                # 2. Mechanic (Middle) - The Target
                mech_box = Square(side_length=1.5, color=GREEN, fill_opacity=0.2)
                mech_icon = Text("Mechanic", font_size=20, color=GREEN_A)
                mech_group = VGroup(mech_box, mech_icon).move_to(RIGHT * 4 + ORIGIN)
                # 3. Chef (Bottom)
                chef_box = Square(side_length=1.5, color=YELLOW, fill_opacity=0.2)
                chef_icon = Text("Chef", font_size=20, color=YELLOW_A)
                chef_group = VGroup(chef_box, chef_icon).move_to(RIGHT * 4 + DOWN * 2.5)
                experts_group = VGroup(doc_group, mech_group, chef_group)
                # 2. ANIMATION SEQUENCE
                # ---------------------
                # Phase 1: Intro Layout (0-4s)
                # Narration: "Think of the 'Shared Experts' as general practitioners..."
                self.play(
                    FadeIn(query_group, shift=RIGHT),
                    Create(shared_group),
                    Create(router_group),
                    Create(experts_group),
                    run_time=3,
                    rate_func=smooth
                )
                self.wait(1)
                # Phase 2: Signal Processing (4-9s)
                # Narration: "...who know a little bit about everything—grammar, basic facts. They are always involved."
                # Create signal dots
                signal_start = query_box.get_right()
                signal_shared = Dot(color=BLUE).move_to(signal_start)
                signal_router = Dot(color=WHITE).move_to(signal_start)
                path_to_shared = Line(signal_start, shared_rect.get_left(), color=GREY)
                path_to_router = Line(signal_start, router_circle.get_left(), color=GREY)
                self.play(
                    Create(path_to_shared),
                    Create(path_to_router),
                    run_time=1.5,
                    rate_func=linear
                )
                self.play(
                    MoveAlongPath(signal_shared, path_to_shared),
                    MoveAlongPath(signal_router, path_to_router),
                    run_time=1.5,
                    rate_func=linear
                )
                # Shared Expert Activates (Glow)
                self.play(
                    shared_rect.animate.set_fill(BLUE, opacity=0.6),
                    shared_rect.animate.set_stroke(width=6),
                    Flash(shared_rect, color=BLUE, line_length=0.2),
                    run_time=1.5
                )
                self.wait(0.5)
                # Phase 3: Routing Logic (9-15s)
                # Narration: "The 'Routed Experts' are the specialists—like a cardiologist or a mechanic."
                # Router Calculation Visualization (MathTex)
                router_math = MathTex(r"P(E|x)", font_size=24, color=WHITE).next_to(router_group, DOWN)
                self.play(Write(router_math), run_time=1)
                # Highlight Mechanic as the target
                target_arrow = Arrow(router_circle.get_right(), mech_box.get_left(), color=GREEN, buff=0.1)
                # Narration: "The model only calls them in when the specific topic demands it."
                self.play(
                    Create(target_arrow),
                    router_circle.animate.set_fill(WHITE, opacity=0.5),
                    run_time=2,
                    rate_func=smooth
                )
                signal_expert = Dot(color=GREEN).move_to(router_circle.get_right())
                self.play(
                    MoveAlongPath(signal_expert, target_arrow),
                    run_time=1.5,
                    rate_func=linear
                )
                # Phase 4: Expert Activation & Segmentation (15-20s)
                # Narration: "This fine-grained split ensures you aren't wasting computing power..."
                # Mechanic activates
                self.play(
                    mech_box.animate.set_fill(GREEN, opacity=0.8),
                    mech_box.animate.scale(1.1),
                    run_time=1
                )
                # Others fade/dim (Show X mark to represent 'ignored')
                x_doc = MathTex(r"\times", color=GREY, font_size=60).move_to(doc_box)
                x_chef = MathTex(r"\times", color=GREY, font_size=60).move_to(chef_box)
                self.play(
                    doc_group.animate.set_opacity(0.2),
                    chef_group.animate.set_opacity(0.2),
                    FadeIn(x_doc),
                    FadeIn(x_chef),
                    run_time=2
                )
                # Phase 5: Conclusion Text (20-24s)
                # Narration: "...asking a mechanic about heart surgery."
                final_text = Text("Fine-Grained Expert Segmentation", font_size=36, color=GOLD)
                final_text.to_edge(UP, buff=0.5)
                # Fixed typo: SurroundingRectangleangle -> SurroundingRectangle
                bg_rect = SurroundingRectangle(final_text, color=BLACK, fill_opacity=0.8)
                self.play(
                    FadeIn(bg_rect),
                    Write(final_text),
                    run_time=2
                )
                # Hold for final narration beat
                self.wait(2)
                # Cleanup (Optional, but good practice for rendering segments)
                self.play(FadeOut(VGroup(query_group, shared_group, router_group, experts_group, final_text, bg_rect, x_doc, x_chef, router_math, path_to_shared, path_to_router, target_arrow, signal_shared, signal_router, signal_expert)), run_time=1)
        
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
