
from manim import *
import numpy as np

class MyScene(Scene):
    def construct(self):
        # Header setup
        header = Text("Scene 1: Visualize the 'Spotli", font_size=24, color=GRAY_C)
        header.to_corner(UL, buff=0.5)
        self.add(header)
        
        # Main Content
        # 1. Setup the text sentence
        sentence_str = "The animal didn't cross the street because it was too tired"
        words_text = sentence_str.split()
        words = VGroup(*[Text(w, font_size=32, color=WHITE) for w in words_text])
        words.arrange(RIGHT, buff=0.15)
        # 2. Define indices for key words
        idx_it = 7      # "it"
        idx_animal = 1  # "animal"
        # 3. Create the visual elements
        # The "Processing" cursor
        cursor = Rectangle(
            width=words[idx_it].width + 0.2, 
            height=words[idx_it].height + 0.2, 
            color=BLUE, 
            stroke_width=4
        )
        cursor.move_to(words[idx_it])
        # Label for current processing
        label_proc = Text("Processing Input", font_size=24, color=BLUE)
        label_proc.next_to(cursor, DOWN)
        # The "Spotlight" highlight on the target
        highlight_box = Rectangle(
            width=words[idx_animal].width + 0.2,
            height=words[idx_animal].height + 0.2,
            color=YELLOW,
            fill_color=YELLOW,
            fill_opacity=0.5,
            stroke_width=0
        )
        highlight_box.move_to(words[idx_animal])
        # Label for attention focus
        label_attn = Text("High Attention Score", font_size=24, color=YELLOW)
        label_attn.next_to(highlight_box, UP)
        # 4. Create connection lines (The "Beams")
        # Create faint lines from "it" to all previous words
        beams = VGroup()
        for i in range(idx_it):
            # Line from top of "it" to top of previous word
            line = Line(
                start=words[idx_it].get_top() + UP*0.1,
                end=words[i].get_top() + UP*0.1,
                color=WHITE,
                stroke_width=2,
                stroke_opacity=0.3
            )
            beams.add(line)
        # The specific strong beam for "animal"
        strong_beam = Line(
            start=words[idx_it].get_top() + UP*0.1,
            end=words[idx_animal].get_top() + UP*0.1,
            color=YELLOW,
            stroke_width=8,
            stroke_opacity=0.9
        )
        # 5. Animation Sequence
        # Step 1: Write sentence (1.5s)
        self.play(Write(words), run_time=1.5)
        # Step 2: Focus on "it" (1.0s)
        self.play(
            Create(cursor),
            FadeIn(label_proc),
            run_time=1
        )
        # Step 3: Show potential connections (Scanning) (1.0s)
        self.play(FadeIn(beams), run_time=1)
        # Step 4: Shift intensity (The Spotlight Effect) (2.0s)
        # Transform the specific faint line to a strong beam, fade others, highlight word
        target_line_index = idx_animal 
        self.play(
            beams[target_line_index].animate.become(strong_beam), # Turn specific line into beam
            FadeOut(beams[:target_line_index]), # Fade lines before animal
            FadeOut(beams[target_line_index+1:]), # Fade lines after animal
            FadeIn(highlight_box),
            FadeIn(label_attn),
            run_time=2
        )
        # Step 5: Hold (1.5s)
        self.wait(1.5)
        
        # Transition
        self.wait(1)
        self.play(
            *[FadeOut(mob) for mob in self.mobjects if mob != header]
        )
