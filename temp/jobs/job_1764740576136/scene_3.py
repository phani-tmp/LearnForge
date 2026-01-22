
from manim import *
import numpy as np

class MyScene(Scene):
    def construct(self):
        # Header setup
        header = Text("SLO 3: High-Level Architecture", font_size=24, color=GRAY_C)
        header.to_corner(UL, buff=0.5)
        self.add(header)
        
        # Main Content
        # Create Encoder and Decoder Stacks (High-Level Architecture)
        enc_color = BLUE
        dec_color = TEAL
        block_width = 2.5
        block_height = 0.6
        spacing = 0.15
        left_x = -3.5
        right_x = 3.5
        start_y = -2.0
        # Create lists to hold the stack layers
        encoders = VGroup()
        decoders = VGroup()
        num_layers = 4  # Visualizing 4 layers to represent the N=6 stack
        # Generate the stacked blocks
        for i in range(num_layers):
            y_pos = start_y + i * (block_height + spacing)
            # Encoder Block
            enc = Rectangle(width=block_width, height=block_height, color=enc_color, fill_opacity=0.5)
            enc.move_to([left_x, y_pos, 0])
            encoders.add(enc)
            # Decoder Block
            dec = Rectangle(width=block_width, height=block_height, color=dec_color, fill_opacity=0.5)
            dec.move_to([right_x, y_pos, 0])
            decoders.add(dec)
        # Labels
        enc_label = Text("Encoder", font_size=24, color=enc_color).next_to(encoders[0], DOWN, buff=0.3)
        dec_label = Text("Decoder", font_size=24, color=dec_color).next_to(decoders[0], DOWN, buff=0.3)
        stack_label = Text("N = 6", font_size=36, color=YELLOW).move_to(ORIGIN + UP * 2.5)
        # Input/Output Arrows
        input_arrow = Arrow(start=encoders[0].get_bottom() + DOWN, end=encoders[0].get_bottom(), color=GRAY, buff=0.1)
        output_arrow = Arrow(start=decoders[-1].get_top(), end=decoders[-1].get_top() + UP, color=GRAY, buff=0.1)
        # Connection Lines (Encoder Output -> Decoder Layers)
        enc_top = encoders[-1].get_top()
        mid_x = 0
        # Path: Up from Encoder -> Right to Center -> Down Center
        line_up = Line(enc_top, [left_x, enc_top[1] + 0.5, 0], color=YELLOW)
        line_across = Line([left_x, enc_top[1] + 0.5, 0], [mid_x, enc_top[1] + 0.5, 0], color=YELLOW)
        line_down = Line([mid_x, enc_top[1] + 0.5, 0], [mid_x, start_y, 0], color=YELLOW)
        # Feed Arrows to each Decoder layer
        feed_arrows = VGroup()
        for dec in decoders:
            # Arrow from center line to decoder left side
            y_target = dec.get_left()[1]
            arrow = Arrow(
                start=[mid_x, y_target, 0], 
                end=dec.get_left(), 
                color=YELLOW, 
                buff=0.1, 
                stroke_width=3, 
                max_tip_length_to_length_ratio=0.4
            )
            feed_arrows.add(arrow)
        # ANIMATION SEQUENCE
        # 1. Show base layers first
        self.play(
            FadeIn(encoders[0], shift=UP*0.5),
            FadeIn(decoders[0], shift=UP*0.5),
            Write(enc_label),
            Write(dec_label),
            run_time=1.5
        )
        # 2. Stack them upwards
        self.play(
            LaggedStart(
                *[FadeIn(encoders[i], shift=UP*0.2) for i in range(1, num_layers)],
                lag_ratio=0.15
            ),
            LaggedStart(
                *[FadeIn(decoders[i], shift=UP*0.2) for i in range(1, num_layers)],
                lag_ratio=0.15
            ),
            Write(stack_label),
            run_time=2.5
        )
        # 3. Show Data Flow (Input -> Cross Attention -> Output)
        self.play(GrowArrow(input_arrow), run_time=0.5)
        self.play(
            Create(line_up), 
            Create(line_across), 
            Create(line_down),
            run_time=1.5
        )
        self.play(
            LaggedStart(*[GrowArrow(a) for a in feed_arrows], lag_ratio=0.1),
            run_time=1.5
        )
        self.play(GrowArrow(output_arrow), run_time=1)
        
        # Transition
        self.wait(1)
        self.play(
            *[FadeOut(mob) for mob in self.mobjects if mob != header]
        )
