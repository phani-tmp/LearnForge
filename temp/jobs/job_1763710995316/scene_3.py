
from manim import *
import numpy as np

class MyScene(Scene):
    def construct(self):
        # Header setup
        header = Text("Students will predict the dire", font_size=24, color=GRAY_C)
        header.to_corner(UL, buff=0.5)
        self.add(header)
        
        # Main Content
        # Setup Title and Legend
        title = Text("Predicting Motion from Reaction Forces", color=WHITE).scale(0.8).to_edge(UP)
        legend_act = Text("Action Force", color=RED).scale(0.5).to_edge(DOWN).shift(LEFT*3)
        legend_react = Text("Motion / Reaction", color=GREEN).scale(0.5).to_edge(DOWN).shift(RIGHT*3)
        self.play(Write(title), FadeIn(legend_act, legend_react), run_time=1)
        # 1. Vacuum Environment (Left)
        label_vac = Text("Vacuum", color=BLUE).scale(0.6).move_to(LEFT*4 + UP)
        obj_vac = Square(color=BLUE, fill_opacity=0.5).scale(0.5).next_to(label_vac, DOWN, buff=0.5)
        # Action: Eject mass Left -> Force Left
        arrow_act_vac = Arrow(start=obj_vac.get_center(), end=obj_vac.get_center() + LEFT*1.5, color=RED, buff=0)
        # Reaction: Ship moves Right
        arrow_res_vac = Arrow(start=obj_vac.get_center(), end=obj_vac.get_center() + RIGHT*1.5, color=GREEN, buff=0)
        # 2. Air Environment (Center)
        label_air = Text("Air", color=YELLOW).scale(0.6).move_to(UP)
        obj_air = Rectangle(width=1.2, height=0.8, color=YELLOW, fill_opacity=0.5).next_to(label_air, DOWN, buff=0.5)
        # Action: Push air Down
        arrow_act_air = Arrow(start=obj_air.get_center(), end=obj_air.get_center() + DOWN*1.5, color=RED, buff=0)
        # Reaction: Lift Up
        arrow_res_air = Arrow(start=obj_air.get_center(), end=obj_air.get_center() + UP*1.5, color=GREEN, buff=0)
        # 3. Ground Environment (Right)
        label_gnd = Text("Ground", color=WHITE).scale(0.6).move_to(RIGHT*4 + UP)
        ground_line = Line(RIGHT*2, RIGHT*6, color=WHITE).shift(DOWN*0.5)
        obj_gnd = Circle(color=WHITE, fill_opacity=0.5).scale(0.4).next_to(ground_line, UP, buff=0).set_x(4)
        # Action: Push ground Left (Friction)
        arrow_act_gnd = Arrow(start=obj_gnd.get_bottom(), end=obj_gnd.get_bottom() + LEFT*1, color=RED, buff=0)
        # Reaction: Move Forward (Right)
        arrow_res_gnd = Arrow(start=obj_gnd.get_center(), end=obj_gnd.get_center() + RIGHT*1.5, color=GREEN, buff=0)
        # Animation Sequence
        # Step 1: Show Environments
        self.play(
            FadeIn(label_vac, obj_vac),
            FadeIn(label_air, obj_air),
            FadeIn(label_gnd, ground_line, obj_gnd),
            run_time=1.5
        )
        # Step 2: Show Action Forces (Red)
        self.play(
            Create(arrow_act_vac),
            Create(arrow_act_air),
            Create(arrow_act_gnd),
            run_time=1.0
        )
        # Step 3: Predict/Transform to Motion Vectors (Green)
        self.play(
            ReplacementTransform(arrow_act_vac, arrow_res_vac),
            ReplacementTransform(arrow_act_air, arrow_res_air),
            ReplacementTransform(arrow_act_gnd, arrow_res_gnd),
            run_time=1.0
        )
        # Step 4: Execute Motion
        self.play(
            obj_vac.animate.shift(RIGHT*2),
            obj_air.animate.shift(UP*2),
            obj_gnd.animate.shift(RIGHT*2),
            FadeOut(arrow_res_vac, arrow_res_air, arrow_res_gnd),
            run_time=2.0
        )
        
        # Transition
        self.wait(1)
        self.play(
            *[FadeOut(mob) for mob in self.mobjects if mob != header]
        )
