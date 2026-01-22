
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
        # Create the geometric representation of the patient (Abstract Body)
        head = Circle(radius=0.5, color=WHITE, fill_opacity=0.2).set_stroke(WHITE, 3)
        torso = RoundedRectangle(corner_radius=0.4, height=3.5, width=1.8, color=WHITE, fill_opacity=0.2).set_stroke(WHITE, 3)
        torso.next_to(head, DOWN, buff=0.1)
        # Group the body parts
        patient = VGroup(head, torso).move_to(LEFT * 2)
        # 1. Localized Infection (The Wound)
        # A red glow/spot on the lower part of the torso (representing a leg or surgical site)
        wound_site = Dot(radius=0.2, color=RED).move_to(torso.get_bottom() + UP * 0.6 + RIGHT * 0.4)
        wound_glow = Dot(radius=0.4, color=RED).move_to(wound_site.get_center()).set_opacity(0.4)
        infection_label = Text("Localized Infection", font_size=24, color=RED).next_to(wound_site, RIGHT, buff=0.5)
        # 2. Vital Signs Monitor (Right side)
        monitor_frame = Rectangle(height=2.5, width=4, color=GREY_C, fill_color=BLACK, fill_opacity=1).move_to(RIGHT * 3 + UP * 1)
        monitor_screen_bg = Rectangle(height=2, width=3.5, color=BLACK, fill_opacity=1).move_to(monitor_frame)
        monitor_label = Text("Vitals", font_size=20, color=WHITE).next_to(monitor_frame, UP, buff=0.1)
        # Create a heartbeat line (ECG style)
        # Normal rhythm initially
        def get_heartbeat_points(start_point, width, freq):
            points = [start_point]
            current_x = start_point[0]
            step = 0.1
            for i in range(int(width/step)):
                current_x += step
                # Simple jagged pattern
                y_offset = 0
                cycle = (i % freq)
                if cycle == 0: y_offset = 0.5
                elif cycle == 1: y_offset = -0.5
                else: y_offset = 0
                points.append([current_x, start_point[1] + y_offset, 0])
            return points
        # Initial setup
        self.play(
            FadeIn(patient),
            FadeIn(wound_site),
            FadeIn(wound_glow),
            Write(infection_label),
            run_time=2
        )
        # 3. Escalation to Sepsis (Spreading)
        # Particles moving from wound to the rest of the body
        spread_particles = VGroup()
        for i in range(15):
            p = Dot(radius=0.08, color=RED)
            p.move_to(wound_site.get_center())
            target = torso.get_center() + np.array([np.random.uniform(-0.5, 0.5), np.random.uniform(-1, 1.5), 0])
            spread_particles.add(p)
        # Animate particles spreading out
        self.play(
            FadeOut(infection_label),
            AnimationGroup(
                *[p.animate(run_time=2, rate_func=linear).move_to(
                    torso.get_center() + np.array([np.random.uniform(-0.6, 0.6), np.random.uniform(-1.5, 1.5), 0])
                ) for p in spread_particles],
                lag_ratio=0.1
            ),
            run_time=2.5
        )
        # 4. Systemic Reaction (Body turns RED and Pulses)
        sepsis_text = Text("SEPSIS: Systemic Reaction", font_size=36, color=RED).to_edge(UP)
        # Change body color to indicate inflammation
        self.play(
            patient.animate.set_color(RED).set_fill(RED, opacity=0.3),
            spread_particles.animate.set_opacity(0), # Hide particles as the whole body takes the color
            Write(sepsis_text),
            run_time=2
        )
        # Pulsing effect (Immune system overreacting)
        # Also introduce the monitor
        self.play(
            FadeIn(monitor_frame),
            FadeIn(monitor_label),
            patient.animate.scale(1.1),
            run_time=0.5
        )
        self.play(patient.animate.scale(1/1.1), run_time=0.5)
        # 5. Vital Signs Fluctuation (Chaos)
        # Create a chaotic line for the monitor
        start_monitor = monitor_frame.get_left() + RIGHT*0.2
        end_monitor = monitor_frame.get_right() + LEFT*0.2
        # Using a FunctionGraph for the ECG line to animate change
        # We simulate a "calm" line becoming "chaotic"
        ecg_line = FunctionGraph(
            lambda x: 0.1 * np.sin(3 * x) + 0.05 * np.sin(10 * x),
            x_range=[-3, 3],
            color=GREEN
        ).move_to(monitor_frame)
        chaotic_ecg = FunctionGraph(
            lambda x: 0.5 * np.sin(15 * x) + 0.3 * np.cos(25 * x), # Higher frequency and amplitude
            x_range=[-3, 3],
            color=RED
        ).move_to(monitor_frame)
        # Mask the lines to stay inside the monitor box
        mask = Rectangle(width=3.6, height=2.1).move_to(monitor_frame)
        # Note: In standard Manim, masking usually requires specific composition, 
        # but here we will just place it on top of the black background which is sufficient visually.
        warning_text = Text("CRITICAL", font_size=24, color=RED).move_to(monitor_frame.get_top() + DOWN*0.4)
        # Animate the transition of the patient state and the monitor
        self.play(
            Create(ecg_line),
            patient.animate(rate_func=there_and_back, run_time=2).set_color(ORANGE), # Flashing effect
            run_time=1.5
        )
        self.play(
            Transform(ecg_line, chaotic_ecg),
            Flash(monitor_frame, color=RED, line_length=0.2),
            FadeIn(warning_text, rate_func=there_and_back),
            patient.animate.set_color(RED_E).set_fill(opacity=0.6), # Darker red, more severe
            run_time=3.5
        )
        # Final hold to match narration length
        self.wait(0.6)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 13.124
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
