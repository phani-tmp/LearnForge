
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
        # Visual Plan:
        # 1. Setup: Split screen. Left: Stylized Doctor. Right: Dashboard/Tablet interface.
        # 2. Action: Simulating data flow on the tablet, then a RED ALERT pops up ("SEPSIS RISK").
        # 3. Transition: Clear screen, draw a Timeline.
        # 4. Timeline Animation: 
        #    - Show a timeline arrow (Time).
        #    - Mark a "Complication" event in the future (Red).
        #    - Show "Intervention" occurring late (Reactive).
        #    - Animate "Intervention" sliding to the left (Earlier/Proactive).
        #    - As Intervention moves earlier, the "Complication" marker fades/turns safe.
        # Duration: ~14.5 seconds
        # 1. Define Stylized Doctor Icon
        doctor_head = Circle(radius=0.4, color=WHITE, fill_color=WHITE, fill_opacity=1)
        doctor_head.shift(UP * 0.5)
        doctor_shoulders = Sector(
            outer_radius=1.0, 
            angle=PI, 
            start_angle=PI, 
            color=BLUE, 
            fill_opacity=1
        )
        doctor_shoulders.shift(DOWN * 0.3)
        doctor_group = VGroup(doctor_shoulders, doctor_head)
        doctor_group.to_edge(LEFT, buff=2)
        # 2. Define Dashboard/Tablet
        tablet_border = RoundedRectangle(corner_radius=0.2, height=4, width=5, color=GREY)
        tablet_screen = Rectangle(height=3.6, width=4.6, color=BLACK, fill_opacity=1)
        tablet_group = VGroup(tablet_border, tablet_screen)
        tablet_group.to_edge(RIGHT, buff=2)
        # Dashboard Content (Abstract Data Lines)
        data_lines = VGroup()
        for i in range(5):
            line = Line(start=LEFT*1.8, end=RIGHT*1.8, color=GREEN_C, stroke_width=4)
            line.move_to(tablet_group.get_center() + UP*(1 - i*0.4))
            data_lines.add(line)
        # Alert Popup
        alert_box = RoundedRectangle(corner_radius=0.1, height=1.5, width=3.5, color=RED, fill_color=BLACK, fill_opacity=0.9)
        alert_text = Text("ALERT:\nHIGH RISK", font_size=36, color=RED)
        alert_group = VGroup(alert_box, alert_text)
        alert_group.move_to(tablet_group.get_center())
        # 3. Define Timeline Elements
        timeline_arrow = Arrow(start=LEFT*6, end=RIGHT*6, color=GREY, stroke_width=4)
        timeline_label = Text("Time", font_size=24, color=GREY).next_to(timeline_arrow, DOWN)
        # Events
        # Complication (The bad outcome)
        complication_pos = RIGHT * 4
        complication_dot = Dot(point=complication_pos, color=RED, radius=0.15)
        complication_text = Text("Complication", font_size=24, color=RED).next_to(complication_dot, UP)
        complication_group = VGroup(complication_dot, complication_text)
        # Intervention (The action)
        intervention_pos_start = RIGHT * 2.5 # Late/Reactive
        intervention_pos_end = LEFT * 2      # Early/Proactive
        intervention_dot = Dot(color=YELLOW, radius=0.15)
        intervention_label = Text("Intervention", font_size=24, color=YELLOW)
        intervention_arrow_indicator = Arrow(start=UP*0.5, end=ORIGIN, color=YELLOW, buff=0)
        intervention_marker = VGroup(intervention_label, intervention_arrow_indicator).arrange(DOWN, buff=0.1)
        intervention_marker.next_to(intervention_dot, UP)
        intervention_group = VGroup(intervention_dot, intervention_marker)
        intervention_group.move_to(intervention_pos_start)
        # Labels for Workflow Type
        reactive_text = Text("Reactive Workflow", font_size=32, color=RED_B).to_edge(UP)
        proactive_text = Text("Proactive Workflow", font_size=32, color=GREEN).to_edge(UP)
        # ANIMATION SEQUENCE
        # Part 1: Doctor and Dashboard (0s - 5s)
        self.play(
            FadeIn(doctor_group, shift=RIGHT),
            Create(tablet_group),
            run_time=1.5
        )
        self.play(Create(data_lines), run_time=1.5)
        self.wait(0.5)
        # Trigger Alert
        self.play(
            FadeIn(alert_group, scale=0.5),
            data_lines.animate.set_color(GREY), # Dim background data
            run_time=0.5
        )
        self.play(Indicate(alert_group, color=RED), run_time=1.0)
        # Part 2: Transition to Timeline (5s - 7s)
        # Clear previous scene
        self.play(
            FadeOut(doctor_group),
            FadeOut(tablet_group),
            FadeOut(data_lines),
            FadeOut(alert_group),
            run_time=1.0
        )
        # Setup Timeline
        self.play(
            Create(timeline_arrow),
            Write(timeline_label),
            FadeIn(complication_group, shift=UP),
            FadeIn(intervention_group, shift=DOWN),
            Write(reactive_text),
            run_time=1.5
        )
        # Part 3: Shift from Reactive to Proactive (7s - 12s)
        # Move intervention earlier
        self.wait(0.5)
        # Animate the shift
        self.play(
            intervention_group.animate.move_to(intervention_pos_end + UP * 0.65), # Adjust Y for text alignment if needed, keeping dot on line
            ReplacementTransform(reactive_text, proactive_text),
            run_time=3.0
        )
        # Correct vertical position of dot after move (since group center moved)
        # Easier way: Update the dot's position relative to the line manually if needed, 
        # but moving the whole group horizontally is the goal. 
        # Let's ensure the dot stays on the line y=0.
        intervention_group.generate_target()
        intervention_group.target.move_to(intervention_pos_end)
        # Ensure the dot component of the group aligns with y=0
        shift_y = -intervention_group.target[0].get_center()[1]
        intervention_group.target.shift(UP * shift_y)
        # Re-run the move with precision
        self.play(
            MoveToTarget(intervention_group),
            run_time=0.5 # Quick adjustment
        )
        # Part 4: Outcome (12s - 14.5s)
        # Since intervention is early, complication is prevented
        safe_text = Text("Prevented", font_size=24, color=GREEN).move_to(complication_text)
        safe_dot = Dot(point=complication_pos, color=GREEN, radius=0.15)
        self.play(
            Transform(complication_text, safe_text),
            Transform(complication_dot, safe_dot),
            Flash(intervention_dot, color=YELLOW),
            run_time=1.5
        )
        self.wait(1.0)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 14.54
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
