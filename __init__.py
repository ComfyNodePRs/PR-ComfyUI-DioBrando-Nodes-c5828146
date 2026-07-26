"""ComfyUI-DioBrando-Nodes: Grok vision + URL image loader + VAE grid fix + SCAIL-2 Infinity.

Author: @diobrando0 (HuggingFace) / @workordie (Civitai)
Repo:   https://github.com/DanielBartolic/ComfyUI-DioBrando-Nodes
"""
import logging

from .grok_vision import GrokVisionAnalyze, GrokVisionAnalyzeURL
from .load_image_url import LoadImageFromURL
from .nyquist_notch import NyquistNotch

NODE_CLASS_MAPPINGS = {
    "GrokVisionAnalyze": GrokVisionAnalyze,
    "GrokVisionAnalyzeURL": GrokVisionAnalyzeURL,
    "LoadImageFromURL_DB": LoadImageFromURL,
    "NyquistNotch_DB": NyquistNotch,
}

NODE_DISPLAY_NAME_MAPPINGS = {
    "GrokVisionAnalyze": "Grok Vision Analyze (Image)",
    "GrokVisionAnalyzeURL": "Grok Vision Analyze (URL)",
    "LoadImageFromURL_DB": "Load Image From URL",
    "NyquistNotch_DB": "Nyquist Notch (2px VAE grid fix)",
}

# SCAIL-2 Infinity needs the SCAIL-2 nodes in ComfyUI core (added in PR #14373, merged
# 2026-06-09). On an older ComfyUI that import fails — register the rest of the pack
# anyway rather than taking every node down with it.
try:
    from .wan_scail_infinity import WanSCAILInfinity

    NODE_CLASS_MAPPINGS["WanSCAILInfinity"] = WanSCAILInfinity
    NODE_DISPLAY_NAME_MAPPINGS["WanSCAILInfinity"] = "SCAIL-2 Infinity (auto window)"
except ImportError as e:
    logging.warning(
        "[DioBrando-Nodes] SCAIL-2 Infinity not registered (%s). "
        "It needs a ComfyUI build with comfy_extras.nodes_scail (SCAIL-2 support).",
        e,
    )

WEB_DIRECTORY = None

__all__ = ["NODE_CLASS_MAPPINGS", "NODE_DISPLAY_NAME_MAPPINGS"]
