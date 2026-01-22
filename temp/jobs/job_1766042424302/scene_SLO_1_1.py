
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
        
        # Main Content
        # Scene 1: Troubleshooting Centrifuge Imbalance
        # Duration: ~28 seconds
        # 1. SETUP & ROTOR CREATION
        # -----------------------------------------
        # Main Rotor Body
        rotor_radius = 2.8
        rotor_body = Circle(radius=rotor_radius, color=GREY_C, fill_opacity=1).set_fill(GREY_E)
        center_hub = Circle(radius=0.4, color=WHITE, fill_opacity=1).set_fill(GREY_B)
        rotor_group = VGroup(rotor_body, center_hub)
        # Create 24 Slots
        slots = VGroup()
        slot_radius = 0.2
        # 24 slots, 360 degrees / 24 = 15 degrees per slot
        # Start at 90 degrees (UP) to mimic a clock/standard lab view
        for i in range(24):
            angle = (90 - i * 15) * DEGREES
            x = (rotor_radius - 0.5) * np.cos(angle)
            y = (rotor_radius - 0.5) * np.sin(angle)
            slot = Circle(radius=slot_radius, color=WHITE, stroke_width=2)
            slot.move_to([x, y, 0])
            slots.add(slot)
        rotor_full = VGroup(rotor_group, slots).shift(DOWN * 0.5)
        # 2. INITIAL STATE: IMBALANCE (Err 01)
        # -----------------------------------------
        # Create 3 Tubes at random indices (e.g., 0, 1, 6) - clearly unbalanced
        tube_indices_bad = [0, 1, 6]
        tubes = VGroup()
        for idx in tube_indices_bad:
            t = Circle(radius=slot_radius - 0.02, color=RED, fill_opacity=1)
            t.move_to(slots[idx].get_center())
            tubes.add(t)
        error_text = Text("Err 01", font="Arial", color=RED).scale(1.2).move_to(center_hub.get_center())
        error_box = Rectangle(width=2.5, height=1.0, color=RED).move_to(error_text)
        error_group = VGroup(error_box, error_text).move_to(ORIGIN).shift(UP * 3)
        # ANIMATION 1: INTRO & ERROR
        self.play(FadeIn(rotor_full), FadeIn(tubes))
        self.play(FadeIn(error_group))
        self.play(
            error_group.animate.scale(1.2),
            tubes.animate.set_color(RED_E),
            run_time=0.5
        )
        self.play(error_group.animate.scale(1/1.2), run_time=0.5)
        self.wait(1)
        # 3. FIXING SYMMETRY
        # -----------------------------------------
        # Target indices for equilateral triangle: 0, 8, 16 (120 degrees apart)
        target_indices = [0, 8, 16]
        target_pos_0 = slots[target_indices[0]].get_center()
        target_pos_1 = slots[target_indices[1]].get_center()
        target_pos_2 = slots[target_indices[2]].get_center()
        symmetry_text = Text("SYMMETRY IS KEY", font="Arial", weight="BOLD", color=GREEN).scale(0.8)
        symmetry_text.move_to(error_group.get_center())
        self.play(
            tubes[0].animate.move_to(target_pos_0),
            tubes[1].animate.move_to(target_pos_1),
            tubes[2].animate.move_to(target_pos_2),
            FadeOut(error_group),
            run_time=1.5
        )
        self.play(
            tubes.animate.set_color(GREEN),
            Write(symmetry_text),
            run_time=1
        )
        self.wait(2)
        # Transition to Side View
        self.play(
            FadeOut(rotor_full),
            FadeOut(tubes),
            FadeOut(symmetry_text),
            run_time=1
        )
        # 4. MATCH THE MASS (SIDE VIEW)
        # -----------------------------------------
        # Draw Test Tubes
        tube_height = 3.0
        tube_width = 0.8
        tube_color = WHITE
        def create_test_tube():
            # U-shape using lines and arc
            left = Line(UP * tube_height/2, DOWN * (tube_height/2 - tube_width/2))
            right = Line(UP * tube_height/2, DOWN * (tube_height/2 - tube_width/2)).shift(RIGHT * tube_width)
            bottom = Arc(radius=tube_width/2, start_angle=PI, angle=PI).shift(DOWN * (tube_height/2 - tube_width/2) + RIGHT * tube_width/2)
            return VGroup(left, right, bottom).set_stroke(color=tube_color, width=4)
        tube_left = create_test_tube().shift(LEFT * 2)
        tube_right = create_test_tube().shift(RIGHT * 2)
        # Liquids
        # Left is Full, Right is Half
        liquid_level_full = 1.5
        liquid_level_half = 0.5
        liquid_l = Rectangle(width=tube_width, height=liquid_level_full, color=BLUE, fill_opacity=0.6, stroke_width=0)
        liquid_l.move_to(tube_left.get_bottom() + UP * (liquid_level_full/2 + 0.05), coor_mask=[1, 1, 0])
        # Align X manually to be safe
        liquid_l.set_x(tube_left.get_center()[0])
        # Rounded bottom for liquid logic is complex, approximating with rectangle for schematic view
        # or masking. For simplicity in 2D schematic, rectangle inside the U-shape is acceptable.
        liquid_r = Rectangle(width=tube_width, height=liquid_level_half, color=BLUE, fill_opacity=0.6, stroke_width=0)
        liquid_r.move_to(tube_right.get_bottom() + UP * (liquid_level_half/2 + 0.05), coor_mask=[1, 1, 0])
        liquid_r.set_x(tube_right.get_center()[0])
        side_view_group = VGroup(tube_left, tube_right, liquid_l, liquid_r)
        # Red X
        red_x = VGroup(
            Line(UL, DR), Line(UR, DL)
        ).set_color(RED).scale(1.5).move_to(ORIGIN)
        self.play(Create(tube_left), Create(tube_right))
        self.play(FadeIn(liquid_l), FadeIn(liquid_r))
        self.play(Create(red_x))
        self.wait(1)
        # Correcting the Mass
        mass_text = Text("MATCH THE MASS", font="Arial", weight="BOLD", color=YELLOW).to_edge(UP)
        # Target liquid for right tube
        liquid_r_target = Rectangle(width=tube_width, height=liquid_level_full, color=BLUE, fill_opacity=0.6, stroke_width=0)
        liquid_r_target.move_to(tube_right.get_bottom() + UP * (liquid_level_full/2 + 0.05), coor_mask=[1, 1, 0])
        liquid_r_target.set_x(tube_right.get_center()[0])
        green_check = Text("✔", color=GREEN).scale(3).move_to(ORIGIN)
        self.play(
            Transform(liquid_r, liquid_r_target),
            FadeOut(red_x),
            run_time=1.5
        )
        self.play(
            FadeIn(green_check),
            Write(mass_text),
            run_time=1
        )
        self.wait(2)
        # Transition to Lid View
        self.play(
            FadeOut(side_view_group),
            FadeOut(green_check),
            FadeOut(mass_text),
            run_time=1
        )
        # 5. LID SAFETY (UP DOWN CLOSE UP)
        # -----------------------------------------
        # Reuse rotor body but larger to simulate close up
        lid_body = Circle(radius=3.5, color=GREY_D, fill_opacity=0.9).set_fill(GREY_E)
        lid_handle = Circle(radius=1.0, color=GREY_A, fill_opacity=1).set_stroke(WHITE, 3)
        lid_grooves = VGroup()
        for i in range(6):
            l = Line(UP*0.5, UP*0.9).rotate(i * 60 * DEGREES, about_point=ORIGIN)
            lid_grooves.add(l)
        lid_handle.add(lid_grooves)
        lid_group = VGroup(lid_body, lid_handle)
        # Clockwise Arrow
        # Arc from 12 o'clock to 3 o'clock
        arrow_path = Arc(radius=1.5, start_angle=PI/2, angle=-PI*1.5, color=YELLOW, stroke_width=8)
        arrow_path.add_tip(tip_length=0.3)
        self.play(FadeIn(lid_group))
        self.wait(0.5)
        # Animate Screwing Down (Rotation)
        self.play(
            Rotate(lid_handle, angle=-2*PI, run_time=3, rate_func=linear),
            Create(arrow_path, run_time=1.5),
        )
        self.play(FadeOut(arrow_path, run_time=0.5))
        final_text = Text("LID SECURE", font="Arial", color=WHITE).scale(1.2).move_to(DOWN * 3)
        self.play(Write(final_text))
        self.wait(3)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 27.956
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
