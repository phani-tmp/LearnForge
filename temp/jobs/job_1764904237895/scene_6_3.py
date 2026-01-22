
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
        # Create a VGroup to hold the table structure
        table_group = VGroup()
        # Define dimensions and styles
        cell_width = 4
        cell_height = 1
        header_color = BLUE_E
        row_color = BLACK
        border_color = BLUE_C
        # 1. Create the Header
        header_rect = Rectangle(width=cell_width, height=cell_height)
        header_rect.set_fill(header_color, opacity=1)
        header_rect.set_stroke(border_color, width=2)
        header_text = Text("Gender", font_size=36, color=WHITE)
        header_group = VGroup(header_rect, header_text)
        # 2. Create the Data Rows
        # Data: Male, Female, Female, Male
        data_values = ["Male", "Female", "Female", "Male"]
        row_groups = VGroup()
        text_elements = [] # To store references for transformation
        for val in data_values:
            rect = Rectangle(width=cell_width, height=cell_height)
            rect.set_fill(row_color, opacity=0.8)
            rect.set_stroke(border_color, width=2)
            txt = Text(val, font_size=32, color=WHITE)
            txt.move_to(rect.get_center())
            row = VGroup(rect, txt)
            row_groups.add(row)
            text_elements.append(txt)
        # Assemble the table
        table_group.add(header_group, row_groups)
        table_group.arrange(DOWN, buff=0)
        table_group.move_to(ORIGIN)
        # 3. Create Target Text Objects (Hidden initially)
        # Male -> 0
        zeros = VGroup()
        male_indices = [0, 3]
        for i in male_indices:
            z = Text("0", font_size=40, color=YELLOW)
            z.move_to(text_elements[i].get_center())
            zeros.add(z)
        # Female -> 1
        ones = VGroup()
        female_indices = [1, 2]
        for i in female_indices:
            o = Text("1", font_size=40, color=GREEN)
            o.move_to(text_elements[i].get_center())
            ones.add(o)
        # 4. Create Binary Icon for Header
        # A simple visual representation of binary: 01 inside a circle
        icon_circle = Circle(radius=0.35, color=WHITE, stroke_width=2)
        icon_text = Text("0|1", font_size=20, color=WHITE)
        binary_icon = VGroup(icon_circle, icon_text)
        binary_icon.move_to(header_text.get_center())
        # --- ANIMATION SEQUENCE ---
        # Total duration target: ~13.268s
        # Intro: Show the table (1.5s)
        self.play(
            FadeIn(table_group, shift=UP),
            run_time=1.5
        )
        self.wait(1.0) # Pause for narration setup
        # Transform 'Male' to '0' (3.0s)
        # We group the source texts to transform them simultaneously
        male_sources = VGroup(*[text_elements[i] for i in male_indices])
        self.play(
            ReplacementTransform(male_sources, zeros),
            run_time=2.5
        )
        self.wait(0.5)
        # Transform 'Female' to '1' (3.0s)
        female_sources = VGroup(*[text_elements[i] for i in female_indices])
        self.play(
            ReplacementTransform(female_sources, ones),
            run_time=2.5
        )
        self.wait(0.5)
        # Transform Header Text to Icon (2.0s)
        self.play(
            ReplacementTransform(header_text, binary_icon),
            header_rect.animate.set_fill(TEAL_E, opacity=1), # Slight color shift for emphasis
            run_time=2.0
        )
        # Final hold to match 13.268s total
        self.wait(2.268)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 13.268
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
