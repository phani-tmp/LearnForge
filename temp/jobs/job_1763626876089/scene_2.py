
from manim import *
import numpy as np

class MyScene(Scene):
    def construct(self):
        # Header setup
        header = Text("Scene 2: The Q-K-V Analogy - D", font_size=24, color=GRAY_C)
        header.to_corner(UL, buff=0.5)
        self.add(header)
        
        # Main Content
        # 1. Define visual components representing the analogy
                # Query: The search intent (Blue)
                q_box = Rectangle(height=2, width=2.5, color=BLUE, fill_opacity=0.2)
                q_title = Text("Query", font_size=36, color=BLUE).next_to(q_box, UP)
                q_text = Text("Search\nIntent", font_size=24, color=WHITE).move_to(q_box)
                q_group = VGroup(q_box, q_title, q_text).to_edge(LEFT, buff=1)
                # Key: The file label/tag (Yellow) - Central matching point
                k_box = Square(side_length=1.5, color=YELLOW, fill_opacity=0.2)
                k_title = Text("Key", font_size=36, color=YELLOW).next_to(k_box, UP)
                k_text = Text("File\nLabel", font_size=24, color=WHITE).move_to(k_box)
                k_group = VGroup(k_box, k_title, k_text).move_to(ORIGIN)
                # Value: The actual content (Green) - Hidden initially
                v_box = Rectangle(height=2, width=2.5, color=GREEN, fill_opacity=0.2)
                v_title = Text("Value", font_size=36, color=GREEN).next_to(v_box, UP)
                v_text = Text("File\nContent", font_size=24, color=WHITE).move_to(v_box)
                v_group = VGroup(v_box, v_title, v_text).to_edge(RIGHT, buff=1)
                # Arrows representing the flow
                arrow_search = Arrow(start=q_box.get_right(), end=k_box.get_left(), color=WHITE)
                arrow_retrieve = Arrow(start=k_box.get_right(), end=v_box.get_left(), color=WHITE)
                # 2. Animation Sequence (Total ~7 seconds)
                # Phase 1: Introduce Search and Label (2s)
                self.play(
                    FadeIn(q_group, shift=RIGHT),
                    FadeIn(k_group, shift=UP),
                    run_time=1.5
                )
                # Phase 2: The Matching Process (Query matches Key) (2s)
                self.play(GrowArrow(arrow_search), run_time=1)
                self.play(
                    q_box.animate.set_fill(opacity=0.5),
                    k_box.animate.set_fill(opacity=0.5),
                    run_time=1
                )
                # Phase 3: Retrieval (Key unlocks Value) (2s)
                self.play(GrowArrow(arrow_retrieve), run_time=0.5)
                self.play(
                    FadeIn(v_group, shift=LEFT),
                    run_time=1.5
                )
                # Phase 4: Final pause to absorb the analogy (1s)
                self.wait(1)
        
        # Transition
        self.wait(1)
        self.play(
            *[FadeOut(mob) for mob in self.mobjects if mob != header]
        )
