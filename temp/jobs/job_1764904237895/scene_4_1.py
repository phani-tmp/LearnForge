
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
        # Scene: SLO 4: Data Source: Utilizing the NSQIP Database (2014-2020) - Part 1
        # Narration: "The foundation of this study is the American College of Surgeons National Surgical Quality Improvement Program database, widely recognized as ACS-NSQIP."
        database_icon = VGroup()
        # Constructing a stylized database icon (stack of disks)
        for i in range(3):
            disk = VGroup()
            # Cylinder side/body
            body = Rectangle(width=2.0, height=0.5, color=BLUE_C, fill_color=BLUE_D, fill_opacity=1)
            body.set_stroke(width=0)
            # Cylinder top
            top = Ellipse(width=2.0, height=0.6, color=BLUE_B, fill_color=BLUE_C, fill_opacity=1)
            top.move_to(body.get_top())
            # Cylinder bottom (visible for bottom disk, hidden for others usually, but here we stack)
            bottom = Ellipse(width=2.0, height=0.6, color=BLUE_D, fill_color=BLUE_E, fill_opacity=1)
            bottom.move_to(body.get_bottom())
            # Assemble disk (bottom, body, top) so layers look right
            disk.add(bottom, body, top)
            database_icon.add(disk)
        # Arrange the disks vertically to form the database stack
        database_icon.arrange(DOWN, buff=-0.2)
        database_icon.move_to(ORIGIN)
        # Label for the database
        db_label = Text("ACS-NSQIP", font_size=32, weight=BOLD).next_to(database_icon, UP, buff=0.5)
        # Create Hospital Icons (Simple House + Cross)
        hospitals = VGroup()
        # Positions simulating a scattered national network
        hospital_positions = [
            3.5 * LEFT + 1.5 * UP,
            4.0 * RIGHT + 2.0 * UP,
            2.5 * LEFT + 2.5 * DOWN,
            3.0 * RIGHT + 2.0 * DOWN,
            5.0 * LEFT + 0.5 * DOWN,
            5.5 * RIGHT + 0.5 * UP
        ]
        for pos in hospital_positions:
            # Building shape
            building = Square(side_length=0.6, color=GREY_A, fill_color=GREY_D, fill_opacity=1)
            # Red cross
            cross_v = Rectangle(width=0.15, height=0.4, color=RED, fill_color=RED, fill_opacity=1)
            cross_h = Rectangle(width=0.4, height=0.15, color=RED, fill_color=RED, fill_opacity=1)
            cross = VGroup(cross_v, cross_h)
            icon = VGroup(building, cross).move_to(pos)
            hospitals.add(icon)
        # Connections (Lines from DB to Hospitals)
        connections = VGroup()
        for hosp in hospitals:
            # Create a line from the database center to the hospital
            # Use dashed lines or glowing lines to imply data transfer
            line = Line(start=database_icon.get_center(), end=hosp.get_center(), color=YELLOW_D, stroke_width=2)
            connections.add(line)
        # Make lines appear to come from behind the database
        connections.set_z_index(-1)
        # Text Overlay
        overlay_text = Text("Gold Standard Surgical Data", font_size=42, color=YELLOW).to_edge(DOWN, buff=1.0)
        # ANIMATION SEQUENCE (Total ~10.8s)
        # 1. Introduce the Database (Foundation)
        # Narration: "The foundation of this study is..."
        self.play(
            FadeIn(database_icon, shift=UP),
            run_time=1.5
        )
        # 2. Label the Database
        # Narration: "...the American College of Surgeons..."
        self.play(
            Write(db_label),
            run_time=1.5
        )
        # 3. Show the Network (Hospitals)
        # Narration: "...National Surgical Quality Improvement Program database..."
        self.play(
            LaggedStart(*[FadeIn(h, scale=0.5) for h in hospitals], lag_ratio=0.1),
            run_time=2.0
        )
        # 4. Connect the Network and Show Value
        # Narration: "...widely recognized as ACS-NSQIP."
        self.play(
            Create(connections, lag_ratio=0.1),
            run_time=2.0
        )
        # 5. Text Overlay & Hold
        # Emphasize "Gold Standard"
        self.play(
            Write(overlay_text),
            database_icon.animate.set_color(BLUE_B), # Highlight DB
            run_time=1.5
        )
        # Hold for remaining time to match ~10.8s
        self.wait(2.3)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 10.796
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
