
from manim import *
import numpy as np

class MyScene(Scene):
    def construct(self):
        # Header setup
        header = Text("SLO 13: The Decoder Stack: Str", font_size=24, color=GRAY_C)
        header.to_corner(UL, buff=0.5)
        self.add(header)
        
        # Main Content
        # Define colors and styles
        encoder_c = BLUE
        decoder_c = TEAL
        new_layer_c = YELLOW
        text_c = WHITE
        # 1. Create Encoder Representation (Initial State)
        # A simple stack: Self-Attention -> Feed Forward
        enc_frame = Rectangle(height=4.0, width=3.5, color=encoder_c, stroke_width=4)
        enc_label = Text("Encoder Layer", font_size=24, color=encoder_c).next_to(enc_frame, UP)
        # Sub-layers
        ffn_box = Rectangle(height=1.0, width=2.8, color=BLUE_A, fill_opacity=0.2)
        ffn_txt = Text("Feed Forward", font_size=20).move_to(ffn_box)
        ffn_group = VGroup(ffn_box, ffn_txt).move_to(enc_frame.get_center() + UP * 1.0)
        sa_box = Rectangle(height=1.0, width=2.8, color=BLUE_A, fill_opacity=0.2)
        sa_txt = Text("Self-Attention", font_size=20).move_to(sa_box)
        sa_group = VGroup(sa_box, sa_txt).move_to(enc_frame.get_center() + DOWN * 1.0)
        encoder_group = VGroup(enc_frame, enc_label, ffn_group, sa_group)
        # 2. Create Decoder Representation (Target State)
        # Stack: Masked Self-Attention -> Enc-Dec Attention -> Feed Forward
        dec_frame = Rectangle(height=6.0, width=3.5, color=decoder_c, stroke_width=4)
        dec_label = Text("Decoder Layer", font_size=24, color=decoder_c).next_to(dec_frame, UP)
        # Modified Sub-layers positions
        dec_ffn_group = ffn_group.copy().move_to(dec_frame.get_center() + UP * 2.0)
        dec_ffn_group[0].set_color(TEAL_A) # Change color to match decoder theme
        dec_masked_box = sa_box.copy().set_color(TEAL_A)
        dec_masked_txt = Text("Masked Self-Attn", font_size=20).move_to(dec_masked_box)
        dec_masked_group = VGroup(dec_masked_box, dec_masked_txt).move_to(dec_frame.get_center() + DOWN * 2.0)
        # The NEW middle layer
        cross_box = Rectangle(height=1.0, width=2.8, color=new_layer_c, fill_opacity=0.3)
        cross_txt = Text("Enc-Dec Attention", font_size=20).move_to(cross_box)
        cross_group = VGroup(cross_box, cross_txt).move_to(dec_frame.get_center())
        # 3. Connection Visuals
        # Arrow representing keys/values coming from Encoder
        enc_conn_arrow = Arrow(
            start=LEFT * 3, 
            end=cross_box.get_left(), 
            color=encoder_c, 
            buff=0.1,
            stroke_width=4
        )
        enc_conn_label = Text("From Encoder", font_size=16, color=encoder_c).next_to(enc_conn_arrow, UP, buff=0.05)
        # --- ANIMATION SEQUENCE ---
        # Step 1: Show the Encoder structure
        self.play(FadeIn(encoder_group))
        self.wait(0.5)
        # Step 2: Transform into Decoder structure
        # - Frame expands
        # - Label changes
        # - Layers move apart to make space
        # - Self-Attention becomes Masked
        self.play(
            ReplacementTransform(enc_frame, dec_frame),
            ReplacementTransform(enc_label, dec_label),
            ReplacementTransform(ffn_group, dec_ffn_group),
            ReplacementTransform(sa_group, dec_masked_group),
            run_time=1.5
        )
        # Step 3: Insert the unique Decoder component
        # Highlight the structural difference
        self.play(
            FadeIn(cross_group, shift=RIGHT * 0.5),
            run_time=1.0
        )
        # Step 4: Show the dependency on the Encoder
        # This explains "Why" this layer exists (to attend to encoder output)
        self.play(
            GrowArrow(enc_conn_arrow),
            Write(enc_conn_label),
            cross_box.animate.set_stroke(color=YELLOW, width=6),
            run_time=1.5
        )
        # Step 5: Final highlight pulse to emphasize the stack
        self.play(
            Indicate(dec_masked_group, color=TEAL),
            Indicate(cross_group, color=YELLOW),
            Indicate(dec_ffn_group, color=TEAL),
            run_time=1.5
        )
        self.wait(1)
        
        # Transition
        self.wait(1)
        self.play(
            *[FadeOut(mob) for mob in self.mobjects if mob != header]
        )
