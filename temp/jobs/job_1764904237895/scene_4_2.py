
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
        # Create the title text
        title = Text("NSQIP Database: 2014 - 2020", font_size=40, color=WHITE)
        title.to_edge(UP)
        # Create the timeline axis
        # Using a Line and manual Ticks/Labels to avoid LaTeX dependencies in NumberLine
        axis_start = LEFT * 5 + DOWN * 2
        axis_end = RIGHT * 5 + DOWN * 2
        timeline_line = Line(start=axis_start, end=axis_end, color=GREY, stroke_width=4)
        # Create Year Labels and Ticks
        years = range(2014, 2021) # 2014 to 2020
        year_group = VGroup()
        ticks_group = VGroup()
        # Calculate spacing
        step = 10 / (len(years) - 1)
        for i, year in enumerate(years):
            # Position
            pos = axis_start + RIGHT * (i * step)
            # Tick
            tick = Line(start=pos, end=pos + UP * 0.2, color=GREY)
            ticks_group.add(tick)
            # Label
            label = Text(str(year), font_size=24, color=WHITE)
            label.next_to(tick, DOWN, buff=0.2)
            year_group.add(label)
        # Create the Data Bar (initially flat)
        # It sits on top of the timeline line
        data_bar = Rectangle(
            width=10, 
            height=0.01, 
            fill_color=BLUE, 
            fill_opacity=0.7, 
            stroke_width=0
        )
        data_bar.align_to(timeline_line, DOWN)
        # Create the Counter
        counter_label = Text("Surgical Cases Processed:", font_size=32, color=GREY_B)
        counter_label.to_edge(LEFT).shift(UP * 1)
        counter_value = Text("0", font_size=48, color=BLUE)
        counter_value.next_to(counter_label, DOWN)
        # Create a "Time Cursor" (a vertical line scanning across)
        time_cursor = Line(start=UP, end=DOWN, color=YELLOW, stroke_opacity=0.5)
        time_cursor.height = 4
        time_cursor.move_to(axis_start + UP * 2)
        time_cursor.set_opacity(0) # Hidden initially
        # Group for entry
        timeline_full = VGroup(timeline_line, ticks_group, year_group)
        # --- ANIMATION SEQUENCE (Total ~10.6s) ---
        # 1. Setup (1.5s)
        self.play(
            Write(title),
            FadeIn(timeline_full),
            FadeIn(counter_label),
            FadeIn(counter_value),
            run_time=1.5
        )
        # 2. The Extraction Process (Growth) (7.0s)
        # We animate the bar growing, the cursor moving, and the number counting up
        # Using a ValueTracker for the number
        case_count = ValueTracker(0)
        # Updater for the text counter to avoid LaTeX
        def update_counter_text(mob):
            val = int(case_count.get_value())
            # Format with commas e.g. 1,000,000
            formatted_str = "{:,}".format(val)
            new_text = Text(formatted_str, font_size=48, color=BLUE)
            new_text.move_to(mob.get_center())
            # Align left relative to the label to prevent jumping, or keep centered
            new_text.next_to(counter_label, DOWN) 
            mob.become(new_text)
        counter_value.add_updater(update_counter_text)
        # Reveal cursor
        self.play(FadeIn(time_cursor), run_time=0.5)
        # Main accumulation animation
        self.play(
            # Move cursor from 2014 to 2020
            time_cursor.animate.move_to(axis_end + UP * 2),
            # Grow the bar to height 4
            data_bar.animate.stretch_to_fit_height(4.5, about_edge=DOWN),
            # Increase count to ~4.5 million (fictional representative number for "massive dataset")
            case_count.animate.set_value(4500000),
            run_time=6.5,
            rate_func=linear
        )
        counter_value.remove_updater(update_counter_text)
        self.play(FadeOut(time_cursor), run_time=0.5)
        # 3. Highlight Start and End Years (2.0s)
        # Target specific indices: 0 is 2014, 6 is 2020
        label_2014 = year_group[0]
        label_2020 = year_group[6]
        # Create highlighters (Underlines or Color change)
        self.play(
            label_2014.animate.set_color(YELLOW).scale(1.2),
            label_2020.animate.set_color(YELLOW).scale(1.2),
            # Dim the others slightly
            VGroup(*[year_group[i] for i in range(1, 6)]).animate.set_opacity(0.5),
            run_time=1.0
        )
        # Final pause for narration sync
        self.wait(1.15)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 10.652
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
