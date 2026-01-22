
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
        # Setup colors and styles
        text_color = TEAL
        highlight_color = YELLOW
        memory_color = BLUE
        timeline_color = WHITE
        # 1. Create the sentence
        sentence_str = "RNNs process data sequentially"
        words_list = sentence_str.split()
        words = VGroup(*[Text(w, font_size=42, weight=BOLD) for w in words_list])
        words.arrange(RIGHT, buff=0.35)
        words.shift(UP * 1.5)
        words.set_color(text_color)
        # 2. Create the Memory Block (The "Hidden State")
        memory_box = Rectangle(width=3, height=1.5, color=memory_color, stroke_width=4)
        memory_box.to_edge(DOWN, buff=1)
        memory_label = Text("Memory Context", font_size=24, color=memory_color).next_to(memory_box, DOWN, buff=0.2)
        memory_group = VGroup(memory_box, memory_label)
        # 3. Create the Timeline
        timeline_axis = Arrow(start=LEFT * 5, end=RIGHT * 5, color=timeline_color, stroke_width=2, buff=0)
        timeline_axis.next_to(words, UP, buff=1)
        time_label = Text("Time", font_size=24).next_to(timeline_axis, LEFT)
        progress_line = Line(start=timeline_axis.get_start(), end=timeline_axis.get_start(), color=highlight_color, stroke_width=8)
        # 4. Create the Scanner
        # Initialize scanner on the first word but invisible
        scanner = Rectangle(color=highlight_color, stroke_width=4)
        scanner.surround(words[0], buff=0.15)
        scanner.set_opacity(0)
        # INITIAL ANIMATION (Intro)
        # Fade in the setup
        self.play(
            LaggedStart(
                Write(words),
                FadeIn(memory_group),
                Create(timeline_axis),
                Write(time_label),
                lag_ratio=0.1
            ),
            run_time=2.0
        )
        # Initialize memory stack (visual representation of accumulated data)
        memory_stack = VGroup()
        # MAIN LOOP: Sequential Processing
        # Total time for loop needs to be around 9-10 seconds to fit the 13s total
        step_time = 2.4  # 4 words * 2.4s = 9.6s
        for i, word in enumerate(words):
            # Update scanner target
            new_scanner = Rectangle(color=highlight_color, stroke_width=4)
            new_scanner.surround(word, buff=0.15)
            # Calculate timeline progress
            # Progress moves 1/4th of the way for each word
            progress_end = timeline_axis.get_start() + (timeline_axis.get_vector() * ((i + 1) / len(words)))
            new_progress_line = Line(start=timeline_axis.get_start(), end=progress_end, color=highlight_color, stroke_width=8)
            # Create a "data packet" from the word to drop into memory
            data_packet = word.copy().set_color(highlight_color)
            # Target for the data packet (inside memory box)
            # We arrange them horizontally inside the box
            packet_target = Square(side_length=0.4, color=highlight_color, fill_opacity=0.5)
            packet_target.move_to(memory_box.get_left() + RIGHT * (0.5 + i * 0.6))
            if i == 0:
                # First word: Fade in scanner
                self.play(
                    FadeIn(scanner),
                    scanner.animate.become(new_scanner),
                    run_time=0.5
                )
            else:
                # Subsequent words: Move scanner
                self.play(
                    Transform(scanner, new_scanner),
                    run_time=0.8
                )
            # "Process" the word:
            # 1. Highlight word
            # 2. Extract info to memory
            # 3. Extend timeline
            self.play(
                # Word flashes
                Flash(word, color=highlight_color, line_length=0.2, num_lines=8, flash_radius=0.5),
                # Timeline grows (showing sequential cost)
                Transform(progress_line, new_progress_line),
                # Data moves to memory
                Transform(data_packet, packet_target),
                run_time=step_time - 0.8 # Balance the time
            )
            # Add the transformed packet to our memory group so it stays
            memory_stack.add(data_packet)
        # OUTRO
        # Emphasize the full timeline and the bottleneck
        bottleneck_text = Text("No Parallelization", font_size=36, color=RED)
        bottleneck_text.next_to(timeline_axis, UP, buff=0.2)
        self.play(
            scanner.animate.set_opacity(0),
            Write(bottleneck_text),
            progress_line.animate.set_color(RED),
            run_time=1.4
        )
        self.wait(0.5)
        
        # Dynamic Duration Hold
        # We wait for the specific audio duration passed by the engine
        self.wait(13.076)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
