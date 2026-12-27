from __future__ import annotations

import contextlib
import io
import tempfile
import unittest
from pathlib import Path

from studio.pipeline import StudioPipeline
from studio.storage import EpisodeProject


class RuntimeThatMustNotRun:
    def generate(self, *args, **kwargs):
        raise AssertionError("A validated checkpoint was regenerated unexpectedly.")


class ResumeEpisodeTests(unittest.TestCase):
    def test_resume_reuses_all_validated_stage_outputs(self):
        repo_root = Path(__file__).resolve().parents[1]
        with tempfile.TemporaryDirectory() as temp_dir:
            output_root = Path(temp_dir) / "projects"
            project = EpisodeProject(output_root / "episodes", "Checkpoint test")
            project.write_text("concept/selected_idea.txt", "A fictional test premise.")

            story = {
                "project_id": "resume-test",
                "working_title": "Checkpoint test",
                "fictional_premise": "A fictional test premise.",
                "protagonist": {"name_or_id": "person", "goal": "finish a task"},
                "story_beats": [
                    {"id": "b1", "event": "Start", "cause": "A reason", "consequence": "A change"},
                    {"id": "b2", "event": "Continue", "cause": "The change", "consequence": "A complication"},
                    {"id": "b3", "event": "Finish", "cause": "The complication", "consequence": "A payoff"},
                ],
                "ending": {"payoff": "The task loops back.", "setup_connection": "The first event set it up."},
                "script": [{"segment_id": "s1", "text": "This is a short test narration."}],
                "research_notes": [],
            }
            storyboard = {
                "project_id": "resume-test",
                "canvas": {"width": 1080, "height": 1920, "fps": 24, "aspect_ratio": "9:16"},
                "shots": [{
                    "shot_id": "shot-1",
                    "start_seconds": 0,
                    "end_seconds": 2,
                    "narration_segment_ids": ["s1"],
                    "location": "studio",
                    "action": "A character points at a chart.",
                    "camera": {},
                    "asset_ids": ["person"],
                }],
            }
            production = {
                "visual_direction": "Simple test art direction.",
                "reusable_assets": [{
                    "asset_id": "person",
                    "description": "A simple person icon.",
                    "construction_method": "SVG",
                    "visual_details": "Circle head and body.",
                }],
                "shot_implementation": [{
                    "shot_id": "shot-1",
                    "background": "#101827",
                    "layers": [{
                        "asset_id": "person",
                        "x": 0.5,
                        "y": 0.5,
                        "width": 0.3,
                        "height": 0.3,
                        "entry_animation": "pop",
                        "ongoing_motion": "none",
                    }],
                    "camera_motion": "static",
                    "transition": "cut",
                }],
                "audio_direction": {
                    "narration_delivery": "clear",
                    "music_character": "none",
                    "sound_effects": [],
                },
                "render_notes": [],
            }
            vector_assets = {
                "assets": [{
                    "asset_id": "person",
                    "description": "A simple person icon.",
                    "svg_markup": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><circle cx="256" cy="120" r="70"/></svg>',
                }]
            }

            for relative_path, value in (
                ("story/draft_story.json", story),
                ("story/scripted_story.json", story),
                ("story/final_story.json", story),
                ("storyboard/storyboard.json", storyboard),
                ("production/production_plan.json", production),
                ("assets/vector_assets.json", vector_assets),
            ):
                project.write_json(relative_path, value)

            studio = StudioPipeline(
                runtime=RuntimeThatMustNotRun(),
                repo_root=repo_root,
                output_root=output_root,
            )
            with contextlib.redirect_stdout(io.StringIO()):
                resumed = studio.resume_episode(project.root)

            self.assertEqual(resumed.root, project.root)
            self.assertEqual(resumed.manifest["status"], "creative_package_ready")
            self.assertTrue((project.root / "assets/person.svg").is_file())
            for stage in (
                "story_draft",
                "scriptwriting",
                "story_revision",
                "storyboard",
                "production_plan",
                "vector_assets",
            ):
                self.assertIn(stage, resumed.manifest["completed_stages"])


if __name__ == "__main__":
    unittest.main()
