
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
        # Scene: The $200K Strategic Proposal - Part 2
        # Duration: ~22 seconds
        # Style: Geometric, clean, "3Blue1Brown" aesthetic
        # Constraints: No LaTeX, use Text with Unicode, inner logic only.
        def create_icon_team():
            # Geometric representation of a person/team
            head = Circle(radius=0.3, color=BLUE, fill_opacity=1)
            body = Arc(radius=0.5, start_angle=PI, angle=-PI, color=BLUE, stroke_width=4)
            body.next_to(head, DOWN, buff=0.1)
            # 3 silhouettes to look like a team
            p1 = VGroup(head, body)
            p2 = p1.copy().scale(0.8).shift(LEFT * 0.6 + DOWN * 0.2).set_color(TEAL)
            p3 = p1.copy().scale(0.8).shift(RIGHT * 0.6 + DOWN * 0.2).set_color(TEAL)
            return VGroup(p2, p3, p1)
        def create_icon_server():
            # Geometric server rack
            rack = Rectangle(height=1.5, width=1, color=GREY, stroke_width=4)
            lights = VGroup()
            for i in range(3):
                row = VGroup(*[Circle(radius=0.05, color=GREEN, fill_opacity=1) for _ in range(3)])
                row.arrange(RIGHT, buff=0.1)
                lights.add(row)
            lights.arrange(DOWN, buff=0.3)
            lights.move_to(rack.get_center())
            return VGroup(rack, lights)
        def create_icon_school():
            # Geometric school building
            base = Rectangle(height=1.0, width=1.5, color=WHITE, stroke_width=3)
            roof = Polygon(base.get_corner(UL), base.get_corner(UR), base.get_top() + UP*0.6, color=WHITE, stroke_width=3)
            door = Rectangle(height=0.4, width=0.3, color=WHITE).move_to(base.get_bottom() + UP*0.2)
            clock = Circle(radius=0.15, color=WHITE).move_to(roof.get_center() + DOWN*0.1)
            return VGroup(base, roof, door, clock)
        # SECTION 1: BURN RATE & ALLOCATION (0s - 7s)
        # Narration: "Where does the money go? It funds a lean eleven-thousand-dollar monthly burn..."
        # Create Calendar Graphic
        calendar_frame = Rectangle(height=2.5, width=3, color=WHITE)
        header = Line(calendar_frame.get_corner(UL) + DOWN*0.5, calendar_frame.get_corner(UR) + DOWN*0.5)
        grid_lines = VGroup()
        for i in range(1, 4):
            # Vertical lines
            grid_lines.add(Line(
                calendar_frame.get_corner(UL) + RIGHT*(i*0.75) + DOWN*0.5,
                calendar_frame.get_corner(DL) + RIGHT*(i*0.75)
            ))
            # Horizontal lines
            grid_lines.add(Line(
                calendar_frame.get_left() + DOWN*(0.5 + i*0.5),
                calendar_frame.get_right() + DOWN*(0.5 + i*0.5)
            ))
        calendar = VGroup(calendar_frame, header, grid_lines).set_color(GREY_B)
        calendar.move_to(ORIGIN)
        self.play(FadeIn(calendar), run_time=1)
        # Burn Rate Text
        burn_text = Text("$11K / mo", font_size=48, color=RED)
        burn_label = Text("Burn Rate", font_size=24, color=GREY).next_to(burn_text, DOWN)
        burn_group = VGroup(burn_text, burn_label).move_to(calendar.get_center())
        # Animate Text appearing
        self.play(Write(burn_group), run_time=1.5)
        # Move Calendar to Left to make room
        calendar_group = VGroup(calendar, burn_group)
        self.play(
            calendar_group.animate.scale(0.6).to_corner(UL),
            run_time=1.5
        )
        # Show Icons (Team & Server)
        # Narration: "...to hire a full-stack AI engineer and launch the product."
        icon_team = create_icon_team().scale(0.8)
        icon_server = create_icon_server().scale(0.8)
        icon_team.next_to(calendar_group, DOWN, buff=1.0).align_to(calendar_group, LEFT)
        icon_server.next_to(icon_team, RIGHT, buff=1.5)
        label_team = Text("Full-Stack AI", font_size=20, color=BLUE).next_to(icon_team, DOWN)
        label_server = Text("Product Infra", font_size=20, color=GREEN).next_to(icon_server, DOWN)
        self.play(
            FadeIn(icon_team, shift=UP),
            Write(label_team),
            run_time=1
        )
        self.play(
            FadeIn(icon_server, shift=UP),
            Write(label_server),
            run_time=1
        )
        # SECTION 2: THE FLOWCHART (7s - 14s)
        # Narration: "The plan is to move immediately from MVP to live pilots..."
        # Clear left side slightly to focus on flow
        self.play(
            calendar_group.animate.set_opacity(0.3),
            icon_team.animate.set_opacity(0.3),
            label_team.animate.set_opacity(0.3),
            icon_server.animate.set_opacity(0.3),
            label_server.animate.set_opacity(0.3),
            run_time=1
        )
        # Flow Chart Elements
        flow_start = ORIGIN + LEFT * 2
        node_mvp = Text("MVP", font_size=36, color=YELLOW).move_to(flow_start)
        node_live = Text("Live Product", font_size=36, color=BLUE).next_to(node_mvp, RIGHT, buff=2.5)
        node_rev = Text("Revenue", font_size=36, color=GREEN).next_to(node_live, RIGHT, buff=2.5)
        arrow_1 = Arrow(start=node_mvp.get_right(), end=node_live.get_left(), buff=0.2, color=GREY)
        arrow_2 = Arrow(start=node_live.get_right(), end=node_rev.get_left(), buff=0.2, color=GREY)
        # Animate Flow
        self.play(Write(node_mvp), run_time=1)
        self.play(GrowArrow(arrow_1), run_time=0.5)
        self.play(Write(node_live), run_time=1)
        # School Icon appearing above Live Product
        # Narration: "...with schools and colleges."
        icon_school = create_icon_school().scale(0.6).set_color(TEAL)
        icon_school.next_to(node_live, UP, buff=0.5)
        label_pilots = Text("Active Pilots", font_size=20, color=TEAL).next_to(icon_school, UP, buff=0.1)
        self.play(
            FadeIn(icon_school, scale=0.5),
            Write(label_pilots),
            run_time=1.5
        )
        # Complete flow to Revenue
        self.play(GrowArrow(arrow_2), run_time=0.5)
        self.play(Write(node_rev), run_time=1)
        # SECTION 3: FINANCIAL HEALTH (14s - 22s)
        # Narration: "With zero debt and a clean cap table..."
        # Stamp Graphic
        stamp_box = Rectangle(height=1.5, width=4.5, color=YELLOW, stroke_width=6)
        stamp_text_1 = Text("CLEAN CAP TABLE", font_size=32, color=YELLOW).move_to(stamp_box.get_center() + UP*0.25)
        stamp_text_2 = Text("NO DEBT", font_size=32, color=YELLOW).move_to(stamp_box.get_center() + DOWN*0.25)
        stamp_group = VGroup(stamp_box, stamp_text_1, stamp_text_2)
        stamp_group.rotate(15 * DEGREES).move_to(DOWN * 2.5)
        # Stamp Animation (Scale huge to normal + FadeIn)
        self.play(
            FadeIn(stamp_group),
            stamp_group.animate.scale(1.0).set_opacity(1), # Assumes start scale is implicitly handled by FadeIn or we do manual scaling
            rate_func=rush_into,
            run_time=0.5
        )
        # Add a "thud" shake effect by wiggling slightly
        self.play(stamp_group.animate.rotate(-5*DEGREES), run_time=0.1)
        self.play(stamp_group.animate.rotate(5*DEGREES), run_time=0.1)
        # Narration: "...focus is entirely on converting code into paying customers..."
        # Highlight Revenue
        revenue_box = SurroundingRectangle(node_rev, color=GREEN, buff=0.2)
        self.play(
            Create(revenue_box),
            node_rev.animate.scale(1.2),
            run_time=1.5
        )
        # Final Clean visual
        # Group everything relevant
        final_group = VGroup(node_mvp, arrow_1, node_live, arrow_2, node_rev, revenue_box, icon_school, label_pilots, stamp_group)
        self.play(
            final_group.animate.shift(UP * 0.5),
            run_time=1.5
        )
        self.wait(2)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 21.932
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
