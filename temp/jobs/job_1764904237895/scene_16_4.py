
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
        # Inner logic for Scene: "SLO 16: The User Interface: Implementing the Streamlit Application - Part 4"
        # 1. Setup UI Card Components
        # Main background card mimicking a Streamlit container
        ui_card = RoundedRectangle(corner_radius=0.2, height=7, width=11, fill_color="#0E1117", fill_opacity=1)
        ui_card.set_stroke(color=GREY_B, width=1)
        # Header/Title Bar
        header_text = Text("Sepsis Prediction Dashboard", font_size=32, color=WHITE)
        header_text.to_edge(UP, buff=1.0)
        header_underline = Line(start=LEFT*4, end=RIGHT*4, color=BLUE).next_to(header_text, DOWN, buff=0.2)
        # 2. Gauge Construction
        # Center of the gauge
        gauge_center = ui_card.get_center() + UP * 0.5
        r_in = 1.8
        r_out = 2.5
        # Sectors: Green (Low), Yellow (Medium), Red (High)
        # Manim angles: 0 is Right, PI is Left.
        # We create sectors counter-clockwise, but position them to form a top-half semi-circle.
        # High Risk (Red): Right side (0 to 60 degrees / 0 to PI/3)
        sector_high = AnnularSector(
            inner_radius=r_in, outer_radius=r_out, angle=PI/3, start_angle=0, color=RED
        ).move_arc_center_to(gauge_center)
        # Medium Risk (Yellow): Top (60 to 120 degrees / PI/3 to 2PI/3)
        sector_med = AnnularSector(
            inner_radius=r_in, outer_radius=r_out, angle=PI/3, start_angle=PI/3, color=YELLOW
        ).move_arc_center_to(gauge_center)
        # Low Risk (Green): Left side (120 to 180 degrees / 2PI/3 to PI)
        sector_low = AnnularSector(
            inner_radius=r_in, outer_radius=r_out, angle=PI/3, start_angle=2*PI/3, color=GREEN
        ).move_arc_center_to(gauge_center)
        gauge_group = VGroup(sector_low, sector_med, sector_high)
        # Gauge Labels
        lbl_safe = Text("Safe", font_size=18, color=GREEN).next_to(sector_low, DL, buff=0.1)
        lbl_danger = Text("Danger", font_size=18, color=RED).next_to(sector_high, DR, buff=0.1)
        # Needle
        # Starts pointing Left (PI) which corresponds to 0% risk
        needle = Line(start=ORIGIN, end=RIGHT*(r_in - 0.2), stroke_width=6, color=WHITE)
        needle.move_to(gauge_center, aligned_edge=LEFT)
        needle.rotate(PI, about_point=gauge_center) # Initial position: pointing to 0% (Left)
        pivot = Dot(point=gauge_center, color=WHITE, radius=0.15)
        # Score Text (Value Tracker for animation)
        score_val = ValueTracker(0)
        # Function to update score text dynamically
        def get_score_text():
            val = int(score_val.get_value())
            # Determine color based on value
            if val < 33:
                col = GREEN
            elif val < 66:
                col = YELLOW
            else:
                col = RED
            return Text(f"{val}%", font_size=64, weight=BOLD, color=col).move_to(gauge_center + DOWN * 1.2)
        # Initial score text object
        score_display = get_score_text()
        # Result and Action Text
        result_text = Text("High Risk: Sepsis", font_size=42, color=RED).next_to(score_display, DOWN, buff=0.4)
        action_box = Rectangle(height=1.2, width=9, color=RED, fill_opacity=0.15).next_to(result_text, DOWN, buff=0.4)
        action_label = Text("Recommended Action: Immediate ICU Consult", font_size=28, color=WHITE).move_to(action_box)
        # -------------------------------------------------------------------------
        # ANIMATION SEQUENCE (Total ~16.94s)
        # -------------------------------------------------------------------------
        # 1. Render Output UI (Approx 2s)
        # "The output is rendered immediately..."
        self.play(
            FadeIn(ui_card),
            Write(header_text),
            Create(header_underline),
            run_time=1.5
        )
        self.wait(0.5)
        # 2. Display Risk Assessment Gauge (Approx 2s)
        # "...displaying a clear risk assessment..."
        self.play(
            FadeIn(gauge_group),
            FadeIn(lbl_safe),
            FadeIn(lbl_danger),
            FadeIn(pivot),
            Create(needle),
            run_time=1.5
        )
        self.wait(0.5)
        # 3. Visualize Probability Score (Approx 4s)
        # "...visualizing the probability score..."
        # Target is 85%.
        # Angle calculation: 0% is PI, 100% is 0.
        # 85% means we rotate clockwise by 0.85 * PI from the starting PI position.
        target_score = 85
        rotation_angle = -0.85 * PI 
        score_display.add_updater(lambda m: m.become(get_score_text()))
        self.add(score_display)
        self.play(
            Rotate(needle, angle=rotation_angle, about_point=gauge_center),
            score_val.animate.set_value(target_score),
            run_time=3.0,
            rate_func=smooth
        )
        score_display.remove_updater(get_score_text) # Lock final text
        self.wait(1.0)
        # 4. Highlight Risk (Approx 2.5s)
        # "...aids in real-time decision-making..."
        self.play(
            Write(result_text),
            run_time=1.0
        )
        self.play(
            Indicate(sector_high, scale_factor=1.1, color=RED),
            Indicate(result_text, scale_factor=1.05),
            run_time=1.5
        )
        # 5. Recommended Action (Approx 4.5s)
        # "...helping medical teams prioritize high-risk diabetic patients."
        self.play(
            FadeIn(action_box),
            Write(action_label),
            run_time=1.5
        )
        # Hold final state to fill remaining time
        self.wait(2.94)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 16.94
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
