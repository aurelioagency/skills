"""Extract an original photograph without synthesizing the person.

python extract_photo.py input.HEIC --out work/person.png [--mask work/mask.png]
Pillow is required; HEIC needs pillow-heif. Automatic alpha extraction needs rembg
and the selected model. An existing original-size mask can be supplied instead.
"""
import argparse
import sys
from pathlib import Path
from PIL import Image, ImageOps


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('source', type=Path)
    parser.add_argument('--out', type=Path, required=True)
    parser.add_argument('--mask', type=Path)
    parser.add_argument('--model', default='birefnet-general-lite')
    args = parser.parse_args()
    if args.source.suffix.lower() in ('.heic', '.heif'):
        try:
            from pillow_heif import register_heif_opener
            register_heif_opener()
        except ImportError as exc:
            raise RuntimeError('HEIC decoding needs pillow-heif, or convert the original to PNG first.') from exc
    with Image.open(args.source) as image:
        original = ImageOps.exif_transpose(image).convert('RGB')
        original.load()
    if args.mask:
        mask = Image.open(args.mask).convert('L')
    else:
        try:
            from rembg import new_session, remove
        except ImportError as exc:
            raise RuntimeError('Automatic extraction needs rembg; alternatively supply an original-size --mask.') from exc
        session = new_session(args.model, providers=['CPUExecutionProvider'])
        mask = remove(original, session=session, only_mask=True)
    if mask.size != original.size:
        raise ValueError(f'Mask {mask.size} does not match oriented source {original.size}. Do not stretch it silently.')
    result = original.convert('RGBA')
    result.putalpha(mask)
    if result.convert('RGB').tobytes() != original.tobytes():
        raise AssertionError('Original RGB pixels changed during alpha extraction.')
    args.out.parent.mkdir(parents=True, exist_ok=True)
    result.save(args.out, format='PNG')
    mask.save(args.out.with_name(args.out.stem + '-mask.png'))
    print(f'Saved {args.out.resolve()} at {result.size}; original oriented RGB retained.')


if __name__ == '__main__':
    try:
        main()
    except (OSError, ValueError, RuntimeError) as exc:
        print(f'Photo extraction failed: {exc}', file=sys.stderr)
        sys.exit(1)
