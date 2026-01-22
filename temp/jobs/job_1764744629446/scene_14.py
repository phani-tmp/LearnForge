
from manim import *
import numpy as np

class MyScene(Scene):
    def construct(self):
        # Header setup
        header = Text("SLO 14: Encoder-Decoder Attent", font_size=24, color=GRAY_C)
        header.to_corner(UL, buff=0.5)
        self.add(header)
        
        # Main Content
        # Setup geometric shapes for Encoder (Keys/Values) and Decoder (Query)
        # Encoder represents the "Memory"
        encoder_boxes = VGroup(*[
            Square(side_length=1.0, color=BLUE, fill_opacity=0.5)
            for _ in range(4)
        ]).arrange(DOWN, buff=0.5).shift(LEFT * 3)
        encoder_label = Text("Encoder Output", font_size=24, color=BLUE).next_to(encoder_boxes, UP)
        # Decoder represents the current generation step
        decoder_box = Square(side_length=1.0, color=YELLOW, fill_opacity=0.5).shift(RIGHT * 3 + DOWN * 1)
        decoder_label = Text("Decoder State", font_size=24, color=YELLOW).next_to(decoder_box, DOWN)
        # 1. INTRO (2.5s)
        self.play(
            FadeIn(encoder_boxes, shift=RIGHT),
            Write(encoder_label),
            run_time=1.5
        )
        self.play(
            DrawBorderThenFill(decoder_box),
            Write(decoder_label),
            run_time=1.0
        )
        # 2. ASSIGN ROLES: Q, K (2.5s)
        # Decoder is the Query
        q_text = Text("Query", font_size=20).move_to(decoder_box.get_center())
        # Encoder holds Keys
        k_texts = VGroup(*[
            Text("Key", font_size=20).move_to(box.get_center())
            for box in encoder_boxes
        ])
        self.play(Write(q_text), run_time=1.0)
        self.play(
            decoder_box.animate.set_stroke(color=WHITE, width=4),
            TransformFromCopy(q_text, k_texts, lag_ratio=0.1),
            run_time=1.5
        )
        # 3. THE QUERY MECHANISM (Lines connecting Q to K) (3.0s)
        connections = VGroup()
        for box in encoder_boxes:
            line = Line(
                start=decoder_box.get_left(),
                end=box.get_right(),
                color=GREY,
                stroke_width=2,
                stroke_opacity=0.5
            )
            connections.add(line)
        self.play(Create(connections, lag_ratio=0.1), run_time=1.5)
        # 4. ATTENTION WEIGHTS (Highlighting relevance) (2.5s)
        # Assume the 2nd box from top is the most relevant
        target_idx = 1
        strong_line = connections[target_idx]
        other_lines = VGroup(*[c for i, c in enumerate(connections) if i != target_idx])
        self.play(
            strong_line.animate.set_stroke(color=YELLOW, width=8, opacity=1),
            other_lines.animate.set_stroke(opacity=0.1, width=1),
            encoder_boxes[target_idx].animate.set_fill(TEAL, opacity=0.8),
            run_time=2.5
        )
        # 5. VALUE TRANSFER (Retrieving info) (2.7s)
        # Change 'Key' labels to 'Value' to show we are now retrieving content
        v_texts = VGroup(*[
            Text("Value", font_size=20).move_to(box.get_center())
            for box in encoder_boxes
        ])
        # Create a packet of information moving from the relevant encoder block to decoder
        info_packet = encoder_boxes[target_idx].copy().set_fill(TEAL, opacity=0.5)
        info_packet.remove(k_texts[target_idx]) # Don't copy the text
        self.play(
            Transform(k_texts, v_texts),
            run_time=1.0
        )
        self.play(
            info_packet.animate.move_to(decoder_box.get_center()).scale(0.5),
            run_time=1.7
        )
        # Final clean fade out to transition
        self.play(FadeOut(info_packet), run_time=0.08)
        
        # Dynamic Duration Hold
        # We wait for the specific audio duration passed by the engine
        self.wait(13.288)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects if mob != header]
        )
