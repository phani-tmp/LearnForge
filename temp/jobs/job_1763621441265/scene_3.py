
from manim import *
import numpy as np

class MyScene(Scene):
    def construct(self):
        # Header setup
        header = Text("Demonstrate how Multi-Head Att", font_size=24, color=GRAY_C)
        header.to_corner(UL, buff=0.5)
        self.add(header)
        
        # Main Content
        # 1. Setup Input Words (The ambiguous word "Bark" needs context)
        word_1 = Text("The", font_size=36, color=WHITE).move_to(DOWN * 2.5 + LEFT * 3)
        word_2 = Text("Bark", font_size=36, color=YELLOW).move_to(DOWN * 2.5)
        word_3 = Text("Dog", font_size=36, color=WHITE).move_to(DOWN * 2.5 + RIGHT * 3)
        # 2. Setup Attention Heads (Representing different types of understanding)
        # Head 1: Focuses on Meaning (Semantic)
        head_semantic = Rectangle(height=1.5, width=2.5, color=RED).move_to(UP * 0 + LEFT * 2)
        txt_semantic = Text("Meaning Head", font_size=20, color=RED).move_to(head_semantic.get_center())
        # Head 2: Focuses on Grammar (Syntactic)
        head_grammar = Rectangle(height=1.5, width=2.5, color=BLUE).move_to(UP * 0 + RIGHT * 2)
        txt_grammar = Text("Grammar Head", font_size=20, color=BLUE).move_to(head_grammar.get_center())
        # 3. Setup Attention Lines (Who looks at what)
        # Red lines: Connect "Bark" and "Dog" (Semantic link)
        line_sem_1 = Line(word_2.get_top(), head_semantic.get_bottom(), color=RED)
        line_sem_2 = Line(word_3.get_top(), head_semantic.get_bottom(), color=RED)
        # Blue lines: Connect "The" and "Bark" (Grammar link)
        line_gram_1 = Line(word_1.get_top(), head_grammar.get_bottom(), color=BLUE)
        line_gram_2 = Line(word_2.get_top(), head_grammar.get_bottom(), color=BLUE)
        # 4. Final Combined Representation
        final_box = Rectangle(height=1, width=5, color=GREEN).move_to(UP * 2.5)
        final_text = Text("Rich Contextual Output", font_size=28, color=GREEN).move_to(final_box)
        arrow_join = Arrow(UP*0.8, UP*2, color=WHITE)
        # --- Animation Sequence (Total: ~7 seconds) ---
        # Step 1: Introduce the sequence (1.5s)
        self.play(
            Write(word_1), 
            Write(word_2), 
            Write(word_3), 
            run_time=1.5
        )
        # Step 2: Create Heads (1.5s)
        self.play(
            Create(head_semantic), Write(txt_semantic),
            Create(head_grammar), Write(txt_grammar),
            run_time=1.5
        )
        # Step 3: Visualize Simultaneous Attention (2s)
        # Show how heads pull different info at the same time
        self.play(
            Create(line_sem_1), Create(line_sem_2), # Red grabs meaning
            Create(line_gram_1), Create(line_gram_2), # Blue grabs grammar
            run_time=2
        )
        # Step 4: Combine into final output (2s)
        group_heads = VGroup(head_semantic, txt_semantic, head_grammar, txt_grammar, line_sem_1, line_sem_2, line_gram_1, line_gram_2)
        self.play(
            Transform(group_heads, arrow_join),
            FadeIn(final_box),
            Write(final_text),
            run_time=2
        )
        
        # Transition
        self.wait(1)
        self.play(
            *[FadeOut(mob) for mob in self.mobjects if mob != header]
        )
