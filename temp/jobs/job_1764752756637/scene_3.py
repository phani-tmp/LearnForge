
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
    from manim_chemistry import *
except ImportError:
    pass
try:
    from manim_ml.neural_network import NeuralNetwork, FeedForwardLayer
except ImportError:
    pass

class MyScene(MovingCameraScene):
    def construct(self):
        # Header setup
        header = Text("SLO 3: Representing Inputs: Em", font_size=24, color=GRAY_C)
        header.to_corner(UL, buff=0.5)
        self.add(header)
        
        # Main Content
        # Setup basic parameters
        box_width = 1.2
        box_height = 0.6
        spacing = 0.2
        start_buff = 2.0
        # 1. CREATE INPUT WORDS
        word_texts = ["I", "Love", "Math"]
        words = VGroup()
        for t in word_texts:
            words.add(Text(t, font_size=48, color=WHITE))
        words.arrange(RIGHT, buff=start_buff)
        words.shift(UP * 2)
        self.play(Write(words), run_time=1.0)
        # 2. MORPH INTO EMBEDDING MATRIX (4x3)
        # Create 3 columns, each with 4 rows
        embedding_cols = VGroup()
        # We track specific columns to animate them shuffling later
        col_i = VGroup()
        col_love = VGroup()
        col_math = VGroup()
        columns_list = [col_i, col_love, col_math]
        # Colors for the embedding values (Blue theme)
        base_color = BLUE
        for i, col_group in enumerate(columns_list):
            for j in range(4):
                # Create vector slot
                rect = Rectangle(width=box_width, height=box_height)
                rect.set_stroke(BLUE, 1)
                rect.set_fill(base_color, opacity=0.3)
                # Dummy embedding value
                val = round(0.1 * (i + 1) + 0.05 * j, 2)
                num = Text(str(val), font_size=20, color=WHITE)
                cell = VGroup(rect, num)
                col_group.add(cell)
            col_group.arrange(DOWN, buff=0)
            embedding_cols.add(col_group)
        embedding_cols.arrange(RIGHT, buff=spacing)
        embedding_cols.move_to(ORIGIN)
        # Animate transformation from Words to Vectors
        self.play(
            ReplacementTransform(words[0], col_i),
            ReplacementTransform(words[1], col_love),
            ReplacementTransform(words[2], col_math),
            run_time=1.5
        )
        self.wait(0.5)
        # Store correct positions for later
        correct_positions = [c.get_center() for c in embedding_cols]
        # 3. THE CHAOS (Demonstrate lack of order)
        # Show that without position, the model might see "Math Love I"
        self.play(
            col_i.animate.move_to(correct_positions[2]),    # I moves to end
            col_math.animate.move_to(correct_positions[0]), # Math moves to start
            col_love.animate.shift(UP * 0.2 + RIGHT * 0.1), # Love floats vaguely
            run_time=1.0,
            rate_func=there_and_back_with_pause
        )
        # Keep them in a disordered state for the next step
        # Let's settle them in a wrong order: Math, Love, I
        wrong_order_pos_0 = correct_positions[0]
        wrong_order_pos_1 = correct_positions[1] + UP*0.2 # Slight vertical chaos
        wrong_order_pos_2 = correct_positions[2]
        self.play(
            col_math.animate.move_to(wrong_order_pos_0),
            col_love.animate.move_to(wrong_order_pos_1),
            col_i.animate.move_to(wrong_order_pos_2),
            run_time=0.8
        )
        # 4. POSITIONAL ENCODING OVERLAY
        # Create a translucent matrix representing PE
        pe_matrix = VGroup()
        # Frequencies represented by colors
        # Using allowed colors only: BLUE, GREEN, YELLOW, RED
        pe_colors = [
            [BLUE, BLUE, BLUE],       
            [GREEN, GREEN, GREEN], 
            [YELLOW, YELLOW, YELLOW],          
            [RED, RED, RED]  
        ]
        for col_idx in range(3):
            pe_col = VGroup()
            for row_idx in range(4):
                p_rect = Rectangle(width=box_width, height=box_height)
                p_rect.set_stroke(WHITE, 0)
                # Get color based on row
                c = pe_colors[row_idx][col_idx]
                p_rect.set_fill(c, opacity=0.6)
                # Add a "+" symbol to indicate addition
                plus = Text("+", font_size=24, color=WHITE).set_opacity(0.8)
                cell = VGroup(p_rect, plus)
                pe_col.add(cell)
            pe_col.arrange(DOWN, buff=0)
            pe_matrix.add(pe_col)
        pe_matrix.arrange(RIGHT, buff=spacing)
        # The PE matrix represents FIXED INDICES (0, 1, 2), so it appears in the CORRECT spots
        pe_matrix.move_to(ORIGIN)
        # Note: embedding_cols are currently scattered/shuffled at wrong spots.
        self.play(FadeIn(pe_matrix, shift=UP), run_time=1.0)
        self.wait(0.5)
        # 5. ELEMENT-WISE ADDITION & REORDERING
        # The PE matrix "absorbs" into the embedding columns.
        # Math is at pos 0, Love at pos 1, I at pos 2.
        pe_col_0 = pe_matrix[0] # Tags whatever is at spot 0 (Math)
        pe_col_1 = pe_matrix[1] # Tags whatever is at spot 1 (Love)
        pe_col_2 = pe_matrix[2] # Tags whatever is at spot 2 (I)
        self.play(
            pe_col_0.animate.move_to(col_math.get_center()).set_opacity(0),
            pe_col_1.animate.move_to(col_love.get_center()).set_opacity(0),
            pe_col_2.animate.move_to(col_i.get_center()).set_opacity(0),
            # Flash the embeddings to show they absorbed the info (Green for success)
            col_math.animate.set_color(GREEN),
            col_love.animate.set_color(GREEN),
            col_i.animate.set_color(GREEN),
            run_time=1.0
        )
        # Now that they have position info, they snap back
        self.play(
            col_i.animate.move_to(correct_positions[0]).set_color(BLUE),
            col_love.animate.move_to(correct_positions[1]).set_color(BLUE),
            col_math.animate.move_to(correct_positions[2]).set_color(BLUE),
            run_time=1.5,
            rate_func=ease_out_back
        )
        # Final clean view
        final_text = Text("Order Restored", font_size=36, color=YELLOW)
        final_text.next_to(embedding_cols, DOWN, buff=1.0)
        self.play(Write(final
        
        # Dynamic Duration Hold
        # We wait for the specific audio duration passed by the engine
        self.wait(17.008)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects if mob != header]
        )
