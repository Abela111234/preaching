from __future__ import annotations

import argparse
import json
import os
from pathlib import Path

from .config import StudioConfig
from .model import QwenRuntime
from .pipeline import StudioPipeline


def main() -> None:
    parser = argparse.ArgumentParser(description="Fictional Animation Studio")
    parser.add_argument("--repo", default=os.getenv("STUDIO_REPO_ROOT", "."))
    parser.add_argument("--output", default=os.getenv("STUDIO_OUTPUT_ROOT", "projects"))
    parser.add_argument("--model-repo", default=os.getenv("STUDIO_MODEL_ID"))
    parser.add_argument("--model-file", default=os.getenv("STUDIO_MODEL_FILE"))
    parser.add_argument("--seed", default="", help="Seed idea or story direction.")
    parser.add_argument("--episode-idea", default="", help="Develop this idea directly into a production package.")
    args = parser.parse_args()

    defaults = StudioConfig()
    config = StudioConfig(
        model_id=args.model_repo or defaults.model_id,
        model_filename=args.model_file or defaults.model_filename,
        output_root=Path(args.output),
    )
    runtime = QwenRuntime(
        model_id=config.model_id,
        model_filename=config.model_filename,
        cache_dir=str(config.cache_dir),
        n_ctx=config.n_ctx,
        n_gpu_layers=config.n_gpu_layers,
        n_threads=config.n_threads,
    ).load()
    studio = StudioPipeline(runtime, repo_root=args.repo, output_root=args.output, config=config)

    if args.episode_idea:
        project = studio.create_episode(args.episode_idea)
        final_video = studio.render_episode(project)
        print(f"Final draft: {final_video}")
    else:
        ideas = studio.generate_ideas(seed=args.seed)
        print(json.dumps(ideas, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
