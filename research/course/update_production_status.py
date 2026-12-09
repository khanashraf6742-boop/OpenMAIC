#!/usr/bin/env python3
"""Recompute media-production status from files actually present on disk.

Planned WAV clips are not evidence of generated audio. A clip counts only when
its WAV exists and can be opened with a non-empty audio stream. Video counts
only when a non-empty MP4 exists in the episode directory.
"""
from __future__ import annotations

import json
import wave
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def read(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


def write(path: Path, value) -> None:
    path.write_text(json.dumps(value, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def valid_wav(path: Path) -> bool:
    try:
        with wave.open(str(path), "rb") as wav:
            return wav.getnframes() > 0 and wav.getframerate() > 0 and wav.getnchannels() > 0
    except (wave.Error, EOFError, OSError):
        return False


def main() -> None:
    plan = read(ROOT / "episode_plan.json")
    manifest = read(ROOT / "course_manifest.json")
    rows = []
    total_required = 0
    total_generated = 0
    total_videos = 0

    for entry in plan:
        eid = entry["episode_id"]
        folder = ROOT / "episodes" / eid
        ep_path = folder / "episode.json"
        audio_path = folder / "audio_plan.json"
        ep = read(ep_path)
        clips = read(audio_path)
        generated = 0
        invalid = []
        for clip in clips:
            media = folder / clip.get("file", "")
            if not media.exists():
                clip["status"] = "pending"
            elif valid_wav(media):
                clip["status"] = "generated"
                generated += 1
            else:
                clip["status"] = "invalid"
                invalid.append(clip.get("file", ""))
        videos = sorted(folder.glob("*.mp4"))
        valid_videos = [p for p in videos if p.stat().st_size > 1024]
        total_required += len(clips)
        total_generated += generated
        total_videos += len(valid_videos)

        if generated == len(clips) and len(valid_videos) == 1:
            production_status = "audio_video_complete"
        elif generated or valid_videos:
            production_status = "partial_media_generated"
        else:
            production_status = "text_complete_audio_video_pending"
        for target in (entry, ep):
            target["required_audio_clips"] = len(clips)
            target["generated_audio_clips"] = generated
            target["rendered_videos"] = len(valid_videos)
            target["production_status"] = production_status
            if invalid:
                target["invalid_audio_files"] = invalid
        write(ep_path, ep)
        write(audio_path, clips)
        rows.append({"episode_id": eid, "required_audio_clips": len(clips), "generated_audio_clips": generated,
                     "rendered_videos": len(valid_videos), "production_status": production_status,
                     "invalid_audio_files": invalid})

    if total_generated == total_required and total_videos == len(plan):
        status = "audio_video_complete"
    elif total_generated == 0 and total_videos == 0:
        status = "text_packages_complete_audio_video_pending"
    else:
        status = "partial_media_generated"

    stats = {
        "episodes": len(plan),
        "slides": sum(e.get("slide_count", 0) for e in plan),
        "required_audio_clips": total_required,
        "narration_words": sum(e.get("narration_words", 0) for e in plan),
        "estimated_hours": round(sum(e.get("estimated_seconds", 0) for e in plan) / 3600, 2),
        "knowledge_checks": sum(len(read(ROOT / "episodes" / e["episode_id"] / "quiz.json")) for e in plan),
        "generated_audio_clips": total_generated,
        "rendered_videos": total_videos,
        "status": status,
    }
    write(ROOT / "production_stats.json", stats)
    write(ROOT / "episode_plan.json", plan)
    manifest["episodes"] = plan
    manifest["production"] = stats
    write(ROOT / "course_manifest.json", manifest)

    lines = ["# Production status", "", f"**Overall:** `{status}`", "",
             "Counts are derived from files on disk. Planned clips are not counted as generated audio.", "",
             "| Episode | Required WAV clips | Valid WAV clips | MP4 videos | Status |", "|---|---:|---:|---:|---|"]
    for row in rows:
        lines.append(f"| {row['episode_id']} | {row['required_audio_clips']} | {row['generated_audio_clips']} | {row['rendered_videos']} | {row['production_status']} |")
    lines += ["", f"**Totals:** {total_generated}/{total_required} valid WAV clips; {total_videos}/{len(plan)} MP4 videos.", "",
              "Audio rights/voice consent must be resolved before publication. No commercial or unrestricted licence is implied by a pending plan.", ""]
    (ROOT / "PRODUCTION_STATUS.md").write_text("\n".join(lines), encoding="utf-8")
    print(json.dumps(stats, indent=2))


if __name__ == "__main__":
    main()
