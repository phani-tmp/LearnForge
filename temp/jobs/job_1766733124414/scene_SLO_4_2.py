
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
                # Scene 4: Balancing the Load: The Auxiliary-Loss-Free Strategy for Expert Routing - Part 2
        # Duration: ~14.6 seconds
        # Setup experts
        experts = VGroup(*[Circle(radius=0.6, color=BLUE, fill_opacity=0.3) for _ in range(4)])
        experts.arrange(DOWN, buff=1.2).shift(RIGHT * 2)
        # Labels
        expert_labels = VGroup()
        for i, exp in enumerate(experts):
            if i == 0:
                label = MathTex(r"\text{Math}", color=WHITE).scale(0.6).move_to(exp.get_center())
            else:
                label = MathTex(r"E_" + str(i+1), color=WHITE).scale(0.6).move_to(exp.get_center())
            expert_labels.add(label)
        # The "Router" or input source
        router_node = Square(side_length=1.0, color=WHITE).shift(LEFT * 4)
        router_text = MathTex(r"\text{Input}").scale(0.5).move_to(router_node.get_center())
        # Initial State
        self.play(
            Create(experts),
            Write(expert_labels),
            Create(router_node),
            Write(router_text),
            run_time=1.5
        )
        # --- ACTION: Massive flow to the "Math" expert (Top one) ---
        # Narration: "What if everyone wants to talk to the 'Math' expert at the same time?"
        packet_group = VGroup()
        num_packets = 20
        packets = []
        # Create packets
        for i in range(num_packets):
            p = Dot(radius=0.08, color=YELLOW)
            p.move_to(router_node.get_center())
            packets.append(p)
            packet_group.add(p)
        self.add(packet_group)
        # Animate packets moving to the first expert (Math)
        # We stagger them to look like a stream
        anims = []
        for i, p in enumerate(packets):
            # Target is the Math expert (experts[0])
            # Add some randomness to the path start time
            anims.append(
                p.animate(
                    run_time=2.0, 
                    rate_func=linear, 
                    lag_ratio=i*0.1
                ).move_to(experts[0].get_left())
            )
        self.play(AnimationGroup(*anims, lag_ratio=0.1), run_time=3.0)
        # --- ACTION: Overload and Idle States ---
        # Narration: "That expert gets overwhelmed while the others sit idle."
        # 1. Math expert turns RED and shakes
        math_expert = experts[0]
        math_label_ref = expert_labels[0]
        # 2. Others turn GREY
        idle_experts = VGroup(*[experts[i] for i in range(1, 4)])
        idle_labels = VGroup(*[expert_labels[i] for i in range(1, 4)])
        # 3. Create the "Mountain" of data (Stack of rectangles next to Math expert)
        data_stack = VGroup()
        for i in range(12):
            rect = Rectangle(width=0.2, height=0.1, color=RED, fill_opacity=0.8)
            rect.next_to(math_expert, UP, buff=0.1 + (i * 0.12))
            data_stack.add(rect)
        self.play(
            # Math expert overload
            math_expert.animate.set_color(RED).set_fill(RED, opacity=0.5),
            math_label_ref.animate.set_color(RED_A),
            # Others go idle
            idle_experts.animate.set_color(GREY).set_fill(GREY, opacity=0.1),
            idle_labels.animate.set_color(GREY_B),
            # Show the pile up
            Create(data_stack, run_time=1.5),
            run_time=2.0
        )
        # --- ACTION: Zzz icons and Shaking ---
        # Narration: "This is called 'routing collapse.'"
        # Create Zzz icons
        zzz_group = VGroup()
        for exp in idle_experts:
            z = MathTex(r"Z_{zz}", color=GREY_A).scale(0.6).next_to(exp, RIGHT)
            zzz_group.add(z)
        # Shake animation (manual wiggle using linear rate_func)
        shake_anim = Sequence(
            math_expert.animate(run_time=0.1, rate_func=linear).shift(RIGHT * 0.1),
            math_expert.animate(run_time=0.1, rate_func=linear).shift(LEFT * 0.2),
            math_expert.animate(run_time=0.1, rate_func=linear).shift(RIGHT * 0.1),
        )
        collapse_text = MathTex(r"\text{Routing Collapse}", color=RED).scale(1.2).to_edge(UP)
        self.play(
            Write(zzz_group),
            Write(collapse_text),
            shake_anim,
            run_time=2.0
        )
        # --- ACTION: Bottleneck Warning ---
        # Narration: "It slows everything down and wastes computing power."
        # Warning Triangle
        triangle = Triangle(color=YELLOW, fill_opacity=1.0).scale(0.5)
        exclamation = MathTex(r"!", color=BLACK).scale(0.8).move_to(triangle.get_center_of_mass()).shift(DOWN*0.05)
        warning_sign = VGroup(triangle, exclamation).next_to(math_expert, LEFT, buff=0.5)
        # Flash the warning
        self.play(
            FadeIn(warning_sign, scale=0.5),
            math_expert.animate(rate_func=linear).scale(1.1), # Pulse
            run_time=0.5
        )
        self.play(
            math_expert.animate(rate_func=linear).scale(1/1.1), # Pulse back
            warning_sign.animate(rate_func=linear).set_opacity(0.3),
            run_time=0.5
        )
        self.play(
            warning_sign.animate(rate_func=linear).set_opacity(1.0),
            run_time=0.5
        )
        # Final hold to match narration timing
        self.wait(2.0)
        # Cleanup for next scene
        self.play(
            FadeOut(packets),
            FadeOut(warning_sign),
            FadeOut(data_stack),
            FadeOut(zzz_group),
            FadeOut(collapse_text),
            FadeOut(router_node),
            FadeOut(router_text),
            experts.animate.set_color(BLUE).set_fill(opacity=0.3), # Reset colors
            expert_labels.animate.set_color(WHITE),
            run_time=2.0
        )
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 14.612
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
