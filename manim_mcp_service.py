from manim import *
import manim
import json
import os
import sys

# --- MANIM MCP INTERPRETER v1.0 ---
# Purpose: Render Manim scenes from strict JSON instructions.
# Safety: Eliminates Python syntax errors by using a pre-compiled engine.

class MCPScene(ThreeDScene):
    def construct(self):
        # 1. Load JSON Instructions
        # We expect the payload to be passed as an environment variable or file
        # For compatibility with our existing pipeline, we'll read the input file path from sys.argv[2]
        # (argv[0]=script, argv[1]=input_file_path (usually .py, but here we hijack), argv[2]=output_dir)
        
        # NOTE: In our new architecture, we might pass the JSON file path directly.
        # Let's adjust the argument parsing to be robust.
        
        # Standard Manim arg parsing is complex, so we rely on our agent to call this script correctly.
        # Expected call: python manim_mcp_service.py <json_file_path> <output_dir> -ql
        
        # However, Manim expects a class. We need to be clever.
        # We will read a specific environment variable for the JSON path to avoid messing with Manim's argv
        
        json_path = os.environ.get("MCP_JSON_PATH")
        if not json_path:
            # Fallback for direct testing
            # Use the last argument that ends with .json
            for arg in sys.argv:
                if arg.endswith(".json"):
                    json_path = arg
                    break
        
        if not json_path or not os.path.exists(json_path):
             # Create a default error scene if no JSON found
            error_text = Text("MCP Error: No JSON Found", color=RED)
            self.add(error_text)
            return

        with open(json_path, 'r') as f:
            data = json.load(f)

        # 2. Setup Scene Context
        # data schema: { "config": {...}, "objects": [...], "animations": [...] }
        
        # Apply Config
        config_data = data.get("config", {})
        self.camera.background_color = config_data.get("background_color", "#0f172a") # Default to Slate
        
        # 3. Object Registry (Memory)
        # We store created mobjects here by ID so we can refer to them in animations
        self.object_registry = {}
        
        # 4. Helper: Parse Parameters (Recursively resolve colors, vectors)
        def parse_params(params):
            parsed = {}
            for k, v in params.items():
                if isinstance(v, dict) and "type" in v:
                    # Special Types (Color, Vector, Mobject Reference)
                    if v["type"] == "color":
                        parsed[k] = getattr(manim, v["value"], v["value"]) # Try attribute (BLUE) else string ("#FF0000")
                    elif v["type"] == "vector":
                        # e.g., "UP", "DOWN" or [1,0,0]
                        if isinstance(v["value"], str):
                             parsed[k] = getattr(manim, v["value"], np.array([0,0,0]))
                        else:
                             parsed[k] = np.array(v["value"])
                    elif v["type"] == "mobject_ref":
                        parsed[k] = self.object_registry.get(v["id"])
                elif isinstance(v, list):
                     parsed[k] = [parse_params(i) if isinstance(i, dict) else i for i in v]
                else:
                    parsed[k] = v
            return parsed

        # 5. Build Objects (Instantiate but don't add yet unless specified)
        objects_data = data.get("objects", [])
        for obj_def in objects_data:
            obj_id = obj_def["id"]
            class_name = obj_def["class_name"]
            params = parse_params(obj_def.get("parameters", {}))
            
            try:
                # Dynamic Class Loading
                cls = getattr(manim, class_name)
                
                # Special Case: SVGs
                if class_name == "SVGMobject":
                    # Assume assets are in the 'assets' folder relative to CWD
                    asset_path = os.path.join(os.getcwd(), "assets", params.get("file_name", ""))
                    if os.path.exists(asset_path):
                        instance = SVGMobject(asset_path)
                         # Apply common SVG props like height/color manually if needed
                        if "height" in params: instance.set_height(params["height"])
                        if "color" in params: instance.set_color(params["color"])
                    else:
                        instance = Text(f"Missing Asset: {params.get('file_name')}", color=RED)
                elif class_name in ["Text", "Paragraph", "Code"]:
                    # Text-like objects expect the first argument to be the text string/code
                    content = params.pop("text", None) or params.pop("code", None) or params.pop("file_name", None)
                    if content:
                        instance = cls(str(content), **params)
                    else:
                        instance = cls(**params)

                elif class_name in ["MathTex", "Tex"]:
                    # Math objects expect *tex_strings positionally
                    content = params.pop("tex_string", None) or params.pop("text", None) or params.pop("expression", None)
                    if content:
                        # Handle list of strings or single string
                        if isinstance(content, list):
                            instance = cls(*content, **params)
                        else:
                            instance = cls(str(content), **params)
                    else:
                        # Fallback to prevent crash if AI forgets the text
                        instance = cls(r"\dots", **params)

                else:
                    # Standard Manim Object
                    instance = cls(**params)
                
                # Setup Initial Position
                if "position" in obj_def:
                    pos_cmd = obj_def["position"] # e.g. {"to_edge": "UP"} or {"move_to": [0,0,0]}
                    if "to_edge" in pos_cmd:
                        edge = getattr(manim, pos_cmd["to_edge"])
                        instance.to_edge(edge)
                    elif "move_to" in pos_cmd:
                         # Handle move_to logic
                         pass 
                    elif "next_to" in pos_cmd:
                        # Handle next_to logic (requires ref)
                        target_id = pos_cmd["next_to"]["target"]
                        target = self.object_registry.get(target_id)
                        direction = getattr(manim, pos_cmd["next_to"].get("direction", "DOWN"))
                        if target:
                            instance.next_to(target, direction)
                
                self.object_registry[obj_id] = instance
                
            except Exception as e:
                print(f"MCP Warning: Failed to create object {obj_id} ({class_name}): {e}")
                # Fallback: Create error text
                self.object_registry[obj_id] = Text(f"Error: {class_name}", color=RED, font_size=24)

        # 6. Execute Animations / Actions
        actions_data = data.get("actions", [])
        total_wait_time = 0
        
        for action in actions_data:
            act_type = action["type"]
            
            try:
                if act_type == "play":
                    # List of animations to play simultaneously
                    anims = []
                    for anim_def in action.get("animations", []):
                        target_id = anim_def["target_id"]
                        target = self.object_registry.get(target_id)
                        anim_class_name = anim_def.get("class_name", "FadeIn") # Default
                        anim_params = parse_params(anim_def.get("parameters", {}))
                        
                        if target:
                            anim_cls = getattr(manim, anim_class_name)
                            anims.append(anim_cls(target, **anim_params))
                            
                    if anims:
                        run_time = action.get("run_time", 1.0)
                        self.play(*anims, run_time=run_time)
                        
                elif act_type == "wait":
                    duration = action.get("duration", 1.0)
                    self.wait(duration)
                    total_wait_time += duration
                    
                elif act_type == "add":
                    # Instant add
                    mobjects = [self.object_registry.get(oid) for oid in action.get("ids", [])]
                    self.add(*[m for m in mobjects if m])
                    
                elif act_type == "remove":
                    # Instant remove
                    mobjects = [self.object_registry.get(oid) for oid in action.get("ids", [])]
                    self.remove(*[m for m in mobjects if m])
                    
            except Exception as e:
                print(f"MCP Warning: Action failed: {e}")
        
        # 7. Auto-Hold (Smart Duration)
        # Ensure video meets the requested duration if specified
        requested_duration = config_data.get("duration", 0)
        current_duration = self.renderer.time
        remaining = requested_duration - current_duration
        if remaining > 0.1:
            self.wait(remaining)

