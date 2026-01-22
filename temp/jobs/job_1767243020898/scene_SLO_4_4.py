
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
                # ASSETS GENERATION
                # ---------------------------------------------------------
                # 1. The Lemon
                lemon_body = Ellipse(width=2.0, height=1.5, color=YELLOW, fill_opacity=1)
                lemon_nub_l = Circle(radius=0.15, color=YELLOW, fill_opacity=1).move_to(lemon_body.get_left())
                lemon_nub_r = Circle(radius=0.15, color=YELLOW, fill_opacity=1).move_to(lemon_body.get_right())
                lemon = VGroup(lemon_body, lemon_nub_l, lemon_nub_r).move_to(DOWN * 0.5)
                # 2. The Knife
                handle = Rectangle(width=0.4, height=1.5, color=MAROON, fill_opacity=1)
                blade = Polygon(
                    [-0.2, 0, 0], [0.2, 0, 0], [0.2, 2.5, 0], [0, 3, 0], [-0.2, 2.5, 0],
                    color=GREY, fill_opacity=0.8, stroke_color=WHITE, stroke_width=1
                )
                blade.next_to(handle, UP, buff=0)
                knife = VGroup(handle, blade)
                knife.rotate(-PI/2).rotate(PI/4) # Angled for cutting
                knife.move_to(UP * 2 + RIGHT * 2)
                # 3. The Magician (Abstract Hat)
                hat_brim = Rectangle(width=2.0, height=0.2, color=PURPLE, fill_opacity=1)
                hat_top = Rectangle(width=1.2, height=1.5, color=PURPLE, fill_opacity=1).next_to(hat_brim, UP, buff=0)
                hat = VGroup(hat_brim, hat_top).move_to(UP * 2.5 + LEFT * 2)
                # 4. Spectators (Geometric Faces)
                def create_face(pos):
                    head = Circle(radius=0.6, color=WHITE, stroke_color=GREY)
                    eye_l = Circle(radius=0.08, color=BLACK, fill_opacity=1).move_to(head.get_center() + UL * 0.2)
                    eye_r = Circle(radius=0.08, color=BLACK, fill_opacity=1).move_to(head.get_center() + UR * 0.2)
                    mouth = Ellipse(width=0.2, height=0.1, color=BLACK, fill_opacity=1).move_to(head.get_center() + DOWN * 0.25)
                    return VGroup(head, eye_l, eye_r, mouth).move_to(pos)
                spec_1 = create_face(DL * 2 + LEFT * 1)
                spec_2 = create_face(DR * 2 + RIGHT * 1)
                spectators = VGroup(spec_1, spec_2)
                # 5. Narration / Subtitles
                # Using English for rendering safety, representing the Telugu narration conceptually
                subtitle = MathTex(r"\text{Is it Magic... or Black Magic?}", color=WHITE)
                subtitle.to_edge(DOWN)
                # 6. Blood Drops (Prepared)
                blood_group = VGroup()
                for i in range(5):
                    drop = Circle(radius=0.08, color=RED, fill_opacity=1)
                    drop.move_to(lemon.get_center())
                    blood_group.add(drop)
                # ---------------------------------------------------------
                # ANIMATION SEQUENCE (Total ~9.8s)
                # ---------------------------------------------------------
                # Scene Setup (2.0s)
                self.play(
                    FadeIn(hat, shift=DOWN),
                    GrowFromCenter(lemon),
                    FadeIn(spectators),
                    run_time=1.5,
                    rate_func=smooth
                )
                self.play(FadeIn(knife, shift=DL), run_time=0.5)
                # The Cut Action (1.5s)
                cut_path = lemon.get_center() + UP * 0.2
                self.play(
                    knife.animate.move_to(cut_path).rotate(-PI/8),
                    run_time=1.0,
                    rate_func=linear
                )
                # Shock Reaction & Bleeding (3.5s)
                # Change mouths to 'O' shape for shock
                shocked_mouth_1 = Circle(radius=0.15, color=BLACK, fill_opacity=1).move_to(spec_1[3].get_center())
                shocked_mouth_2 = Circle(radius=0.15, color=BLACK, fill_opacity=1).move_to(spec_2[3].get_center())
                self.play(
                    Transform(spec_1[3], shocked_mouth_1),
                    Transform(spec_2[3], shocked_mouth_2),
                    Write(subtitle),
                    run_time=0.5
                )
                # Animate blood dripping
                animations = []
                for i, drop in enumerate(blood_group):
                    # Staggered drop animation
                    delay = i * 0.2
                    drop_dest = drop.get_center() + DOWN * (1.5 + i * 0.3) + RIGHT * (np.random.uniform(-0.2, 0.2))
                    # Create drop, then fall
                    anim = Successive_Audio_Like_Timing(
                        FadeIn(drop, run_time=0.2),
                        drop.animate.move_to(drop_dest).set_rate_func(linear),
                        run_time=2.0 + delay
                    )
                    animations.append(anim)
                # We need to run these concurrently but staggered. 
                # Since we can't easily stagger inside one list without LaggedStart which applies to creation,
                # We will manually construct the timeline or just use LaggedStart on the group creation 
                # and then move them.
                # Simpler approach for "Dripping":
                self.add(blood_group) # Add hidden
                self.play(
                    LaggedStart(
                        *[d.animate.move_to(d.get_center() + DOWN * 2.5).set_opacity(0) for d in blood_group],
                        lag_ratio=0.4,
                        run_time=3.0,
                        rate_func=linear
                    )
                )
                # Explanation Text (2.8s)
                explanation = MathTex(r"\text{No... It's Chemistry!}", color=TEAL)
                explanation.next_to(lemon, UP, buff=0.5)
                # Chemical equation hint
                reaction = MathTex(r"\text{Methyl Orange} + \text{Acid} \rightarrow \text{Red}", font_size=36)
                reaction.next_to(explanation, UP)
                self.play(
                    FadeOut(subtitle),
                    FadeOut(knife),
                    Transform(hat, explanation), # Metaphorical transformation: Magic becomes Science
                    run_time=1.5
                )
                self.play(
                    Write(reaction),
                    spectators.animate.scale(0.9).set_opacity(0.5), # Focus on chemistry
                    run_time=1.3
                )
                self.wait(0.5)
        # Helper class to mimic staggered timing if needed, 
        # but LaggedStart used above is sufficient for the constraint.
            pass
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 9.812
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
