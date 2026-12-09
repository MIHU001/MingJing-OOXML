"""在项目根目录运行 python -m scripts.test_models_device 验证文本与视觉编码器。"""

import os
import sys
from pathlib import Path
from time import perf_counter

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from src.config import DEVICE


def main() -> None:
    os.environ["HF_ENDPOINT"] = "https://hf-mirror.com"

    import torch
    from PIL import Image
    from transformers import (
        AutoModel,
        AutoTokenizer,
        CLIPImageProcessor,
        CLIPVisionModelWithProjection,
    )

    device = torch.device(DEVICE)
    if device.type == "cuda":
        gpu = torch.cuda.get_device_properties(device)
        print(f"设备：{device} | {gpu.name} | 显存 {gpu.total_memory / 1024**3:.2f} GiB")
    else:
        print("设备：CPU 模式")

    text_id = "BAAI/bge-small-zh-v1.5"
    vision_id = "openai/clip-vit-base-patch32"
    tokenizer = AutoTokenizer.from_pretrained(text_id)
    text_model = AutoModel.from_pretrained(text_id).to(device).eval()
    processor = CLIPImageProcessor.from_pretrained(vision_id)
    vision_model = CLIPVisionModelWithProjection.from_pretrained(vision_id)
    vision_model.to(device).eval()

    tokens = tokenizer("明镜分析演示文稿的结构与版面。", return_tensors="pt").to(device)
    image = Image.new("RGB", (224, 224), color="white")
    pixels = processor(images=image, return_tensors="pt").to(device)

    def verify(name, encode):
        if device.type == "cuda":
            torch.cuda.synchronize(device)
        start = perf_counter()
        vector = encode()
        if device.type == "cuda":
            torch.cuda.synchronize(device)
        elapsed = perf_counter() - start
        if tuple(vector.shape) != (1, 512) or not torch.isfinite(vector).all().item():
            raise ValueError(f"{name} 输出异常，期望一个有限的 512 维向量，实际形状 {vector.shape}")
        print(f"{name}：{vector.shape[-1]} 维，单次前向耗时 {elapsed:.4f} 秒")

    with torch.inference_mode():
        verify(text_id, lambda: text_model(**tokens).last_hidden_state[:, 0])
        verify(vision_id, lambda: vision_model(**pixels).image_embeds)


if __name__ == "__main__":
    main()
