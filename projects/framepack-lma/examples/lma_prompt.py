import re
from pathlib import Path

MODEL = "Helsinki-NLP/opus-mt-ko-en"


def translate_prompt(prompt):
    if not re.search("[가-힣ㄱ-ㅎㅏ-ㅣ]", prompt):
        return prompt
    import torch
    from huggingface_hub import hf_hub_download
    from huggingface_hub.errors import LocalEntryNotFoundError
    from transformers import MarianMTModel, MarianTokenizer

    for filename in ("source.spm", "target.spm", "vocab.json", "tokenizer_config.json"):
        try:
            config = hf_hub_download(MODEL, filename, local_files_only=True)
        except LocalEntryNotFoundError:
            config = hf_hub_download(MODEL, filename)
    tokenizer = MarianTokenizer.from_pretrained(str(Path(config).parent))
    tokens = tokenizer(prompt, return_tensors="pt")
    if tokens["input_ids"].shape[-1] > 512:
        raise ValueError("동작 설명을 한두 문장으로 줄여 주세요.")
    try:
        model = MarianMTModel.from_pretrained(MODEL, local_files_only=True).eval()
    except OSError:
        model = MarianMTModel.from_pretrained(MODEL).eval()
    with torch.inference_mode():
        result = model.generate(**tokens, max_new_tokens=192, num_beams=4)
    return tokenizer.decode(result[0], skip_special_tokens=True).strip()
