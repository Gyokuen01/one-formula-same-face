import os

TEXT = """SAME FACE:paste LOCK verbatim,change only [slots].
LOCK=MARA VOSS,34,long oval face,high cheekbones,narrow jaw,wide-set amber eyes,low straight thick brows,long narrow nose,small mouth/thin upper lip,freckled matte skin,mole below LEFT eye,widow's-peak,centre-part copper collarbone hair;matte gouache,ink contour,palette ONLY teal/ochre/rust/cream;warm 3200K key camera-left 45deg,teal fill right,amber rim right hair.
TEMPLATE:"[LOCK][SCENE=rainy tram][POSE=3/4 chin level][WARDROBE=rust coat][CAMERA=50mm waist-up];same seed+portrait face-ref,ref-weight high,denoise low.NEGATIVE new face,photoreal,mirrored mole,blue-purple,flash."
SCENES LOCK+:1 rainy tram,rust coat,ticket.2 teal bakery,cream apron,ochre loaf,profile.3 night ferry,teal scarf,windy hair,close-up.
CHECK:mole-left,freckles,amber wide-set eyes,widow's-peak,copper centre-part?4 colours?warm-left/teal-right/rim?5 fingers?Fail=reroll same seed,raise ref-weight,cut creeping colour,restate camera-left.Reuse:swap name/anchors.
"""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
