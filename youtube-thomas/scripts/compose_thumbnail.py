"""Compose original cutouts, generated assets and centered editable text from JSON.

python compose_thumbnail.py layout.json --out outputs/thumbnail.png
Paths in JSON resolve relative to that JSON. Layers render in listed order, then
text groups. For a globe over a palm, list the portrait BEFORE the globe.
No AI calls, face generation, retouching, or source-file mutations occur here.
"""
import argparse
import json
import sys
from pathlib import Path
from PIL import Image, ImageColor, ImageDraw, ImageFilter, ImageFont, PngImagePlugin


def resolve(root, path):
    path = Path(path)
    return path if path.is_absolute() else root / path


def font_for(root, spec):
    if spec.get('font'):
        return ImageFont.truetype(str(resolve(root, spec['font'])), spec['size'])
    for path in ('C:/Windows/Fonts/arialbd.ttf', '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'):
        if Path(path).is_file():
            return ImageFont.truetype(path, spec['size'])
    raise ValueError('Provide a real bold font file in each text line; no suitable local fallback was found.')


def ink_bounds(text, font):
    initial = font.getbbox(text)
    pad = max(16, font.size)
    offset = (pad-initial[0], pad-initial[1])
    mask = Image.new('L', (max(1, initial[2]-initial[0]+2*pad), max(1, initial[3]-initial[1]+2*pad)))
    ImageDraw.Draw(mask).text(offset, text, fill=255, font=font)
    bbox = mask.getbbox()
    if not bbox:
        raise ValueError('Text lines must contain visible characters.')
    return tuple(value-offset[index % 2] for index, value in enumerate(bbox))


def compose(config, root):
    size = tuple(config.get('size', [1920, 1080]))
    canvas = Image.new('RGBA', size, config.get('background_color', '#07090e'))
    if config.get('background'):
        background = Image.open(resolve(root, config['background'])).convert('RGBA')
        canvas.alpha_composite(background.resize(size, Image.Resampling.LANCZOS))
    geometry = []
    layers = config.get('layers', [])
    layer_ids = [spec.get('id', f'layer-{index}') for index,spec in enumerate(layers)]
    if len(layer_ids) != len(set(layer_ids)):
        raise ValueError('Layer IDs must be unique.')
    for index,spec in enumerate(layers):
        targets = spec.get('in_front_of', [])
        targets = [targets] if isinstance(targets,str) else targets
        for target in targets:
            if target not in layer_ids or layer_ids.index(target) >= index:
                raise ValueError(f'Layer {layer_ids[index]} must be listed AFTER {target} to render in front of it.')
    for index, spec in enumerate(layers):
        image = Image.open(resolve(root, spec['path'])).convert('RGBA')
        ow, oh = image.size
        if 'width' in spec and 'height' in spec:
            if abs(spec['width']/ow-spec['height']/oh) > 0.002:
                raise ValueError(f'Layer {index} would change source proportions. Supply one dimension or matching dimensions.')
        scale = spec.get('scale', spec['width']/ow if 'width' in spec else spec['height']/oh if 'height' in spec else 1.0)
        if scale <= 0:
            raise ValueError('Layer scale must be positive.')
        image = image.resize((max(1, round(ow*scale)), max(1, round(oh*scale))), Image.Resampling.LANCZOS)
        xy = tuple(round(spec.get(axis, 0)) for axis in ('x', 'y'))
        if spec.get('glow'):
            glow_spec = spec['glow']
            alpha = Image.new('L', size)
            alpha.paste(image.getchannel('A'), xy)
            alpha = alpha.filter(ImageFilter.GaussianBlur(glow_spec.get('radius', 20)))
            opacity = max(0, min(1, glow_spec.get('opacity', 0.2)))
            alpha = alpha.point(lambda value: round(value*opacity))
            glow = Image.new('RGBA', size, ImageColor.getrgb(glow_spec.get('color', '#12b6ff'))+(0,))
            glow.putalpha(alpha)
            canvas.alpha_composite(glow)
        canvas.alpha_composite(image, xy)
        geometry.append({'id': spec.get('id', f'layer-{index}'), 'z': index, 'x': xy[0], 'y': xy[1],
                         'width': image.width, 'height': image.height})
    draw = ImageDraw.Draw(canvas)
    for gi, group in enumerate(config.get('text_groups', [])):
        cx, top = float(group['center_x']), float(group['top'])
        for li, line in enumerate(group['lines']):
            font = font_for(root, line)
            bounds = ink_bounds(line['text'], font)
            width, height = bounds[2]-bounds[0], bounds[3]-bounds[1]
            banner = line.get('banner')
            px, py = (float(banner.get('pad_x', 30)), float(banner.get('pad_y', 16))) if banner else (0, 0)
            if banner:
                bx = (round(cx-width/2-px), round(top), round(cx+width/2+px), round(top+height+2*py))
                if bx[0]<0 or bx[1]<0 or bx[2]>size[0] or bx[3]>size[1]:
                    raise ValueError(f'Text group {gi} banner would be cropped. Reposition it or reduce the type size.')
                draw.rectangle(bx, fill=banner['fill'])
                geometry.append({'id': f'text-{gi}-{li}-banner', 'bounds': list(bx), 'center_x': cx})
            x, y = cx-(bounds[0]+bounds[2])/2, top+py-bounds[1]
            if x+bounds[0]<0 or y+bounds[1]<0 or x+bounds[2]>size[0] or y+bounds[3]>size[1]:
                raise ValueError(f'Text group {gi} line {li} would be cropped. Reposition it or reduce the type size.')
            if line.get('shadow'):
                shadow = line['shadow']
                draw.text((x+shadow.get('dx', 2), y+shadow.get('dy', 3)), line['text'], font=font,
                          fill=shadow.get('fill', '#302522'))
            draw.text((x, y), line['text'], font=font, fill=line.get('fill', '#ffffff'))
            geometry.append({'id': f'text-{gi}-{li}', 'text': line['text'], 'center_x': cx,
                             'ink_bounds': [x+bounds[0], y+bounds[1], x+bounds[2], y+bounds[3]]})
            top += height+2*py+line.get('gap_after', 24)
    return canvas.convert('RGB'), geometry


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('config', type=Path)
    parser.add_argument('--out', type=Path, required=True)
    args = parser.parse_args()
    config = json.loads(args.config.read_text(encoding='utf-8-sig'))
    image, geometry = compose(config, args.config.resolve().parent)
    args.out.parent.mkdir(parents=True, exist_ok=True)
    meta = PngImagePlugin.PngInfo()
    meta.add_text('Composition', json.dumps(geometry, ensure_ascii=False))
    image.save(args.out, format='PNG', optimize=True, compress_level=9, pnginfo=meta)
    image.resize((320, round(320*image.height/image.width)), Image.Resampling.LANCZOS).save(args.out.with_name(args.out.stem+'-320.png'))
    args.out.with_suffix('.layout.json').write_text(json.dumps(geometry, ensure_ascii=False, indent=2), encoding='utf-8')
    print(f'Saved {args.out.resolve()} {image.size}, {args.out.stat().st_size} bytes; small preview and geometry report included.')


if __name__ == '__main__':
    try:
        main()
    except (OSError, ValueError, KeyError, TypeError) as exc:
        print(f'Composition failed: {exc}', file=sys.stderr)
        sys.exit(1)
