"""3D Spatial Card Compositor for 9:16 Short-Form Video Pipelines."""

import math
import numpy as np
import cv2
from PIL import Image, ImageDraw, ImageFont


def fit_cover(im: Image.Image, target_w: int, target_h: int) -> Image.Image:
    """Center-crop an image to target dimensions using Lanczos resampling without aspect distortion."""
    w, h = im.size
    ratio = max(target_w / w, target_h / h)
    nw, nh = int(round(w * ratio)), int(round(h * ratio))
    resized = im.resize((nw, nh), Image.Resampling.LANCZOS)
    left = (nw - target_w) // 2
    top = (nh - target_h) // 2
    return resized.crop((left, top, left + target_w, top + target_h))


def warp_perspective_3d(
    img_rgba: np.ndarray,
    rot_x_deg: float,
    rot_y_deg: float,
    rot_z_deg: float = 0.0,
    focal_length: float = 1600.0,
) -> np.ndarray:
    """Project an RGBA card in 3D space using Euler rotation matrices and Lanczos-4 homography."""
    h, w = img_rgba.shape[:2]
    rx, ry, rz = map(math.radians, (rot_x_deg, rot_y_deg, rot_z_deg))

    rx_m = np.array([[1, 0, 0], [0, math.cos(rx), -math.sin(rx)], [0, math.sin(rx), math.cos(rx)]])
    ry_m = np.array([[math.cos(ry), 0, math.sin(ry)], [0, 1, 0], [-math.sin(ry), 0, math.cos(ry)]])
    rz_m = np.array([[math.cos(rz), -math.sin(rz), 0], [math.sin(rz), math.cos(rz), 0], [0, 0, 1]])
    rot = rz_m @ ry_m @ rx_m

    pts3d = np.array([[-w / 2, -h / 2, 0], [w / 2, -h / 2, 0], [w / 2, h / 2, 0], [-w / 2, h / 2, 0]], dtype=np.float32)
    rotated = pts3d @ rot.T
    z = rotated[:, 2] + focal_length
    proj_x = (rotated[:, 0] * focal_length / z) + w / 2
    proj_y = (rotated[:, 1] * focal_length / z) + h / 2

    dst_pts = np.float32(list(zip(proj_x, proj_y)))
    src_pts = np.float32([[0, 0], [w, 0], [w, h], [0, h]])
    matrix = cv2.getPerspectiveTransform(src_pts, dst_pts)
    return cv2.warpPerspective(
        img_rgba,
        matrix,
        (w, h),
        flags=cv2.INTER_LANCZOS4,
        borderMode=cv2.BORDER_CONSTANT,
        borderValue=(0, 0, 0, 0),
    )


def make_floating_card(
    inner_im: Image.Image,
    title: str,
    subtitle: str | None = None,
    category: str = "BREAKING",
) -> Image.Image:
    """Render a frosted glassmorphic RGBA news card ready for 3D perspective warping."""
    card_w, card_h = 960, 1020
    card = Image.new("RGBA", (card_w, card_h), (0, 0, 0, 0))
    draw = ImageDraw.Draw(card)
    font = ImageFont.load_default()

    draw.rounded_rectangle([0, 0, card_w, card_h], radius=36, fill=(13, 17, 26, 235), outline=(255, 255, 255, 70), width=2)
    pill_w, pill_h = 420, 48
    px, py = (card_w - pill_w) // 2, 28
    draw.rounded_rectangle([px, py, px + pill_w, py + pill_h], radius=24, fill=(22, 28, 42, 250), outline=(255, 215, 0, 190), width=2)
    draw.text((card_w // 2, py + pill_h // 2), category, font=font, fill=(255, 215, 0), anchor="mm")

    fw, fh, fx, fy = 900, 700, 30, 100
    framed = fit_cover(inner_im.convert("RGB"), fw, fh)
    mask = Image.new("L", (fw, fh), 0)
    ImageDraw.Draw(mask).rounded_rectangle([0, 0, fw, fh], radius=26, fill=255)
    card.paste(framed, (fx, fy), mask)

    ty_w, ty_h, tx, ty = 900, 150, 30, fy + fh + 24
    draw.rounded_rectangle([tx, ty, tx + ty_w, ty + ty_h], radius=20, fill=(16, 21, 32, 245), outline=(255, 255, 255, 30), width=1)
    draw.text((card_w // 2, ty + 55), title, font=font, fill=(255, 255, 255), anchor="mm")
    if subtitle:
        draw.text((card_w // 2, ty + 100), subtitle, font=font, fill=(185, 205, 230), anchor="mm")
    return card
