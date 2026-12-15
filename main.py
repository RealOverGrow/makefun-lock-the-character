#!/usr/bin/env python3
"""Write one <=1000-char reusable AI-video character-lock formula."""
import os

ENTRY = """LOCK TOVA(original):A verbatim only.
A='Tova,9,round face,3-freckle triangle L cheek,gap tooth,chin indigo bob L+2cm,amber eyes,4-head,mustard coat,teal scarf,red boots,brass key'
1 SHEET front/3-4/profile/full+smile/frown/surprise,white;pick master,crop face/full refs.Palette #1E2A78/#F2B705
2 SHOT '[A],[action/expr],[place+prop],[ECU/CU/MS/WS+move],soft light,flat 2D storybook --neg extra fingers,age/wardrobe/color change,text,photo' Ex:A runs,key up,lane,MS track-L,dawn
"""
ENTRY += """3 LOCK same model,seed4217(+1/shot),refs face.85/full.65,LoRA/adapter tova_v1.8 if avail,denoise.35-.45;wardrobe/prop/bg fixed/scene;last=next first frame,match eyeline;5s 9:16
4 VOICE 1 clone:girl alto 145wpm pitch+2st;lines≤12w/4s,.3s gaps;VO first,lip-sync vowels,blink/12f;amb-28dB,music-18 duck-6,SFX on action
5 QC reject no freckles/gap/coat/key,or drift;fix ref.9 denoise.3 seed+100.Deflicker,12→24fps,2x upscale last;1080x1920 H26416M AAC320k -14LUFS
FIX morph=lock camera;swap=A+neg;lip drift=resync,CU→MS"""


def main() -> None:
    text = ENTRY.strip()
    assert len(text) <= 1000, len(text)
    for token in ("SHEET", "SHOT", "--neg", "seed4217", "LoRA/adapter",
                  "wardrobe/prop/bg", "VOICE", "lip-sync", "amb-28dB",
                  "Deflicker", "upscale", "1080x1920", "FIX"):
        assert token in text, token
    out = os.environ.get("OUTPUT_DIR") or os.environ.get(
        "MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
