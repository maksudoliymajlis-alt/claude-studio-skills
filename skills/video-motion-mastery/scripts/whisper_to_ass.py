"""Convert word-level Whisper JSON timestamps into 1080x1920 kinetic ASS subtitles."""

import argparse
import json

ASS_HEADER = """[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: CleanSub,Montserrat ExtraBold,52,&H00FFFFFF,&H000000FF,&H00000000,&H80000000,-1,0,0,0,100,100,0,0,1,4,2,2,70,70,320,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""


def fmt_ass_time(seconds: float) -> str:
    h = int(seconds // 3600)
    m = int((seconds % 3600) // 60)
    s = seconds % 60
    return f"{h}:{m:02d}:{s:05.2f}"


def words_to_ass(words: list[dict], burst_size: int = 3) -> str:
    out = [ASS_HEADER.rstrip()]
    for i in range(0, len(words), burst_size):
        chunk = words[i : i + burst_size]
        start = fmt_ass_time(float(chunk[0]["start"]))
        end = fmt_ass_time(float(chunk[-1]["end"]))
        text = " ".join(w["word"].strip() for w in chunk if w.get("word"))
        out.append(f"Dialogue: 0,{start},{end},CleanSub,,0,0,0,,{text}")
    return "\n".join(out) + "\n"


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Convert Whisper word JSON to 9:16 ASS subtitles")
    parser.add_argument("input_json", help="JSON file containing a list of {word, start, end} objects")
    parser.add_argument("output_ass", help="Destination .ass subtitle path")
    parser.add_argument("--burst", type=int, default=3, help="Words per subtitle burst (default: 3)")
    args = parser.parse_args()

    data = json.loads(open(args.input_json, encoding="utf-8").read())
    words_list = data.get("words", data) if isinstance(data, dict) else data
    open(args.output_ass, "w", encoding="utf-8").write(words_to_ass(words_list, args.burst))
