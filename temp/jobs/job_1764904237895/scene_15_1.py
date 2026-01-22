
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
        # 1. SETUP BACKGROUND
        # Create a faint medical data grid
        grid = NumberPlane(
            x_range=[-8, 8, 1],
            y_range=[-5, 5, 1],
            background_line_style={
                "stroke_color": BLUE_E,
                "stroke_width": 1,
                "stroke_opacity": 0.2
            }
        ).set_z_index(-3)
        # Create a network of background data points
        network_group = VGroup()
        points_list = []
        # Generate random points avoiding the center
        for _ in range(25):
            x_val = random.uniform(-6.8, 6.8)
            y_val = random.uniform(-3.8, 3.8)
            # Keep center area clear for main nodes
            if abs(x_val) < 2.5 and abs(y_val) < 2:
                continue
            p = Dot(point=[x_val, y_val, 0], radius=0.04, color=GREY, fill_opacity=0.4)
            points_list.append(p)
            network_group.add(p)
        # Connect nearby points to form a graph structure
        bg_lines = VGroup()
        for i, p1 in enumerate(points_list):
            for j, p2 in enumerate(points_list):
                if i < j:
                    # Calculate distance manually to avoid external dependency issues
                    p1_c = p1.get_center()
                    p2_c = p2.get_center()
                    dist = ((p1_c[0]-p2_c[0])**2 + (p1_c[1]-p2_c[1])**2)**0.5
                    if dist < 2.0:
                        l = Line(p1_c, p2_c, stroke_width=0.5, color=GREY, stroke_opacity=0.15)
                        bg_lines.add(l)
        network_group.add(bg_lines)
        network_group.set_z_index(-2)
        # 2. CENTRAL NODE: Diabetes Risk
        center_pos = ORIGIN
        center_circle = Circle(radius=1.3, color=BLUE, fill_opacity=0.2, stroke_width=4)
        center_text = Text("Diabetes\nRisk", font_size=28, color=WHITE).move_to(center_pos)
        center_node = VGroup(center_circle, center_text)
        # 3. SECONDARY BRANCH NODES
        # Define positions
        pos_wound = 4.5 * LEFT + 2 * UP     # Top Left
        pos_age = 2.5 * DOWN                # Bottom
        pos_specialty = 4.5 * RIGHT + 2 * UP # Top Right
        # Create Node: Wound Class
        wound_circle = Circle(radius=1.0, color=TEAL, fill_opacity=0.15, stroke_width=3).move_to(pos_wound)
        wound_text = Text("Wound\nClass", font_size=22, color=TEAL).move_to(pos_wound)
        wound_node = VGroup(wound_circle, wound_text)
        # Create Node: Age
        age_circle = Circle(radius=1.0, color=GREEN, fill_opacity=0.15, stroke_width=3).move_to(pos_age)
        age_text = Text("Age", font_size=22, color=GREEN).move_to(pos_age)
        age_node = VGroup(age_circle, age_text)
        # Create Node: Specialty
        spec_circle = Circle(radius=1.0, color=YELLOW, fill_opacity=0.15, stroke_width=3).move_to(pos_specialty)
        spec_text = Text("Specialty", font_size=22, color=YELLOW).move_to(pos_specialty)
        spec_node = VGroup(spec_circle, spec_text)
        # 4. CONNECTIONS
        # Create lines connecting center to outer nodes
        # Using point_at_angle to connect to the edge of the circles nicely
        line_w = Line(
            start=center_circle.point_at_angle(150 * DEGREES), 
            end=wound_circle.point_at_angle(-30 * DEGREES), 
            color=TEAL_E, stroke_width=4
        )
        line_a = Line(
            start=center_circle.point_at_angle(270 * DEGREES), 
            end=age_circle.point_at_angle(90 * DEGREES), 
            color=GREEN_E, stroke_width=4
        )
        line_s = Line(
            start=center_circle.point_at_angle(30 * DEGREES), 
            end=spec_circle.point_at_angle(210 * DEGREES), 
            color=YELLOW_E, stroke_width=4
        )
        branches = VGroup(line_w, line_a, line_s)
        # 5. ANIMATION SEQUENCE
        # Phase 1: Context (0s - 2s)
        self.play(
            FadeIn(grid),
            FadeIn(network_group),
            run_time=2
        )
        # Phase 2: Central Node (2s - 4s)
        self.play(
            DrawBorderThenFill(center_circle),
            Write(center_text),
            run_time=2
        )
        # Phase 3: Branches Extending (4s - 7s)
        self.play(
            Create(branches),
            run_time=1.5
        )
        self.play(
            FadeIn(wound_node, shift=0.5 * UP),
            FadeIn(age_node, shift=0.5 * DOWN),
            FadeIn(spec_node, shift=0.5 * UP),
            run_time=1.5
        )
        # Phase 4: Data Analysis Pulse (7s - 16s)
        # Create data packets representing risk factor analysis
        packet_w = Dot(radius=0.1, color=TEAL_A)
        packet_a = Dot(radius=0.1, color=GREEN_A)
        packet_s = Dot(radius=0.1, color=YELLOW_A)
        # Loop the pulse animation 3 times
        for _ in range(3):
            # Reset positions to start of lines (Center -> Outward)
            packet_w.move_to(line_w.get_start())
            packet_a.move_to(line_a.get_start())
            packet_s.move_to(line_s.get_start())
            # Fade in packets
            self.play(
                FadeIn(packet_w), FadeIn(packet_a), FadeIn(packet_s),
                run_time=0.2
            )
            # Move along branches
            self.play(
                MoveAlongPath(packet_w, line_w),
                MoveAlongPath(packet_a, line_a),
                MoveAlongPath(packet_s, line_s),
                run_time=2.0,
                rate_func=linear
            )
            # Fade out packets
            self.play(
                FadeOut(packet_w), FadeOut(packet_a), FadeOut(packet_s),
                run_time=0.2
            )
        # Final hold to match narration duration
        self.wait(1.8)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 16.22
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
