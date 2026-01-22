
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
        # --- Assets Setup ---
        # 1. Timeline Visualization
        # Represents the flow of time from Past (Left) to Today (Right)
        timeline_line = Line(start=LEFT * 6, end=RIGHT * 5, color=WHITE)
        timeline_arrow = Arrow(start=RIGHT * 4.8, end=RIGHT * 5, color=WHITE, buff=0)
        # Tick marks for timeline
        tick_marks = VGroup()
        for i in range(-5, 6):
            tick = Line(start=UP*0.1, end=DOWN*0.1, color=WHITE).move_to(RIGHT * i * 0.8 + DOWN * 2.5)
            tick_marks.add(tick)
        timeline_line.move_to(tick_marks.get_center())
        timeline_arrow.next_to(timeline_line, RIGHT, buff=0)
        timeline_group = VGroup(timeline_line, timeline_arrow, tick_marks)
        # FIX: Use specific mobjects (arrow/line) for positioning instead of VGroup.get_end()
        # VGroups do not have points directly, which caused the "Mobject with no points" error.
        today_lbl = Text("Today", font_size=20, color=WHITE).next_to(timeline_arrow, UP)
        past_lbl = Text("Past Archives", font_size=20, color=WHITE).next_to(timeline_line.get_start(), UP)
        # 2. Historical Data Icon (Server Rack / File Cabinet)
        # Stylized geometric representation of data storage
        rack_body = Rectangle(width=1.5, height=2.2, color=BLUE, fill_opacity=0.5, fill_color=BLUE)
        rack_details = VGroup()
        for i in range(6):
            # Lights and slots on the server rack
            row = VGroup(
                Circle(radius=0.04, color=GREEN, fill_opacity=1),
                Circle(radius=0.04, color=GREEN, fill_opacity=1),
                Line(start=LEFT*0.3, end=RIGHT*0.3, color=BLUE, stroke_width=2)
            ).arrange(RIGHT, buff=0.1)
            rack_details.add(row)
        rack_details.arrange(DOWN, buff=0.25).move_to(rack_body.get_center())
        historical_data_icon = VGroup(rack_body, rack_details).move_to(LEFT * 3.5 + UP * 0.5)
        historical_lbl = Text("Historical Records", font_size=20, color=BLUE).next_to(historical_data_icon, UP)
        # 3. AI Model Icon (Neural Network Graph)
        ai_box = Rectangle(width=2, height=1.8, color=GREEN, fill_opacity=0.2)
        # Create nodes manually for grid safety
        node_rows = VGroup()
        for r in range(2):
            row_nodes = VGroup(*[Dot(radius=0.08, color=GREEN) for _ in range(3)]).arrange(RIGHT, buff=0.6)
            node_rows.add(row_nodes)
        node_rows.arrange(DOWN, buff=0.6).move_to(ai_box.get_center())
        # Create edges
        edges = VGroup()
        flat_nodes = [n for row in node_rows for n in row]
        # Connect some random nodes to look like a network
        connections = [(0,1), (1,2), (3,4), (4,5), (0,3), (1,4), (2,5), (0,4), (1,5)]
        for start_idx, end_idx in connections:
            line = Line(
                flat_nodes[start_idx].get_center(),
                flat_nodes[end_idx].get_center(),
                color=GREEN,
                stroke_width=1
            )
            edges.add(line)
        ai_icon = VGroup(ai_box, edges, node_rows).move_to(RIGHT * 2.5 + UP * 0.5)
        ai_lbl = Text("AI Model", font_size=24, color=GREEN).next_to(ai_icon, UP)
        # 4. Retrospective Indicator (Arrow looking back)
        retro_arrow = Arrow(
            start=ai_icon.get_left(),
            end=historical_data_icon.get_right(),
            color=YELLOW,
            buff=0.2,
            stroke_width=5,
            max_tip_length_to_length_ratio=0.1
        )
        retro_text = Text("Retrospective Data", font_size=20, color=YELLOW).next_to(retro_arrow, UP)
        # 5. Live Trial Contrast
        live_lbl = Text("Live Clinical Trial", font_size=20, color=WHITE)
        live_cross = VGroup(
            Line(start=DL, end=UR, color=RED).scale(0.3),
            Line(start=UL, end=DR, color=RED).scale(0.3)
        )
        live_group = VGroup(live_lbl, live_cross).arrange(RIGHT, buff=0.2).next_to(ai_icon, DOWN, buff=1.2)
        # --- Animation Sequence (approx 11.4s) ---
        # 0s - 3s: "The primary limitation is the use of retrospective data."
        # Action: Draw timeline, Show AI, Look Back to History
        self.play(Create(timeline_group), Write(today_lbl), run_time=1.5)
        self.play(
            FadeIn(ai_icon, shift=UP),
            Write(ai_lbl),
            run_time=0.5
        )
        self.play(
            Write(past_lbl),
            FadeIn(historical_data_icon, shift=RIGHT),
            Write(historical_lbl),
            GrowArrow(retro_arrow),
            Write(retro_text),
            run_time=1.5
        )
        # 3s - 7s: "This means the AI was trained on historical medical records..."
        # Action: Data packets flowing from History to AI
        data_packets = VGroup(*[
            Rectangle(width=0.15, height=0.2, color=WHITE, fill_opacity=0.8)
            for _ in range(5)
        ])
        # Animate packets moving
        self.play(
            LaggedStart(*[
                Succession(
                    FadeIn(p.move_to(historical_data_icon.get_right()), run_time=0.1),
                    p.animate.move_to(ai_icon.get_left()).set_opacity(0),
                    run_time=1.5
                )
                for p in data_packets
            ], lag_ratio=0.3),
            run_time=3.5
        )
        # 7s - 11.4s: "...rather than data collected during a live, controlled clinical trial."
        # Action: Show the 'Live Trial' option and cross it out
        self.play(
            FadeIn(live_lbl),
            run_time=1
        )
        self.play(
            Create(live_cross),
            live_lbl.animate.set_opacity(0.5), # Dim the text
            run_time=0.5
        )
        # Final emphasis on the retrospective link
        self.play(
            Indicate(retro_text, color=YELLOW, scale_factor=1.1),
            Indicate(historical_data_icon, color=BLUE),
            run_time=2
        )
        self.wait(0.5)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 11.396
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
