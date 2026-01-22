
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
        # 1. SETUP OBJECTS
        # Define colors
        ENC_COLOR = BLUE
        DEC_COLOR = "#FF8C00" # Orange hex code
        CONN_COLOR = YELLOW
        # Create Encoder Stack (Left)
        encoder_rects = VGroup(*[
            Rectangle(width=2.5, height=0.7, color=ENC_COLOR, fill_opacity=0.5)
            for _ in range(6)
        ])
        encoder_rects.arrange(UP, buff=0.1)
        encoder_rects.to_edge(LEFT, buff=1.5)
        enc_label = Text("Encoder", font_size=32, color=ENC_COLOR).next_to(encoder_rects, UP)
        encoder_group = VGroup(encoder_rects, enc_label)
        # Create Decoder Stack (Right)
        decoder_rects = VGroup(*[
            Rectangle(width=2.5, height=0.7, color=DEC_COLOR, fill_opacity=0.5)
            for _ in range(6)
        ])
        decoder_rects.arrange(UP, buff=0.1)
        decoder_rects.to_edge(RIGHT, buff=1.5)
        dec_label = Text("Decoder", font_size=32, color=DEC_COLOR).next_to(decoder_rects, UP)
        decoder_group = VGroup(decoder_rects, dec_label)
        # 2. ANIMATION: REVEAL STACKS
        # Simulating a "Zoom Out" by fading them in at scale
        self.play(
            FadeIn(encoder_group, shift=RIGHT),
            FadeIn(decoder_group, shift=LEFT),
            run_time=2.0
        )
        # 3. DRAW CONNECTIONS
        # Define coordinates
        enc_top = encoder_rects[-1].get_top()
        mid_x = (encoder_rects.get_right()[0] + decoder_rects.get_left()[0]) / 2
        # Path points
        p_up = enc_top + UP * 0.8
        p_corner = [mid_x, p_up[1], 0]
        # Main Trunk Lines
        line_up = Line(enc_top, p_up, color=CONN_COLOR, stroke_width=4)
        line_across = Line(p_up, p_corner, color=CONN_COLOR, stroke_width=4)
        # Vertical Bus Line (Spanning the height of the decoder stack)
        bus_top = p_corner
        bus_bottom = [mid_x, decoder_rects[0].get_left()[1], 0]
        bus_line = Line(bus_top, bus_bottom, color=CONN_COLOR, stroke_width=4)
        # Branch Lines (Feeding into each decoder layer)
        branches = VGroup()
        for rect in decoder_rects:
            target = rect.get_left()
            source = [mid_x, target[1], 0]
            # Use Arrow for direction
            arrow = Arrow(start=source, end=target, buff=0.05, color=CONN_COLOR, stroke_width=3, max_tip_length_to_length_ratio=0.2)
            branches.add(arrow)
        network_lines = VGroup(line_up, line_across, bus_line, branches)
        # Animate the drawing of the network
        self.play(Create(line_up), run_time=0.5)
        self.play(Create(line_across), run_time=0.5)
        self.play(Create(bus_line), run_time=1.0)
        self.play(Create(branches), run_time=1.5)
        # 4. DATA FLOW ANIMATION
        # Visualize "Context" moving from Encoder to all Decoder layers
        # Create a group of dots (packets) starting at the top of the encoder
        packets = VGroup(*[Dot(color=WHITE, radius=0.08) for _ in range(6)])
        packets.move_to(enc_top)
        # Phase 1: Move up and across to the bus
        self.play(
            packets.animate.move_to(p_corner),
            run_time=1.0,
            rate_func=linear
        )
        # Phase 2: Distribute down the bus to correct Y-levels
        # We prepare a list of animations to run simultaneously
        distribute_anims = []
        for i, dot in enumerate(packets):
            target_y = decoder_rects[i].get_left()[1]
            target_pos = [mid_x, target_y, 0]
            distribute_anims.append(dot.animate.move_to(target_pos))
        self.play(*distribute_anims, run_time=1.0, rate_func=linear)
        # Phase 3: Move into the blocks and fade out (absorbed context)
        absorb_anims = []
        for i, dot in enumerate(packets):
            target_pos = decoder_rects[i].get_center()
            absorb_anims.append(dot.animate.move_to(target_pos).set_opacity(0))
        self.play(*absorb_anims, run_time=1.0, rate_func=linear)
        # 5. CONTINUOUS PULSE (to emphasize the connection)
        # Flash the whole network to show active connection
        self.play(
            ShowPassingFlash(
                network_lines.copy().set_color(WHITE).set_stroke(width=6),
                time_width=0.5
            ),
            run_time=2.0
        )
        self.wait(0.5)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 10.964
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
