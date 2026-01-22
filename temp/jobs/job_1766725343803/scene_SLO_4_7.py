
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
        # Main Model (Transformer Backbone)
        main_model_box = Rectangle(height=3.5, width=2.5, fill_color=BLUE, fill_opacity=0.5, color=BLUE_E)
        main_model_label = MathTex(r"\text{Main}", r"\\", r"\text{Model}").scale(0.8).move_to(main_model_box)
        main_model = VGroup(main_model_box, main_model_label).move_to(LEFT * 2)
        # MTP Modules (The "Training Wheels")
        mtp_boxes = VGroup()
        connections = VGroup()
        for i in range(3):
            box = Square(side_length=0.8, fill_color=TEAL, fill_opacity=0.5, color=TEAL_E)
            label = MathTex(r"M_{" + str(i+1) + r"}").scale(0.6).move_to(box)
            mtp_mod = VGroup(box, label)
            # Position MTP modules to the right, stacked vertically
            mtp_mod.move_to(RIGHT * 2 + UP * (1 - i))
            mtp_boxes.add(mtp_mod)
            # Create connection lines
            line = Line(main_model_box.get_right(), mtp_mod.get_left(), color=GREY)
            connections.add(line)
        mtp_group = VGroup(mtp_boxes, connections)
        # Initial State: Training Setup
        training_label = MathTex(r"\textbf{Training Phase}").to_edge(UP).set_color(YELLOW)
        self.play(
            FadeIn(main_model),
            FadeIn(mtp_group),
            Write(training_label),
            run_time=2
        )
        self.wait(1)
        # 2. ANIMATION: "TRAINING WHEELS" ANALOGY
        # Highlight MTP modules
        self.play(
            mtp_boxes.animate.set_color(YELLOW),
            run_time=1.5
        )
        training_wheels_text = MathTex(r"\text{Auxiliary Heads}").next_to(mtp_boxes, RIGHT).scale(0.7)
        self.play(Write(training_wheels_text), run_time=1)
        self.wait(2)
        # 3. ANIMATION: DISCARDING MTPs
        # Narration: "When you chat... we can simply discard the MTP modules."
        # Fade out text and label
        self.play(
            FadeOut(training_wheels_text),
            FadeOut(training_label),
            run_time=1
        )
        # Detach: Fade out connections first
        self.play(FadeOut(connections), run_time=1)
        # MTPs float away and fade
        self.play(
            mtp_boxes.animate.shift(RIGHT * 2).set_opacity(0),
            run_time=2,
            rate_func=smooth
        )
        self.remove(mtp_boxes) # Clean up
        # 4. ANIMATION: OPTIMIZATION (GLOW)
        # Narration: "The Main Model is now stronger..."
        # Center the main model
        self.play(
            main_model.animate.move_to(ORIGIN),
            run_time=1.5,
            rate_func=smooth
        )
        # Transformation: Blue -> Gold (Symbolizing optimized weights)
        optimized_box = Rectangle(height=3.5, width=2.5, fill_color=GOLD, fill_opacity=0.6, color=GOLD_E)
        optimized_label = MathTex(r"\text{Optimized}", r"\\", r"\text{Model}").scale(0.8).set_color(BLACK).move_to(optimized_box)
        optimized_model = VGroup(optimized_box, optimized_label).move_to(ORIGIN)
        self.play(
            ReplacementTransform(main_model, optimized_model),
            run_time=1.5
        )
        # Flash effect to emphasize robustness
        self.play(Indicate(optimized_model, color=WHITE, scale_factor=1.05), run_time=1)
        self.wait(1)
        # 5. ANIMATION: INFERENCE / CHAT INTERFACE
        # Narration: "...runs just as fast as a normal model."
        inference_label = MathTex(r"\textbf{Inference Mode}").to_edge(UP).set_color(GREEN)
        # Move model left to make room for chat
        self.play(
            optimized_model.animate.to_edge(LEFT, buff=1.5),
            Write(inference_label),
            run_time=1.5
        )
        # Create Chat Interface
        chat_window = Rectangle(height=5, width=4, color=WHITE).to_edge(RIGHT, buff=1)
        chat_header = Rectangle(height=0.8, width=4, fill_color=GREY_D, fill_opacity=1, color=WHITE).align_to(chat_window, UP)
        header_text = MathTex(r"\text{DeepSeek-V3}").scale(0.6).move_to(chat_header)
        chat_ui = VGroup(chat_window, chat_header, header_text)
        self.play(FadeIn(chat_ui), run_time=1)
        # 6. FAST GENERATION SIMULATION
        # Create a stream of tokens (dots) flowing from model to chat
        # And lines of text appearing in the chat window
        text_lines = VGroup()
        start_y = chat_header.get_bottom()[1] - 0.4
        # Generate dummy text lines
        for i in range(8):
            # Varying lengths for realism
            width = 3 if i % 2 == 0 else 2.5
            if i == 7: width = 1.5
            line = Line(start=LEFT * (width/2), end=RIGHT * (width/2), stroke_width=4, color=GREY_B)
            line.move_to(chat_window.get_center() + UP * (start_y - i * 0.5) - chat_window.get_center()[1] * UP)
            # Align left relative to window interior
            line.align_to(chat_window.get_left() + RIGHT * 0.3, LEFT)
            text_lines.add(line)
        # Animate the flow
        # We simulate "packets" traveling and text appearing
        for i in range(len(text_lines)):
            # Create a small packet
            packet = Dot(color=GOLD).move_to(optimized_model.get_right())
            # Animate packet travel + text appearance simultaneously
            # This needs to be fast to represent speed
            target_point = text_lines[i].get_left()
            self.play(
                packet.animate.move_to(chat_window.get_left()),
                run_time=0.2,
                rate_func=linear
            )
            self.remove(packet)
            # Text line "types" out
            self.play(
                Create(text_lines[i]),
                run_time=0.3,
                rate_func=linear
            )
        # Final pause to fill time
        final_check = MathTex(r"\checkmark \text{ Fast Inference}", color=GREEN).next_to(chat_window, DOWN)
        self.play(FadeIn(final_check), run_time=1)
        self.wait(3)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 25.988
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
