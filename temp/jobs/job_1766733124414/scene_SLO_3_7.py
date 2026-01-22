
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
                # --- SCENE SETUP ---
        # Timing: ~18 seconds total
        # 1. SPLIT SCREEN SETUP (0s - 2s)
        divider = Line(UP * 3.5, DOWN * 3.5).set_color(GREY)
        # Left Side: Standard Model
        left_title = Text("Standard Model", font_size=32, color=RED_C).move_to(UL + DOWN*0.5 + LEFT*3.5)
        left_gpu = VGroup(
            Rectangle(width=1, height=1.5, color=GREY, fill_opacity=0.5),
            Text("GPU", font_size=16)
        ).arrange(DOWN, buff=0.1).move_to(LEFT * 5 + UP * 1.5)
        # Stack multiple GPUs to imply heavy resource usage
        left_gpus = VGroup(*[left_gpu.copy() for _ in range(4)]).arrange(RIGHT, buff=0.1).move_to(LEFT * 3.5 + UP * 1.5)
        # Memory Bar (Vertical)
        mem_frame_left = Rectangle(width=1.5, height=4, color=WHITE).move_to(LEFT * 3.5 + DOWN * 1)
        mem_label_left = Text("KV Cache Usage", font_size=20).next_to(mem_frame_left, UP, buff=0.1)
        # Right Side: DeepSeek-V3
        right_title = Text("DeepSeek-V3 (MLA)", font_size=32, color=GREEN_C).move_to(UR + DOWN*0.5 + RIGHT*3.5)
        right_gpu = VGroup(
            Rectangle(width=1, height=1.5, color=GREY, fill_opacity=0.5),
            Text("GPU", font_size=16)
        ).arrange(DOWN, buff=0.1).move_to(RIGHT * 3.5 + UP * 1.5)
        # Memory Bar (Vertical)
        mem_frame_right = Rectangle(width=1.5, height=4, color=WHITE).move_to(RIGHT * 3.5 + DOWN * 1)
        mem_label_right = Text("KV Cache Usage", font_size=20).next_to(mem_frame_right, UP, buff=0.1)
        # Labels for context length
        ctx_label_left = MathTex(r"\text{Context: } 0").scale(0.8).next_to(mem_frame_left, DOWN)
        ctx_label_right = MathTex(r"\text{Context: } 0").scale(0.8).next_to(mem_frame_right, DOWN)
        self.play(
            Create(divider),
            Write(left_title),
            Write(right_title),
            FadeIn(left_gpus),
            FadeIn(right_gpu),
            Create(mem_frame_left),
            Create(mem_frame_right),
            Write(mem_label_left),
            Write(mem_label_right),
            Write(ctx_label_left),
            Write(ctx_label_right),
            run_time=2
        )
        # 2. THE RACE ANIMATION (2s - 12s)
        # Trackers for memory fill (0 to 1) and context count
        t_mem_left = ValueTracker(0)
        t_mem_right = ValueTracker(0)
        t_ctx_left = ValueTracker(0)
        t_ctx_right = ValueTracker(0)
        # Dynamic Memory Fills
        mem_fill_left = always_redraw(lambda: 
            Rectangle(
                width=1.5, 
                height=4 * t_mem_left.get_value(), 
                color=RED, 
                fill_opacity=0.8,
                stroke_width=0
            ).align_to(mem_frame_left, DOWN)
        )
        mem_fill_right = always_redraw(lambda: 
            Rectangle(
                width=1.5, 
                height=4 * t_mem_right.get_value(), 
                color=GREEN, 
                fill_opacity=0.8,
                stroke_width=0
            ).align_to(mem_frame_right, DOWN)
        )
        # Dynamic Context Counters
        # Using MathTex updater logic manually since MathTex doesn't support direct ValueTracker linking easily in one line
        def update_ctx_left(mob):
            val = int(t_ctx_left.get_value())
            mob.become(MathTex(rf"\text{{Context: }} {val}").scale(0.8).next_to(mem_frame_left, DOWN).set_color(RED if val > 2000 else WHITE))
        def update_ctx_right(mob):
            val = int(t_ctx_right.get_value())
            mob.become(MathTex(rf"\text{{Context: }} {val}").scale(0.8).next_to(mem_frame_right, DOWN).set_color(GREEN))
        ctx_label_left.add_updater(update_ctx_left)
        ctx_label_right.add_updater(update_ctx_right)
        self.add(mem_fill_left, mem_fill_right)
        # Speed indicators (Arrow loops) to show inference speed
        speed_arrow_left = Arrow(start=LEFT*5, end=LEFT*2, color=RED, buff=0).next_to(ctx_label_left, DOWN)
        speed_arrow_right = Arrow(start=RIGHT*5, end=RIGHT*2, color=GREEN, buff=0).next_to(ctx_label_right, DOWN)
        speed_text_left = Text("Slow Generation", font_size=16, color=RED).next_to(speed_arrow_left, DOWN)
        speed_text_right = Text("Fast Generation", font_size=16, color=GREEN).next_to(speed_arrow_right, DOWN)
        self.play(FadeIn(speed_arrow_left), FadeIn(speed_arrow_right), Write(speed_text_left), Write(speed_text_right), run_time=1)
        # Animate the comparison
        # Left side: Fills up memory fast, context grows slow
        # Right side: Memory stays low, context grows fast
        self.play(
            # Left: Fills to 100% (OOM) quickly, Context only gets to 2048
            t_mem_left.animate(rate_func=linear).set_value(1),
            t_ctx_left.animate(rate_func=linear).set_value(2048),
            # Right: Fills to 20% (Efficient), Context gets to 10000
            t_mem_right.animate(rate_func=linear).set_value(0.2),
            t_ctx_right.animate(rate_func=linear).set_value(10000),
            # Flash the arrows to simulate processing beats
            Flash(speed_arrow_left, color=RED, run_time=3, rate_func=linear), # Slow flashes
            Flash(speed_arrow_right, color=GREEN, run_time=0.5, rate_func=linear), # Fast flashes
            run_time=8
        )
        # OOM Event on Left
        oom_text = Text("OUT OF MEMORY", color=RED, font_size=36, weight=BOLD).move_to(mem_frame_left.get_center())
        oom_bg = SurroundingRectangle(oom_text, fill_color=BLACK, fill_opacity=0.8)
        self.play(
            FadeIn(oom_bg),
            Write(oom_text),
            mem_fill_right.animate.set_color(TEAL), # Highlight success on right
            run_time=1
        )
        # 3. CONCLUSION / LOGO (12s - 17.78s)
        # Clear screen for final impact
        final_group = VGroup(
            Text("DeepSeek-V3", font_size=60, color=BLUE),
            Text("Efficient Inference", font_size=40, color=WHITE)
        ).arrange(DOWN, buff=0.5)
        self.play(
            FadeOut(VGroup(
                divider, left_title, left_gpus, mem_frame_left, mem_fill_left, mem_label_left, ctx_label_left, speed_arrow_left, speed_text_left, oom_text, oom_bg,
                right_title, right_gpu, mem_frame_right, mem_fill_right, mem_label_right, ctx_label_right, speed_arrow_right, speed_text_right
            )),
            run_time=1.5
        )
        self.play(
            Write(final_group[0]),
            run_time=1.5
        )
        self.play(
            FadeIn(final_group[1], shift=UP),
            run_time=1.5
        )
        self.wait(1)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 17.78
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