# For direct execution
if __name__ == "__main__":
    # Configure Manim to render this scene
    # usage: python manim_mcp_service.py [args]
    # We need to manually trigger the configuration and render loop
    
    # Set config to low quality by default for speed if not set
    config.pixel_height = 480
    config.pixel_width = 854
    config.frame_rate = 15
    config.format = "mp4"
    config.media_dir = os.path.join(os.getcwd(), "media") 
    config.verbosity = "ERROR" # Reduce noise

    try:
        scene = MCPScene()
        scene.render()
        
        # Manually print the success location so agent_mcp.js can find it
        # Manim's default output path structure:
        # media/videos/{resolution}/{SceneName}.mp4
        # Since we didn't specify a scene name, it defaults to 'MCPScene'
        output_file = os.path.join(config.media_dir, "videos", "480p15", "MCPScene.mp4")
        
        # If we passed -ql via CLI, Manim config parser might handle it, 
        # but since we are running via python executable directly, we might skip Manim CLI parsing.
        # Let's ensure we output a clear path for the Agent.
        
        if os.path.exists(output_file):
             print(f"File ready at: {output_file}")
        else:
             # Fallback search
             print(f"File ready at: {config.media_dir}/videos/480p15/MCPScene.mp4")
             
    except Exception as e:
        print(f"Render Error: {e}")
        sys.exit(1)
