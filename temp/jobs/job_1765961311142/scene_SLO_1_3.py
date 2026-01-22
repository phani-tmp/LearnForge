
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

class MyScene(MovingCameraScene):
    def construct(self):
        # NO HEADER - Handled by UI
        
        # Main Content
        # --- SCENE SETUP ---
        # Colors
        COLOR_VALID = GREEN
        COLOR_INVALID = RED
        COLOR_RAW = BLUE
        COLOR_SCANNER = YELLOW
        # 1. The Conveyor Belt (Bottom)
        belt = Line(start=DL * 4 + LEFT*3, end=DR * 4 + RIGHT*3, color=WHITE, stroke_width=10)
        belt_detail = DashedLine(start=DL * 4 + LEFT*3, end=DR * 4 + RIGHT*3, dashed_ratio=0.5, color=WHITE)
        # 2. The Cloud (Top) - Destination for valid code
        cloud_parts = VGroup(
            Circle(radius=1.2, color=BLUE, fill_opacity=0.3).shift(UP * 2.5),
            Circle(radius=0.9, color=BLUE, fill_opacity=0.3).shift(UP * 2.5 + LEFT * 1.2),
            Circle(radius=0.9, color=BLUE, fill_opacity=0.3).shift(UP * 2.5 + RIGHT * 1.2),
            Circle(radius=0.7, color=BLUE, fill_opacity=0.3).shift(UP * 3.0 + LEFT * 0.5),
            Circle(radius=0.7, color=BLUE, fill_opacity=0.3).shift(UP * 3.0 + RIGHT * 0.5),
        )
        cloud_label = Text("Production Cloud", font_size=24, color=WHITE).move_to(cloud_parts.get_center())
        cloud_group = VGroup(cloud_parts, cloud_label)
        # 3. The Scanner (Center)
        scanner_box = Rectangle(width=2, height=1, color=WHITE, fill_opacity=1, fill_color=BLUE).move_to(DOWN * 0.5)
        scanner_label = Text("Automated\nTests", font_size=20, color=COLOR_SCANNER).move_to(scanner_box.get_center())
        scanner_emitter = Line(start=scanner_box.get_bottom() + LEFT*0.8, end=scanner_box.get_bottom() + RIGHT*0.8, color=RED)
        scanner_group = VGroup(scanner_box, scanner_label, scanner_emitter)
        # 4. Pipeline Label
        pipeline_text = Text("CI/CD Pipeline: Continuous Integration / Continuous Deployment", font_size=24, color=WHITE)
        pipeline_text.to_edge(UP)
        # --- INITIAL ANIMATION (approx 2s) ---
        self.play(
            Create(belt),
            Create(belt_detail),
            FadeIn(cloud_group, shift=DOWN),
            FadeIn(scanner_group, shift=DOWN),
            Write(pipeline_text),
            run_time=2
        )
        # --- CUBE LOGIC ---
        # Define cube states: True = Valid (Up), False = Invalid (Eject)
        cube_states = [True, False, True, True, True]
        cube_animations = []
        # Helper to create a laser beam
        def get_laser_beam():
            return Line(start=scanner_box.get_bottom(), end=belt.get_center(), color=COLOR_SCANNER, stroke_width=4, stroke_opacity=0.8)
        # Iterate through states to create the timeline
        for i, is_valid in enumerate(cube_states):
            # Create the cube
            # FIX: Replaced Square(corner_radius=...) with RoundedRectangle to fix TypeError
            cube = RoundedRectangle(corner_radius=0.1, width=0.6, height=0.6, color=COLOR_RAW, fill_opacity=0.5)
            cube_label = Text("< />", font_size=14, color=WHITE).move_to(cube.get_center())
            cube_obj = VGroup(cube, cube_label)
            # Start position (Left off-screen)
            start_pos = belt.get_start() + UP * 0.5
            cube_obj.move_to(start_pos)
            # Positions
            scan_pos = belt.get_center() + UP * 0.5
            if is_valid:
                end_pos = cloud_group.get_center() + (DOWN * 0.5) + (RIGHT * (i%3 - 1) * 0.5) # Slight spread in cloud
                target_color = COLOR_VALID
            else:
                end_pos = DR * 3 + RIGHT * 2 # Ejection pit
                target_color = COLOR_INVALID
            # 1. Move to Scanner
            anim_move_in = cube_obj.animate(rate_func=linear).move_to(scan_pos)
            # 2. Scanning Effect (Flash color + Laser)
            laser = get_laser_beam()
            anim_scan = AnimationGroup(
                FadeIn(laser, run_time=0.1),
                cube.animate.set_color(target_color).set_fill(opacity=0.8),
                Wait(0.1),
                FadeOut(laser, run_time=0.1),
            )
            # 3. Move to Destination
            # Using path_arc for a curved trajectory to the cloud or bin
            path_arc = -1.0 if is_valid else 0.5
            anim_move_out = cube_obj.animate(path_arc=path_arc, run_time=1.5).move_to(end_pos)
            # 4. Final fade if valid (absorb into cloud) or fade out if rejected
            if is_valid:
                anim_finish = FadeOut(cube_obj, scale=0.5, run_time=0.5)
            else:
                anim_finish = FadeOut(cube_obj, shift=DOWN, run_time=0.5)
            # Combine into a Succession for this specific cube
            cube_sequence = Succession(
                FadeIn(cube_obj, run_time=0.1),
                anim_move_in,
                anim_scan,
                anim_move_out,
                anim_finish
            )
            cube_animations.append(cube_sequence)
        # --- EXECUTE PIPELINE (approx 10s) ---
        # Play all cube sequences with a lag (overlap) to simulate a conveyor belt
        self.play(
            AnimationGroup(
                *cube_animations,
                lag_ratio=0.4  # Adjust this to control density of cubes
            ),
            run_time=10,
            rate_func=linear
        )
        # --- FINAL PAUSE ---
        # A brief moment to see the system is "Always On"
        status_text = Text("System Status: ONLINE", font_size=24, color=GREEN).next_to(pipeline_text, DOWN)
        self.play(Write(status_text), run_time=0.5)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 12.596
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
