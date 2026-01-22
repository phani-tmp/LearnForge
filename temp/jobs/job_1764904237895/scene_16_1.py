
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
try:
    from manim_chemistry import *
except ImportError:
    pass

class MyScene(MovingCameraScene):
    def construct(self):
        # NO HEADER - Handled by UI
        
        # Main Content
        # Create the split screen divider
        divider = Line(UP * 3.5, DOWN * 3.5, color=GREY).set_stroke(width=2)
        # --- LEFT SIDE: COMPLEXITY (CODE & DATA) ---
        # Background matrix of numbers (representing raw data)
        matrix_group = VGroup()
        for i in range(6):
            row_text = " ".join([f"{x/10:.1f}" for x in range(i, i+5)])
            row = Text(row_text, font_size=20, color=GREY_D, font="Monospace")
            matrix_group.add(row)
        matrix_group.arrange(DOWN, buff=0.3).move_to(LEFT * 3.5)
        # Python Code overlay
        code_lines = VGroup(
            Text("def run_model(data):", font_size=20, color=BLUE),
            Text("  rf = RandomForest()", font_size=20, color=GREEN),
            Text("  feats = encode(data)", font_size=20, color=WHITE),
            Text("  risk = rf.predict(feats)", font_size=20, color=WHITE),
            Text("  return risk", font_size=20, color=RED)
        ).arrange(DOWN, aligned_edge=LEFT).move_to(LEFT * 3.5).set_z_index(2)
        # Background box for code to make it pop against the matrix
        code_bg = BackgroundRectangle(code_lines, color=BLACK, fill_opacity=0.8, buff=0.2)
        # Grouping left side
        left_side = VGroup(matrix_group, code_bg, code_lines)
        # --- RIGHT SIDE: SIMPLICITY (USER INTERFACE) ---
        # Browser Window Frame
        ui_frame = RoundedRectangle(corner_radius=0.2, height=5, width=5.5, color=WHITE).move_to(RIGHT * 3.5)
        ui_header_bar = Rectangle(height=0.8, width=5.5, color=BLUE_E, fill_opacity=1).align_to(ui_frame, UP)
        ui_title = Text("DiabCompSepsAI", font_size=24, color=WHITE).move_to(ui_header_bar)
        # UI Inputs (Visual abstraction of sliders/fields)
        input_labels = VGroup(
            Text("Glucose Level:", font_size=18, color=GREY_A),
            Text("Blood Pressure:", font_size=18, color=GREY_A),
            Text("Age:", font_size=18, color=GREY_A)
        ).arrange(DOWN, buff=0.8, aligned_edge=LEFT).move_to(RIGHT * 2.0 + DOWN * 0.5)
        # Sliders (Lines with dots)
        sliders = VGroup()
        for i in range(3):
            line = Line(LEFT, RIGHT, color=GREY, stroke_width=2).scale(1.5)
            dot = Dot(color=BLUE).move_to(line.get_center() + RIGHT * 0.5) # Random position
            slider = VGroup(line, dot)
            sliders.add(slider)
        sliders.arrange(DOWN, buff=0.9).next_to(input_labels, RIGHT, buff=0.5)
        # Predict Button
        predict_btn = RoundedRectangle(corner_radius=0.1, height=0.6, width=2, color=GREEN, fill_opacity=1)
        btn_text = Text("Analyze Risk", font_size=18, color=WHITE).move_to(predict_btn)
        button_group = VGroup(predict_btn, btn_text).move_to(RIGHT * 3.5 + DOWN * 2)
        # Grouping right side elements
        ui_contents = VGroup(ui_header_bar, ui_title, input_labels, sliders, button_group)
        # --- CENTER: THE BRIDGE ---
        arrow = Arrow(LEFT * 0.5, RIGHT * 0.5, color=YELLOW, stroke_width=6)
        bridge_label = Text("Streamlit Bridge", font_size=16, color=YELLOW).next_to(arrow, UP)
        # --- ANIMATION SEQUENCE (Total ~18s) ---
        # 1. Setup Scene (Fade in divider and background matrix) - 2s
        self.play(Create(divider), FadeIn(matrix_group), run_time=2)
        # 2. Show Code Logic (The "Under the Hood") - 3s
        self.play(FadeIn(code_bg), Write(code_lines), run_time=3)
        # 3. Create the UI Frame (The "Canvas") - 2s
        self.play(Create(ui_frame), run_time=2)
        # 4. The Transformation/Translation (Arrow) - 3s
        # "Serves as a bridge..."
        self.play(GrowArrow(arrow), Write(bridge_label), run_time=2)
        self.wait(1)
        # 5. Populate UI (The "Result") - 5s
        # "Allowing doctors to interact..."
        self.play(
            FadeIn(ui_header_bar),
            Write(ui_title),
            run_time=1.5
        )
        self.play(
            LaggedStart(
                *[FadeIn(lbl) for lbl in input_labels],
                *[Create(sld) for sld in sliders],
                lag_ratio=0.3
            ),
            run_time=2.5
        )
        self.play(GrowFromCenter(button_group), run_time=1)
        # 6. Final Pause - 3s
        self.wait(3)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 17.948
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
