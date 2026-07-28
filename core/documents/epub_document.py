import json

import pymupdf as fitz

from core.config import TARGET_HEIGHT, TARGET_WIDTH
from core.documents.base import BaseDocument


class EpubDocument(BaseDocument):
    DEFAULT_FONT_SIZE = 12
    DEFAULT_MARGIN = 24
    FONT_SIZE_STEPS = [8, 9, 10, 11, 12, 14, 16, 18, 20, 24, 28, 32]
    MARGIN_STEPS = [0, 8, 16, 24, 32, 48, 64]

    def _project_root(self):
        return self.document_path.parents[2]

    def _state_dir(self):
        state_dir = self._project_root() / "state"
        state_dir.mkdir(parents=True, exist_ok=True)
        return state_dir

    def _settings_path(self):
        return self._state_dir() / "epub_layout_settings.json"

    def _book_key(self):
        return str(self.document_path.relative_to(self._project_root()))

    def _load_all_layout_settings(self):
        settings_path = self._settings_path()
        if not settings_path.exists():
            return {}

        try:
            with settings_path.open("r", encoding="utf-8") as handle:
                data = json.load(handle)
            return data if isinstance(data, dict) else {}
        except Exception:
            return {}

    def _save_all_layout_settings(self, data):
        settings_path = self._settings_path()
        with settings_path.open("w", encoding="utf-8") as handle:
            json.dump(data, handle, ensure_ascii=False, indent=2)

    def get_layout_settings(self):
        data = self._load_all_layout_settings()
        entry = data.get(self._book_key(), {})

        font_size = entry.get("font_size", self.DEFAULT_FONT_SIZE)
        margin = entry.get("margin", self.DEFAULT_MARGIN)

        try:
            font_size = int(font_size)
        except Exception:
            font_size = self.DEFAULT_FONT_SIZE

        try:
            margin = int(margin)
        except Exception:
            margin = self.DEFAULT_MARGIN

        font_size = max(6, font_size)
        margin = max(0, margin)

        return {
            "font_size": font_size,
            "margin": margin,
        }

    def update_layout_settings(self, font_size=None, margin=None):
        current = self.get_layout_settings()

        if font_size is not None:
            current["font_size"] = max(6, int(font_size))

        if margin is not None:
            current["margin"] = max(0, int(margin))

        data = self._load_all_layout_settings()
        data[self._book_key()] = current
        self._save_all_layout_settings(data)

        return current

    def _nearest_step(self, value, steps, fallback):
        if not steps:
            return fallback
        return min(steps, key=lambda step: abs(step - value))

    def _step_value(self, current, steps, direction):
        if not steps:
            return current

        normalized = self._nearest_step(int(current), steps, steps[0])
        index = steps.index(normalized)
        next_index = max(0, min(len(steps) - 1, index + direction))
        return steps[next_index]

    def step_layout_settings(self, font_direction=0, margin_direction=0):
        current = self.get_layout_settings()
        new_font_size = current["font_size"]
        new_margin = current["margin"]

        if font_direction:
            new_font_size = self._step_value(
                current["font_size"], self.FONT_SIZE_STEPS, font_direction
            )

        if margin_direction:
            new_margin = self._step_value(
                current["margin"], self.MARGIN_STEPS, margin_direction
            )

        return self.update_layout_settings(
            font_size=new_font_size,
            margin=new_margin,
        )

    def _apply_layout(self, doc, target_width=None, target_height=None):
        if not getattr(doc, "is_reflowable", False):
            return self.get_layout_settings()

        settings = self.get_layout_settings()
        font_size = settings["font_size"]
        margin = settings["margin"]

        width = int(target_width or TARGET_WIDTH)
        height = int(target_height or TARGET_HEIGHT)

        usable_width = max(200, width - (margin * 2))
        usable_height = max(200, height - (margin * 2))

        doc.layout(width=usable_width, height=usable_height, fontsize=font_size)
        return settings

    def get_total_pages(self):
        if not self.document_path.exists():
            raise ValueError(f"File not found: {self.document_path}")

        try:
            with fitz.open(self.document_path) as doc:
                self._apply_layout(doc, TARGET_WIDTH, TARGET_HEIGHT)
                if doc.page_count < 1:
                    raise ValueError("EPUB has no pages.")
                return doc.page_count
        except ValueError:
            raise
        except Exception as e:
            raise ValueError(f"Cannot open EPUB: {e}")

    def render_page_dpi(self, page_number, dpi):
        with fitz.open(self.document_path) as doc:
            settings = self._apply_layout(doc, TARGET_WIDTH, TARGET_HEIGHT)
            page = doc.load_page(page_number - 1)
            pix = page.get_pixmap(
                dpi=dpi,
                colorspace=fitz.csGRAY,
                alpha=False,
            )

            output_path = self.cache_dir / f"page_{page_number:04d}_{dpi}dpi.png"
            pix.save(output_path)

            return {
                "output_path": output_path,
                "width": pix.width,
                "height": pix.height,
                "mode": "DPI render",
                "extra": {
                    "dpi": dpi,
                    "font_size": settings["font_size"],
                    "margin": settings["margin"],
                },
            }

    def render_page_fitted(self, page_number, target_width, target_height):
        with fitz.open(self.document_path) as doc:
            settings = self._apply_layout(doc, target_width, target_height)
            page = doc.load_page(page_number - 1)
            page_rect = page.rect

            scale_x = target_width / page_rect.width
            scale_y = target_height / page_rect.height
            scale = min(scale_x, scale_y)

            matrix = fitz.Matrix(scale, scale)

            pix = page.get_pixmap(
                matrix=matrix,
                colorspace=fitz.csGRAY,
                alpha=False,
            )

            output_path = self.cache_dir / (
                f"page_{page_number:04d}_fit_{target_width}x{target_height}.png"
            )
            pix.save(output_path)

            return {
                "output_path": output_path,
                "width": pix.width,
                "height": pix.height,
                "mode": "fitted render",
                "extra": {
                    "scale": scale,
                    "target_width": target_width,
                    "target_height": target_height,
                    "font_size": settings["font_size"],
                    "margin": settings["margin"],
                },
            }