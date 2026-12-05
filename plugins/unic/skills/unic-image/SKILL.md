---
name: unic-image
description: Everyday image editing and retouching for office work. Use for resizing, cropping, rotating, fixing brightness/contrast/sharpness, converting formats (PNG/JPG/WebP/PDF), compressing to a size limit, adding watermark/padding, white background for ID/product photos, preparing images for Word/PPT/web/email, screenshots cleanup, and basic photo/banner/avatar edits. Uses Pillow, macOS sips, ffmpeg — no extra installs.
triggers: ["ảnh", "hình ảnh", "chỉnh sửa ảnh", "sửa ảnh", "edit ảnh", "cắt ảnh", "resize", "đổi kích thước", "nén ảnh", "giảm dung lượng", "xoay ảnh", "watermark", "logo", "ảnh thẻ", "nền trắng", "image", "photo", "crop", "compress", "png", "jpg", "webp"]
---

# UNIC Image Skill

Fast, safe image editing for office users. For *creating* new visuals/posters → `canvas-design`; for UI mockups → `uiux` / `frontend-design`.

## Rules
1. **Never overwrite the original.** Output to a new file (`name_edited.jpg`, `name_1280.png`); the tool refuses same in/out path.
2. **Check first**: `imgtool.py info <file>` (size, mode, KB), and *look* at the image (Read it) before and after editing. Never describe an image you did not view.
3. **Pick the right target** (ask only if unclear):
   | Use | Size | Format |
   |---|---|---|
   | Email / Zalo | long side ≤ 1600, ≤ 300 KB | JPG q75–85 |
   | Word / PPT | width 1280–1920 | PNG (graphics) / JPG (photos) |
   | Web | width 1200–1600, ≤ 200 KB | WebP/JPG |
   | Document upload (CCCD, hồ sơ) | follow the portal's limit, usually ≤ 500 KB | JPG |
   | Print | ≥ 300 dpi at final size | PNG/PDF |
4. **Keep aspect ratio** unless told otherwise; use `fit` (letterbox) rather than stretching.
5. **Honest retouching only**: brightness/contrast/sharpen/crop/background/cleanup. Do not alter ID/legal/evidence images in a way that changes their content; do not fabricate or remove people/text from documents. Decline deceptive edits (fake documents, altered receipts).
6. Private images (ID cards, faces, documents) stay local — never upload to online tools.

## Tool (local, stdlib + Pillow)
`python3 plugins/unic/skills/unic-image/scripts/imgtool.py <cmd> <in> <out> [opts]`

| Task | Command |
|---|---|
| Info | `info in.jpg` |
| Resize to width | `resize in.png out.png --width 1280` |
| Exact size, no stretch | `fit in.jpg out.jpg --width 1920 --height 1080 --bg white` |
| Crop to ratio (center) | `crop in.jpg out.jpg --ratio 16:9` · `--ratio 3:4` for ảnh thẻ |
| Crop by pixels | `crop in.jpg out.jpg --box 100,50,900,700` |
| Rotate | `rotate in.jpg out.jpg --deg 90` |
| Brighten / contrast / sharpen | `enhance in.jpg out.jpg --brightness 1.1 --contrast 1.15 --sharp 1.3` |
| Convert | `convert in.png out.jpg` · `out.webp` · `out.pdf` |
| Compress to limit | `compress in.jpg out.jpg --max-kb 300` |
| Watermark | `watermark in.jpg out.jpg --text "CONFIDENTIAL" --opacity 90 --pos br` |
| White background | `bg-white in.png out.jpg` |
| Padding / border | `pad in.png out.png --px 40 --bg white` |

macOS fallbacks: `sips -Z 1600 in.jpg --out out.jpg` (long side), `sips -s format jpeg in.png --out out.jpg`. Video frame/GIF: `ffmpeg`.

## Workflow
1. Identify goal + destination (see table) → choose ops.
2. `info` → view original → run commands on a copy → view result.
3. Verify: dimensions, KB limit met, no distortion, text still sharp, correct orientation (EXIF handled).
4. Reply: output path(s), before→after (size/KB), what changed, anything you could not do.

## Out of scope / limits
Pillow does not do AI background removal, face retouching, generative fill, or OCR. If asked, say so and propose: manual crop/white-bg for simple cases, or ask the user to use a dedicated tool; never pretend.
