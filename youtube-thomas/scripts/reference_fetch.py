"""Collect public YouTube design references or one source video's metadata.

Examples:
  python reference_fetch.py --channel https://www.youtube.com/@thomasbssh --out work/references --limit 16
  python reference_fetch.py --video https://youtu.be/L0Xf2CyZur0 --out work/source-video
No account, cookies, API credentials, video downloads, or write actions are used.
"""
import argparse
import io
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import parse_qs, urlparse
from urllib.request import Request, urlopen

from PIL import Image, ImageDraw, ImageFont, ImageOps

AGENT = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/131.0 Safari/537.36'


def download(url):
    request = Request(url, headers={'User-Agent': AGENT, 'Accept-Language': 'fr,en;q=0.8'})
    with urlopen(request, timeout=35) as response:
        return response.read()


def embedded_json(html, variable):
    match = re.search(r'(?:var\s+)?' + re.escape(variable) + r'\s*=\s*', html)
    if not match:
        raise ValueError(f'{variable} not found. The public page may have changed or require browser access.')
    return json.JSONDecoder().raw_decode(html[match.end():])[0]


def channel_videos(data):
    result, seen = [], set()
    def add(video_id, title, thumbs):
        if not video_id or video_id in seen or not re.fullmatch(r'[\w-]{11}', video_id):
            return
        seen.add(video_id)
        result.append({'id': video_id, 'title': title, 'url': f'https://www.youtube.com/watch?v={video_id}',
                       'thumbnail_candidates': [t['url'] for t in thumbs if t.get('url')]})
    def walk(node):
        if isinstance(node, dict):
            old = node.get('videoRenderer', {})
            if old:
                title = old.get('title', {})
                add(old.get('videoId'), title.get('simpleText') or ''.join(r.get('text', '') for r in title.get('runs', [])),
                    old.get('thumbnail', {}).get('thumbnails', []))
            new = node.get('lockupViewModel', {})
            if new.get('contentType') == 'LOCKUP_CONTENT_TYPE_VIDEO':
                add(new.get('contentId'), new.get('metadata', {}).get('lockupMetadataViewModel', {}).get('title', {}).get('content', ''),
                    new.get('contentImage', {}).get('thumbnailViewModel', {}).get('image', {}).get('sources', []))
            for value in node.values():
                walk(value)
        elif isinstance(node, list):
            for value in node:
                walk(value)
    walk(data)
    return result


def video_id(value):
    if re.fullmatch(r'[\w-]{11}', value):
        return value
    parsed = urlparse(value)
    if parsed.hostname in ('youtu.be', 'www.youtu.be'):
        candidate = parsed.path.strip('/').split('/')[0]
    elif parsed.hostname in ('youtube.com', 'www.youtube.com', 'm.youtube.com'):
        candidate = parse_qs(parsed.query).get('v', [''])[0]
        if not candidate and parsed.path.startswith(('/shorts/', '/embed/')):
            candidate = parsed.path.split('/')[2]
    else:
        candidate = ''
    if not re.fullmatch(r'[\w-]{11}', candidate):
        raise ValueError('Provide a valid public YouTube video URL or 11-character video ID.')
    return candidate


def save_thumbnail(item, out):
    vid = item['id']
    candidates = [f'https://i.ytimg.com/vi/{vid}/maxresdefault.jpg',
                  f'https://i.ytimg.com/vi/{vid}/hq720.jpg']
    candidates.extend(candidate if isinstance(candidate,str) else candidate['url']
                      for candidate in reversed(item.get('thumbnail_candidates', [])))
    for url in dict.fromkeys(candidates):
        try:
            image = Image.open(io.BytesIO(download(url))).convert('RGB')
            if image.width < 300:
                continue
            filename = f'{vid}.jpg'
            image.save(out / filename, quality=94)
            item.update(thumbnail_file=filename, thumbnail_url=url, width=image.width, height=image.height)
            item.pop('thumbnail_candidates', None)
            return
        except (HTTPError, URLError, OSError, TimeoutError):
            continue
    raise ValueError(f'Could not retrieve a usable thumbnail for {vid}.')


