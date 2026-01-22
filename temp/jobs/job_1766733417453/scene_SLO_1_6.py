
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
        # SCENE CONFIGURATION
        # Duration: ~29.732 seconds
        # ---------------------------------------------------------
        # Color Palette
        CHIP_COLOR = GREY_D
        CORE_COLOR = DARK_BLUE
        CORE_ACTIVE = TEAL
        FP8_COLOR = YELLOW
        HIGH_PREC_COLOR = RED
        PIPE_FWD = BLUE
        PIPE_BWD = GREEN
        # ---------------------------------------------------------
        # SECTION 1: GPU SCHEMATIC & FP8 (0s - 12s)
        # ---------------------------------------------------------
        # Create GPU Schematic
        chip_frame = Rectangle(width=6, height=6, color=WHITE, fill_color=CHIP_COLOR, fill_opacity=0.5)
        chip_label = MathTex(r"\text{GPU Core}", font_size=36).next_to(chip_frame, UP)
        # Create Grid of Cores (4x4)
        cores = VGroup()
        for i in range(4):
            for j in range(4):
                core = Square(side_length=1.0, color=WHITE, fill_color=CORE_COLOR, fill_opacity=0.8)
                core.move_to(np.array([i*1.2 - 1.8, j*1.2 - 1.8, 0]))
                cores.add(core)
        gpu_group = VGroup(chip_frame, cores, chip_label).scale(0.8)
        # Animate entry
        self.play(FadeIn(gpu_group), run_time=1.5)
        self.wait(0.5)
        # Create Data Packets (FP8 and High Precision)
        # Narration: "They used FP8 mixed precision training..."
        packets = VGroup()
        packet_paths = []
        # Create a stream of packets
        # Mostly Yellow (FP8), some Red (High Precision)
        for k in range(12):
            is_fp8 = k % 4 != 0 # 3 out of 4 are FP8
            color = FP8_COLOR if is_fp8 else HIGH_PREC_COLOR
            text = r"FP8" if is_fp8 else r"HP"
            pkt = VGroup(
                Square(side_length=0.4, color=color, fill_opacity=0.8),
                MathTex(text, font_size=16, color=BLACK)
            )
            # Position them off screen left, targeting random cores
            start_pos = LEFT * 7 + UP * np.random.uniform(-2, 2)
            target_core = cores[np.random.randint(0, 16)]
            end_pos = target_core.get_center()
            pkt.move_to(start_pos)
            packets.add(pkt)
            packet_paths.append((start_pos, end_pos))
        # Text explanation
        fp8_text = MathTex(r"\text{FP8: Fast Calculation}", color=FP8_COLOR).to_edge(UP).shift(LEFT*2)
        hp_text = MathTex(r"\text{High Prec: Stability}", color=HIGH_PREC_COLOR).next_to(fp8_text, DOWN, aligned_edge=LEFT)
        self.play(Write(fp8_text), run_time=1)
        self.play(Write(hp_text), run_time=1)
        # Animate packets zooming into cores
        # Narration: "...lower precision data that moves much faster..."
        animations = []
        for i, pkt in enumerate(packets):
            start, end = packet_paths[i]
            # Use linear for speed, different start times via lag_ratio in AnimationGroup if needed, 
            # but here we construct individual MoveAlongPath or transforms
            line = Line(start, end)
            anim = MoveAlongPath(pkt, line, rate_func=linear, run_time=2.0)
            animations.append(anim)
        self.play(AnimationGroup(*animations, lag_ratio=0.15))
        # Flash cores to show processing
        self.play(cores.animate.set_color(CORE_ACTIVE), run_time=0.5)
        self.play(cores.animate.set_color(CORE_COLOR), run_time=0.5)
        self.wait(1)
        # Cleanup Section 1
        self.play(
            FadeOut(gpu_group), 
            FadeOut(packets), 
            FadeOut(fp8_text), 
            FadeOut(hp_text),
            run_time=1.5
        )
        # ---------------------------------------------------------
        # SECTION 2: DUALPIPE / ZIPPER ANALOGY (12s - 22s)
        # ---------------------------------------------------------
        # Narration: "...combined with their 'DualPipe' algorithm..."
        title_dual = MathTex(r"\text{DualPipe Algorithm}", font_size=48, color=WHITE).to_edge(UP)
        self.play(Write(title_dual), run_time=1)
        # Construct the "Zipper"
        # Two rows of blocks. 
        # Row 1 (Forward): Blocks at 0, 2, 4... (Gaps at 1, 3, 5)
        # Row 2 (Backward): Blocks at 1, 3, 5... (Gaps at 0, 2, 4)
        block_width = 1.5
        block_height = 0.8
        # Forward Pass Group (Blue)
        fwd_group = VGroup()
        fwd_label = MathTex(r"\text{Forward}", color=PIPE_FWD).move_to(LEFT * 5 + UP * 1.5)
        for i in range(4):
            rect = Rectangle(width=block_width, height=block_height, color=PIPE_FWD, fill_opacity=0.6)
            # Position with gaps
            rect.move_to(LEFT * 3 + RIGHT * (i * 2 * block_width) + UP * 1.5)
            # Add label
            lbl = MathTex(r"F_" + str(i+1), font_size=24)
            lbl.move_to(rect.get_center())
            fwd_group.add(VGroup(rect, lbl))
        # Backward Pass Group (Green)
        bwd_group = VGroup()
        bwd_label = MathTex(r"\text{Backward}", color=PIPE_BWD).move_to(LEFT * 5 + DOWN * 1.5)
        for i in range(4):
            rect = Rectangle(width=block_width, height=block_height, color=PIPE_BWD, fill_opacity=0.6)
            # Position offset to fill gaps of row above
            # Start one block width to the right of the first FWD block
            rect.move_to(LEFT * 3 + RIGHT * ((i * 2 * block_width) + block_width) + DOWN * 1.5)
            # Add label
            lbl = MathTex(r"B_" + str(i+1), font_size=24)
            lbl.move_to(rect.get_center())
            bwd_group.add(VGroup(rect, lbl))
        self.play(
            FadeIn(fwd_label), FadeIn(fwd_group),
            FadeIn(bwd_label), FadeIn(bwd_group),
            run_time=2
        )
        # Narration: "...overlap computation and communication..."
        # Animate the "Zipper" closing -> Merging to y=0
        self.play(
            fwd_group.animate.shift(DOWN * 1.5),
            bwd_group.animate.shift(UP * 1.5),
            fwd_label.animate.shift(DOWN * 0.8).set_opacity(0),
            bwd_label.animate.shift(UP * 0.8).set_opacity(0),
            run_time=2.0,
            rate_func=smooth
        )
        # Now we have a solid line of blocks
        merged_pipeline = VGroup(fwd_group, bwd_group)
        # Add a "Communication" bracket to show what was hidden
        # Just highlighting that gaps are gone
        brace = Brace(merged_pipeline, DOWN)
        text_overlap = brace.get_text("Overlapped Execution")
        self.play(GrowFromCenter(brace), Write(text_overlap), run_time=1.5)
        self.wait(1.5)
        # ---------------------------------------------------------
        # SECTION 3: MAX EFFICIENCY (22s - 29.732s)
        # ---------------------------------------------------------
        # Narration: "...keeping their GPUs running at max efficiency."
        # Transform the blocks into a continuous flow stream
        # Create a long rectangle representing continuous utilization
        continuous_stream = Rectangle(width=12, height=block_height, color=GOLD, fill_opacity=0.8)
        continuous_stream.move_to(merged_pipeline.get_center())
        utilization_text = MathTex(r"\text{GPU Utilization: } 100\%", font_size=40, color=GOLD)
        utilization_text.next_to(continuous_stream, UP, buff=0.5)
        # Transition blocks to solid gold bar
        self.play(
            FadeOut(brace), 
            FadeOut(text_overlap),
            ReplacementTransform(merged_pipeline, continuous_stream),
            run_time=1.5
        )
        self.play(Write(utilization_text), run_time=1)
        # Animate a "flow" effect on the stream (sliding texture)
        # We can simulate this by moving lines across the rectangle
        flow_lines = VGroup()
        for i in range(10):
            l = Line(UP*0.4, DOWN*0.4, color=WHITE, stroke_opacity=0.5)
            l.move_to(continuous_stream.get_left() + RIGHT * i * 1.2)
            flow_lines.add(l)
        # Mask lines to stay inside rectangle (visual trick, just place them on UP)
        self.add(flow_lines)
        # Move lines right to simulate speed
        self.play(
            flow_lines.animate.shift(RIGHT * 3),
            run_time=3.5,
            rate_func=linear
        )
        # Final fade out
        self.play(FadeOut(Group(*self.mobjects)), run_time=1)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 29.732
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
