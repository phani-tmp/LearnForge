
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
try:
    from manim_chemistry import *
except ImportError:
    pass

class MyScene(MovingCameraScene):
    def construct(self):
        # NO HEADER - Handled by UI
        
        # Main Content
        # Setup the scene elements
        # 1. The Decision Node (Zoomed in view)
        node_center = Circle(radius=1.0, color=TEAL, fill_opacity=0.2).shift(LEFT * 3)
        node_icon = Text("?", font_size=48, color=TEAL).move_to(node_center)
        node_label = Text("Decision Node", font_size=24, color=WHITE).next_to(node_center, UP)
        node_group = VGroup(node_center, node_icon, node_label)
        # 2. The Medical Chart / Variable Menu
        var_names = [
            "Glucose Level", "BMI", "Age", "Blood Pressure", "Insulin",
            "Heart Rate", "Cholesterol", "Weight", "Height", "Family History"
        ]
        # Create Text objects for variables
        var_texts = VGroup()
        for name in var_names:
            t = Text(name, font_size=20, color=GREY_A)
            var_texts.add(t)
        var_texts.arrange(DOWN, aligned_edge=LEFT, buff=0.35)
        # Container for the menu
        menu_bg = Rectangle(width=4.5, height=7.5, color=WHITE, stroke_width=2)
        menu_bg.move_to(RIGHT * 3)
        var_texts.move_to(menu_bg.get_center())
        menu_title = Text("Patient Variables", font_size=28, color=BLUE).next_to(menu_bg, UP, buff=0.2)
        menu_group = VGroup(menu_bg, var_texts, menu_title)
        # Initial Animation: Fade in the node and the full menu
        # Duration: ~2s
        self.play(
            DrawBorderThenFill(node_group),
            FadeIn(menu_group, shift=LEFT),
            run_time=2
        )
        # Narration: "Simultaneously, the model applies random feature selection."
        # Action: Randomly highlight 3 variables (Indices: 0 (Glucose), 2 (Age), 3 (BP))
        indices_to_select = [0, 2, 3]
        selected_vars = VGroup()
        ignored_vars = VGroup()
        for i, item in enumerate(var_texts):
            if i in indices_to_select:
                selected_vars.add(item)
            else:
                ignored_vars.add(item)
        # Animate the selection process
        # Duration: ~3s
        self.play(
            *[item.animate.set_color(YELLOW).scale(1.1) for item in selected_vars],
            *[item.animate.set_color(GREY_E).set_opacity(0.3) for item in ignored_vars],
            run_time=2.5
        )
        self.wait(0.5)
        # Narration: "At every decision node, the tree is restricted to looking at only a random subset..."
        # Action: Group the selected ones visually or emphasize them
        subset_box = Rectangle(width=4.2, height=2.5, color=YELLOW, fill_opacity=0.1)
        subset_box.move_to(var_texts[1].get_center()) # Center roughly around top items
        subset_label = Text("Random Subset", font_size=20, color=YELLOW).next_to(subset_box, RIGHT)
        # Since the selected items aren't contiguous in the list, we just pulse them
        # and maybe fade out the menu background to focus on the text
        self.play(
            FadeOut(menu_bg),
            FadeOut(menu_title),
            FadeOut(ignored_vars),
            selected_vars.animate.arrange(DOWN, buff=0.5).move_to(RIGHT * 3),
            run_time=2.5
        )
        # Narration: "...rather than the entire medical chart."
        # Action: Pick 'Glucose Level' as the splitting feature
        winner_feature = selected_vars[0] # Glucose
        others = VGroup(selected_vars[1], selected_vars[2])
        self.play(
            FadeOut(others),
            winner_feature.animate.scale(1.2).move_to(node_center.get_center()),
            FadeOut(node_icon),
            run_time=2
        )
        # Narration: Tree splits based on this feature
        # Action: Create child nodes
        child_left = Circle(radius=0.6, color=TEAL_E, fill_opacity=0.2).move_to(node_center.get_center() + DL * 2.5 + LEFT)
        child_right = Circle(radius=0.6, color=TEAL_E, fill_opacity=0.2).move_to(node_center.get_center() + DR * 2.5 + RIGHT)
        arrow_left = Arrow(start=node_center.get_bottom(), end=child_left.get_top(), color=WHITE)
        arrow_right = Arrow(start=node_center.get_bottom(), end=child_right.get_top(), color=WHITE)
        label_left = Text("< 140", font_size=16).next_to(arrow_left, LEFT, buff=0.1)
        label_right = Text("≥ 140", font_size=16).next_to(arrow_right, RIGHT, buff=0.1)
        # Final split animation
        # Duration: ~4s
        self.play(
            Create(arrow_left),
            Create(arrow_right),
            FadeIn(child_left),
            FadeIn(child_right),
            Write(label_left),
            Write(label_right),
            run_time=2.5
        )
        # Hold for final narration beat
        self.wait(2)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 14.42
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
