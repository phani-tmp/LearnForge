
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
        # SLO 1: The 'Career GPS' Framework - Part 3
        # Visualizing the linear roadmap transformation
        # 1. Setup the Phone Interface
        phone_border = RoundedRectangle(corner_radius=0.4, height=7, width=4, color=WHITE, stroke_width=6)
        phone_screen_bg = RoundedRectangle(corner_radius=0.35, height=6.9, width=3.9, color=BLACK, fill_opacity=1)
        phone_group = VGroup(phone_screen_bg, phone_border)
        # 2. Create Masking Rectangles (To hide timeline when it scrolls off screen)
        # These act as "bezels" or simply hiding layers above and below the phone screen area
        mask_top = Rectangle(height=3, width=5, color=BLACK, fill_opacity=1).next_to(phone_border, UP, buff=0)
        mask_bottom = Rectangle(height=3, width=5, color=BLACK, fill_opacity=1).next_to(phone_border, DOWN, buff=0)
        masking_group = VGroup(mask_top, mask_bottom)
        # Ensure masks are on top of everything except the phone border
        masking_group.set_z_index(10)
        phone_border.set_z_index(11)
        # 3. Create the Roadmap Content
        # Define steps
        step_names = ["Basics", "Advanced", "Portfolio", "Hired"]
        step_colors = [BLUE, BLUE, BLUE, YELLOW]
        # Create nodes and labels
        nodes = VGroup()
        labels = VGroup()
        connections = VGroup()
        # Vertical spacing
        spacing = 2.0 
        for i, name in enumerate(step_names):
            # Create Node
            node = Circle(radius=0.25, color=GREY, fill_color=BLACK, fill_opacity=1, stroke_width=4)
            # Create Label
            label = Text(name, font_size=36, color=GREY).next_to(node, RIGHT, buff=0.5)
            # Position
            # Start at ORIGIN, move down by index * spacing
            group_pos = DOWN * (i * spacing)
            node.move_to(group_pos)
            label.next_to(node, RIGHT, buff=0.5)
            nodes.add(node)
            labels.add(label)
        # Create the connecting line (behind nodes)
        # From first node center to last node center
        timeline_line = Line(
            start=nodes[0].get_center(), 
            end=nodes[-1].get_center(), 
            color=GREY, 
            stroke_width=4
        )
        # Group entire roadmap content
        roadmap_content = VGroup(timeline_line, nodes, labels)
        # Center the first node ("Basics") on the screen initially
        roadmap_content.move_to(ORIGIN) 
        # Shift so the first node is slightly above center to allow room for title? 
        # Actually, let's center the first node exactly in the phone center to start.
        roadmap_content.shift(UP * 0.5) 
        # 4. Create the "Badge" for the finale
        badge_box = RoundedRectangle(corner_radius=0.2, width=3.5, height=1.2, color=YELLOW, fill_color=BLACK, fill_opacity=0.9)
        badge_text = Text("Career GPS\nActivated", font_size=32, color=YELLOW, line_spacing=1.2)
        badge_group = VGroup(badge_box, badge_text).move_to(ORIGIN)
        badge_group.set_z_index(20) # On top of everything
        # ---------------------------------------------------------
        # ANIMATION SEQUENCE (Total approx 12s)
        # ---------------------------------------------------------
        # Scene Start: Show Phone
        self.play(
            FadeIn(phone_group),
            run_time=1.0
        )
        self.add(masking_group) # Add masks silently
        # Show Roadmap (initially grey)
        self.play(
            Create(timeline_line),
            FadeIn(nodes),
            FadeIn(labels),
            run_time=1.5
        )
        # Narration: "The result is a linear, turn-by-turn roadmap..."
        # Step 1: Basics
        self.play(
            nodes[0].animate.set_color(BLUE).set_fill(BLUE, opacity=0.5),
            labels[0].animate.set_color(WHITE),
            run_time=0.8
        )
        self.wait(0.5)
        # Narration: "Step one, learn this..."
        # Scroll to Step 2 (Move roadmap UP)
        self.play(
            roadmap_content.animate.shift(UP * 2), # Move content UP to simulate scrolling DOWN
            run_time=1.2,
            rate_func=smooth
        )
        # Activate Step 2: Advanced
        self.play(
            nodes[1].animate.set_color(BLUE).set_fill(BLUE, opacity=0.5),
            labels[1].animate.set_color(WHITE),
            timeline_line.animate.set_color(GREY_B), # Slight lighten
            run_time=0.8
        )
        # Narration: "Step two, build that..."
        # Scroll to Step 3
        self.play(
            roadmap_content.animate.shift(UP * 2),
            run_time=1.2,
            rate_func=smooth
        )
        # Activate Step 3: Portfolio
        self.play(
            nodes[2].animate.set_color(BLUE).set_fill(BLUE, opacity=0.5),
            labels[2].animate.set_color(WHITE),
            run_time=0.8
        )
        # Narration: "It turns a scary career pivot into a simple checklist..."
        # Scroll to Step 4 (Hired)
        self.play(
            roadmap_content.animate.shift(UP * 2),
            run_time=1.2,
            rate_func=smooth
        )
        # Activate Step 4: Hired (Special Animation)
        self.play(
            nodes[3].animate.scale(1.2).set_color(YELLOW).set_fill(YELLOW, opacity=0.8),
            labels[3].animate.scale(1.2).set_color(YELLOW),
            run_time=0.8
        )
        # Narration: "...you can actually finish."
        # Final Badge Flash
        self.play(
            FadeIn(badge_group, shift=UP * 0.5),
            run_time=1.0
        )
        self.play(
            badge_group.animate.scale(1.1),
            run_time=0.5
        )
        self.play(
            badge_group.animate.scale(1.0/1.1),
            run_time=0.5
        )
        self.wait(2)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 12.068
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
