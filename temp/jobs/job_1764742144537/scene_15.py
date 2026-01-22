
from manim import *
import numpy as np

class MyScene(Scene):
    def construct(self):
        # Header setup
        header = Text("SLO 15: Bridging the Gap: The ", font_size=24, color=GRAY_C)
        header.to_corner(UL, buff=0.5)
        self.add(header)
        
        # Main Content
        # Create the Encoder representation (Context Source)
        encoder_block = Rectangle(height=3.5, width=2.0, color=BLUE, fill_opacity=0.5)
        encoder_block.shift(LEFT * 3)
        encoder_label = Text("Encoder Output", font_size=24, color=BLUE_A).next_to(encoder_block, UP)
        kv_label = Text("Keys & Values", font_size=20).move_to(encoder_block)
        # Create the Decoder representation (Target)
        decoder_block = Rectangle(height=1.5, width=2.0, color=TEAL, fill_opacity=0.5)
        decoder_block.shift(RIGHT * 3)
        decoder_label = Text("Decoder Layer", font_size=24, color=TEAL_A).next_to(decoder_block, UP)
        q_label = Text("Query", font_size=20).move_to(decoder_block)
        # Grouping for initial animation
        encoder_group = VGroup(encoder_block, encoder_label, kv_label)
        decoder_group = VGroup(decoder_block, decoder_label, q_label)
        # Animation 1: Introduce the two components
        self.play(
            FadeIn(encoder_group, shift=RIGHT),
            FadeIn(decoder_group, shift=LEFT),
            run_time=1.5
        )
        # Animation 2: Highlight the roles (K/V vs Q)
        self.play(
            kv_label.animate.set_color(YELLOW),
            q_label.animate.set_color(YELLOW),
            encoder_block.animate.set_stroke(YELLOW, width=4),
            decoder_block.animate.set_stroke(YELLOW, width=4),
            run_time=1.0
        )
        # Animation 3: The "Bridge" (Attention Mechanism)
        # Create arrows flowing from Encoder (Source) to Decoder (Target)
        arrows = VGroup()
        for i in range(5):
            start_point = encoder_block.get_right() + UP * (1 - i * 0.5)
            end_point = decoder_block.get_left()
            arrow = Arrow(
                start=start_point, 
                end=end_point, 
                color=YELLOW, 
                buff=0.1, 
                stroke_width=3, 
                max_tip_length_to_length_ratio=0.15
            )
            arrows.add(arrow)
        bridge_text = Text("Cross-Attention", font_size=24, color=YELLOW).next_to(arrows, UP)
        self.play(
            LaggedStartMap(GrowArrow, arrows, lag_ratio=0.1),
            Write(bridge_text),
            run_time=2.0
        )
        # Animation 4: Integration/Mixing
        # The Decoder absorbs the information
        self.play(
            decoder_block.animate.set_fill(YELLOW, opacity=0.8),
            q_label.animate.become(Text("Context Aware", font_size=20, color=BLACK).move_to(decoder_block)),
            FadeOut(arrows),
            FadeOut(encoder_block.get_stroke_width()), # Reset stroke
            run_time=1.5
        )
        self.wait(1)
        
        # Transition
        self.wait(1)
        self.play(
            *[FadeOut(mob) for mob in self.mobjects if mob != header]
        )
