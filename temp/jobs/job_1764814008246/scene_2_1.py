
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
        # Setup: Timeline of NLP Evolution
        timeline = Line(start=LEFT * 6, end=RIGHT * 6, color=GREY)
        timeline_ticks = VGroup()
        timeline_labels = VGroup()
        # Create ticks and labels for the timeline
        years = ["1980s", "2010s", "2017"]
        labels = ["Rules", "RNN/LSTM", "Transformer"]
        positions = [LEFT * 4, ORIGIN, RIGHT * 4]
        for i in range(3):
            tick = Line(UP * 0.15, DOWN * 0.15, color=WHITE).move_to(positions[i])
            timeline_ticks.add(tick)
            year_text = Text(years[i], font_size=16, color=BLUE).next_to(tick, UP)
            label_text = Text(labels[i], font_size=20, color=WHITE).next_to(tick, DOWN)
            timeline_labels.add(year_text, label_text)
        timeline_group = VGroup(timeline, timeline_ticks, timeline_labels)
        # Animation 1: Show Timeline (approx 3s)
        self.play(Create(timeline), run_time=1)
        self.play(FadeIn(timeline_ticks), Write(timeline_labels), run_time=2)
        self.wait(1)
        # Transition: Focus on RNN/LSTM (approx 1s)
        # We zoom in conceptually by fading out others and transforming the center
        self.play(
            FadeOut(timeline),
            FadeOut(timeline_ticks),
            FadeOut(timeline_labels[0]), # Rules
            FadeOut(timeline_labels[1]), # 1980s
            FadeOut(timeline_labels[2]), # RNN text
            FadeOut(timeline_labels[4]), # 2017
            FadeOut(timeline_labels[5]), # Transformer
            run_time=1
        )
        # Setup: RNN Visualization
        # A chain of nodes representing sequential processing
        rnn_nodes = VGroup()
        rnn_arrows = VGroup()
        input_words = VGroup()
        word_list = ["The", "cat", "sat", "on", "mat"]
        start_x = LEFT * 5
        spacing = RIGHT * 2.5
        for i in range(5):
            # Node
            node = Circle(radius=0.6, color=BLUE, fill_opacity=0.3, stroke_width=4)
            node.move_to(start_x + spacing * i)
            rnn_nodes.add(node)
            # Arrow (connect to next, except last)
            if i < 4:
                arrow = Arrow(
                    start=node.get_right(), 
                    end=node.get_right() + RIGHT * 1.3, 
                    buff=0.1, 
                    color=GREY
                )
                rnn_arrows.add(arrow)
            # Word labels
            word = Text(word_list[i], font_size=24, color=WHITE)
            word.next_to(node, DOWN, buff=0.5)
            input_words.add(word)
        rnn_group = VGroup(rnn_nodes, rnn_arrows).move_to(UP * 0.5)
        # Re-align words after moving nodes
        for i, word in enumerate(input_words):
            word.next_to(rnn_nodes[i], DOWN, buff=0.5)
        # Labels for the architecture
        arch_label = Text("Recurrent Neural Network (RNN/LSTM)", font_size=36, color=TEAL)
        arch_label.to_edge(UP)
        seq_label = Text("Sequential Processing", font_size=28, color=YELLOW)
        seq_label.next_to(arch_label, DOWN)
        # Animation 2: Create RNN Structure (approx 2s)
        self.play(
            Create(rnn_nodes),
            Create(rnn_arrows),
            Write(arch_label),
            run_time=2
        )
        # Animation 3: Sequential Processing (approx 6s)
        # Show activation moving left to right
        self.play(FadeIn(seq_label))
        for i in range(5):
            # Highlight current node
            active_node = rnn_nodes[i]
            current_word = input_words[i]
            # Create a temporary glowing effect
            flash_circle = Circle(radius=0.6, color=YELLOW, fill_opacity=0.6).move_to(active_node)
            self.play(
                Transform(active_node, flash_circle),
                FadeIn(current_word, shift=UP * 0.2),
                run_time=0.5
            )
            # Pass context to next (animate arrow)
            if i < 4:
                next_arrow = rnn_arrows[i]
                self.play(
                    next_arrow.animate.set_color(YELLOW),
                    run_time=0.3
                )
                # Return arrow to grey slightly after
                self.play(
                    next_arrow.animate.set_color(GREY),
                    active_node.animate.set_color(BLUE).set_fill(opacity=0.3),
                    run_time=0.2
                )
            else:
                # Last node
                self.play(
                    active_node.animate.set_color(BLUE).set_fill(opacity=0.3),
                    run_time=0.5
                )
        # Final Pause to absorb the "Sequential" nature (approx 1.5s)
        context_text = Text("Context bottleneck", font_size=24, color=RED)
        context_text.next_to(rnn_nodes[-1], UP)
        self.play(Write(context_text))
        self.wait(1.42)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 14.42
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