def contact_sheet(items, out):
    columns, tw, th, label = 4, 320, 180, 42
    rows = (len(items) + columns - 1) // columns
    sheet = Image.new('RGB', (columns * tw, rows * (th + label)), '#10151d')
    draw = ImageDraw.Draw(sheet)
    try:
        font = ImageFont.truetype('C:/Windows/Fonts/arial.ttf', 13)
    except OSError:
        font = ImageFont.load_default()
    for index, item in enumerate(items):
        px, py = index % columns * tw, index // columns * (th + label)
        image = Image.open(out / item['thumbnail_file']).convert('RGB')
        sheet.paste(ImageOps.fit(image, (tw, th), method=Image.Resampling.LANCZOS), (px, py))
        title = f'{index+1:02}  {item["title"]}'
        lines, current = [], ''
        for word in title.split():
            candidate = f'{current} {word}'.strip()
            if draw.textlength(candidate, font=font) > tw - 12 and current:
                lines.append(current)
                current = word
            else:
                current = candidate
        lines.append(current)
        for line_index, line in enumerate(lines[:2]):
            draw.text((px+6, py+th+3+line_index*17), line, font=font, fill='#f1f5f9')
    sheet.save(out / 'contact-sheet.jpg', quality=95)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument('--channel')
    mode.add_argument('--video')
    parser.add_argument('--out', type=Path, required=True)
    parser.add_argument('--limit', type=int, default=16)
    parser.add_argument('--html', type=Path, help='Optional already-downloaded public HTML for reproducible parsing.')
    args = parser.parse_args()
    if not 1 <= args.limit <= 30:
        parser.error('--limit must be between 1 and 30; this is a bounded visual sample, not an archive.')
    out = args.out.resolve()
    out.mkdir(parents=True, exist_ok=True)
    fetched_at = datetime.now(timezone.utc).isoformat()
    if args.channel:
        parsed = urlparse(args.channel)
        if parsed.hostname not in ('www.youtube.com', 'youtube.com', 'm.youtube.com'):
            parser.error('--channel must be a public youtube.com channel URL.')
        url = args.channel.rstrip('/')
        if not url.endswith('/videos'):
            url += '/videos'
        html = args.html.read_text(encoding='utf-8') if args.html else download(url).decode('utf-8')
        data = embedded_json(html, 'ytInitialData')
        channel = data.get('metadata', {}).get('channelMetadataRenderer', {})
        items = channel_videos(data)[:args.limit]
        if not items:
            raise ValueError('No public video cards found; use browser inspection rather than inventing channel data.')
        for item in items:
            save_thumbnail(item, out)
        manifest = {'channel_url': args.channel, 'channel_title': channel.get('title'),
                    'channel_id': channel.get('externalId'), 'retrieved_at_utc': fetched_at,
                    'scope': 'Bounded sample from the public Videos page, not a complete archive or a performance ranking.',
                    'videos': items}
        contact_sheet(items, out)
    else:
        vid = video_id(args.video)
        url = f'https://www.youtube.com/watch?v={vid}'
        html = args.html.read_text(encoding='utf-8') if args.html else download(url).decode('utf-8')
        data = embedded_json(html, 'ytInitialPlayerResponse')
        detail = data.get('videoDetails', {})
        if detail.get('videoId') != vid:
            raise ValueError('The public page did not provide metadata for the requested video.')
        item = {'id': vid, 'url': url, 'title': detail.get('title', ''), 'author': detail.get('author', ''),
                'channel_id': detail.get('channelId'), 'description': detail.get('shortDescription', ''),
                'thumbnail_candidates': detail.get('thumbnail', {}).get('thumbnails', [])}
        save_thumbnail(item, out)
        manifest = {'retrieved_at_utc': fetched_at, 'video': item,
                    'scope': 'Public title, description and thumbnail only; not proof of what the user recorded.'}
    path = out / 'manifest.json'
    path.write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding='utf-8')
    print(json.dumps({'manifest': str(path), 'count': len(manifest.get('videos', [manifest.get('video')])),
                      'contact_sheet': str(out/'contact-sheet.jpg') if args.channel else None}, ensure_ascii=True))


if __name__ == '__main__':
    try:
        main()
    except (ValueError, OSError, HTTPError, URLError, TimeoutError) as exc:
        print(f'Reference collection failed: {exc}', file=sys.stderr)
        sys.exit(1)
