
from manim import *
import numpy as np

class MyScene(Scene):
    def construct(self):
        # Header setup
        header = Text("SLO 12: The Decoder Layer Stru", font_size=24, color=GRAY_C)
        header.to_corner(UL, buff=0.5)
        self.add(header)
        
        # Main Content
        # Setup basic parameters and colors
        frame_color = WHITE
        sublayer_fill_opacity = 0.6
        norm_fill_opacity = 0.9
        text_color = WHITE
        encoder_color = TEAL
        arrow_color = WHITE
        # Define colors for specific layers based on function
        color_self_attn = BLUE
        color_enc_dec_attn = YELLOW  # The new third sub-layer
        color_ffn = GREEN
        color_norm = GREY
        # 1. Create the Decoder Frame
        decoder_frame = RoundedRectangle(height=7.0, width=5.0, corner_radius=0.2, color=frame_color)
        scene_title = Text("Decoder Layer Structure", font_size=32).next_to(decoder_frame, UP, buff=0.3)
        # Helper function to create a sub-layer block (Sub-layer + Add & Norm)
        def create_sublayer_block(label_text, base_color, width=4.0):
            # Main sub-layer rectangle
            rect = Rectangle(height=1.0, width=width, color=base_color, fill_opacity=sublayer_fill_opacity)
            label = Text(label_text, font_size=20, color=text_color).move_to(rect)
            # Add & Norm rectangle (sitting on top)
            norm_rect = Rectangle(height=0.4, width=width, color=color_norm, fill_opacity=norm_fill_opacity, stroke_width=1)
            norm_label = Text("Add & Norm", font_size=16, color=BLACK).move_to(norm_rect)
            norm_rect.next_to(rect, UP, buff=0.1)
            norm_label.move_to(norm_rect)
            return VGroup(rect, label, norm_rect, norm_label)
        # Create the three blocks
        # 1. Bottom: Masked Self-Attention
        block_masked_attn = create_sublayer_block("Masked Self-Attention", color_self_attn)
        # 2. Middle: Encoder-Decoder Attention (The new addition)
        block_enc_dec_attn = create_sublayer_block("Encoder-Decoder Attention", color_enc_dec_attn)
        # 3. Top: Feed Forward
        block_ffn = create_sublayer_block("Feed Forward", color_ffn)
        # Initial Animation: Draw Frame and Title
        self.play(
            Create(decoder_frame),
            Write(scene_title),
            run_time=1.0
        )
        # Step 1: Show the "Standard" two layers first (similar to Encoder)
        # Position them in the center initially
        center_point = decoder_frame.get_center()
        block_masked_attn.move_to(center_point + DOWN * 0.8)
        block_ffn.next_to(block_masked_attn, UP, buff=0.5)
        self.play(
            FadeIn(block_masked_attn, shift=UP),
            FadeIn(block_ffn, shift=UP),
            run_time=1.5
        )
        # Step 2: Separate the layers to make space for the Third Sub-layer
        # Define final positions
        pos_bottom = center_point + DOWN * 2.2
        pos_top = center_point + UP * 2.2
        pos_middle = center_point 
        self.play(
            block_masked_attn.animate.move_to(pos_bottom),
            block_ffn.animate.move_to(pos_top),
            run_time=1.5
        )
        # Step 3: Insert the Third Sub-layer (Encoder-Decoder Attention)
        block_enc_dec_attn.move_to(pos_middle)
        self.play(
            FadeIn(block_enc_dec_attn, shift=RIGHT),
            run_time=1.5
        )
        # Step 4: Show Encoder Integration (The key feature of this layer)
        # Arrows coming from the left representing Encoder Output
        enc_arrow_start = decoder_frame.get_left() + LEFT * 1.5
        enc_arrow_end = block_enc_dec_attn[0].get_left() # Points to the main rect
        enc_arrow = Arrow(start=enc_arrow_start, end=enc_arrow_end, color=encoder_color, buff=0.1)
        enc_label = Text("Encoder Output", font_size=20, color=encoder_color).next_to(enc_arrow, UP, buff=0.1)
        self.play(
            GrowArrow(enc_arrow),
            Write(enc_label),
            run_time=1.5
        )
        # Step 5: Visualize the Data Flow (Vertical arrows through the stack)
        # Arrow 1: Input to Masked Attn
        arrow_1 = Arrow(
            start=decoder_frame.get_bottom() + UP * 0.2,
            end=block_masked_attn.get_bottom(),
            buff=0.05, color=arrow_color
        )
        # Arrow 2: Masked Attn to Enc-Dec Attn
        arrow_2 = Arrow(
            start=block_masked_attn.get_top(),
            end=block_enc_dec_attn.get_bottom(),
            buff=0.05, color=arrow_color
        )
        # Arrow 3: Enc-Dec Attn to FFN
        arrow_3 = Arrow(
            start=block_enc_dec_attn.get_top(),
            end=block_ffn.get_bottom(),
            buff=0.05, color=arrow_color
        )
        # Arrow 4: FFN to Output
        arrow_4 = Arrow(
            start=block_ffn.get_top(),
            end=decoder_frame.get_top() + DOWN * 0.2,
            buff=0.05, color=arrow_color
        )
        self.play(
            Create(arrow_1),
            Create(arrow_2),
            Create(arrow_3),
            Create(arrow_4),
            run_time=2.0
        )
        # Step 6: Highlight the integrated layer
        # Pulse the middle layer to emphasize it's the "Third Sub-layer"
        self.play(
            Indicate(block_enc_dec_attn[0], color=WHITE, scale_factor=1.05),
            run_time=1.5
        )
        # Final wait to reach exact timing of ~11.344s
        # Current sum: 1.0 + 1.5 + 1.5 + 1.5 + 1.5 + 2.0 + 1.5 = 10.5s
        self.wait(0.844)
        
        # Dynamic Duration Hold
        # We wait for the specific audio duration passed by the engine
        self.wait(11.344)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects if mob != header]
        )
