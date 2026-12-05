"""Python client for Wan video endpoints on Muapi.

Defaults to the live Wan 3.0 endpoints. Wan 4.0 has not been announced and Muapi
has no Wan 4.0 endpoint. Slugs are built as "<WAN_MODEL>-text-to-video" etc.;
whether Wan 4.0 would follow this naming is an unverified assumption.
"""

import os
import time
from typing import Any, Dict, Iterable, Optional

import requests

DEFAULT_MODEL = "wan3.0"
TERMINAL = {"completed", "success", "failed", "cancelled"}


class WanAPI:
    def __init__(self, api_key: Optional[str] = None, model: Optional[str] = None,
                 base_url: str = "https://api.muapi.ai/api/v1"):
        self.api_key = api_key or os.getenv("MUAPI_API_KEY")
        if not self.api_key:
            raise ValueError("Set MUAPI_API_KEY or pass api_key to WanAPI().")
        self.model = model or os.getenv("WAN_MODEL", DEFAULT_MODEL)
        self.base_url = base_url.rstrip("/")
        self.headers = {"x-api-key": self.api_key, "Content-Type": "application/json"}

    def slug(self, mode: str) -> str:
        return f"{self.model}-{mode}"

    def text_to_video(self, prompt: str, *, resolution: str = "720p", aspect_ratio: str = "16:9",
                      duration: int = 5, thinking_mode: Optional[bool] = None,
                      enable_audio: Optional[bool] = None, seed: Optional[int] = None) -> Dict[str, Any]:
        return self._submit(self.slug("text-to-video"), self._payload(
            prompt, resolution=resolution, aspect_ratio=aspect_ratio, duration=duration,
            thinking_mode=thinking_mode, enable_audio=enable_audio, seed=seed))

    def image_to_video(self, prompt: str, image_url: str, *, last_image: Optional[str] = None,
                       resolution: str = "720p", aspect_ratio: str = "16:9", duration: int = 5,
                       thinking_mode: Optional[bool] = None, enable_audio: Optional[bool] = None,
                       seed: Optional[int] = None) -> Dict[str, Any]:
        """Animate a source image, optionally steering the end with last_image."""
        return self._submit(self.slug("image-to-video"), self._payload(
            prompt, image_url=image_url, last_image=last_image, resolution=resolution,
            aspect_ratio=aspect_ratio, duration=duration, thinking_mode=thinking_mode,
            enable_audio=enable_audio, seed=seed))

    def reference_to_video(self, prompt: str, images_list: Optional[Iterable[str]] = None,
                           videos_list: Optional[Iterable[str]] = None,
                           audios_list: Optional[Iterable[str]] = None, *,
                           resolution: str = "720p", aspect_ratio: str = "16:9", duration: int = 5,
                           thinking_mode: Optional[bool] = None, enable_audio: Optional[bool] = None,
                           seed: Optional[int] = None) -> Dict[str, Any]:
        """Up to 10 reference images, 5 videos (1-15s each) and 5 audios."""
        images, videos, audios = list(images_list or []), list(videos_list or []), list(audios_list or [])
        if not (images or videos or audios):
            raise ValueError("Provide at least one reference image, video or audio.")
        if len(images) > 10 or len(videos) > 5 or len(audios) > 5:
            raise ValueError("Limits: 10 reference images, 5 videos, 5 audios.")
        return self._submit(self.slug("reference-to-video"), self._payload(
            prompt, images_list=images or None, videos_list=videos or None,
            audios_list=audios or None, resolution=resolution, aspect_ratio=aspect_ratio,
            duration=duration, thinking_mode=thinking_mode, enable_audio=enable_audio, seed=seed))

    def get_result(self, request_id: str) -> Dict[str, Any]:
        r = requests.get(f"{self.base_url}/predictions/{request_id}/result",
                         headers=self.headers, timeout=30)
        r.raise_for_status()
        return r.json()

    def wait_for_completion(self, request_id: str, poll_interval: float = 5,
                            timeout: float = 900) -> Dict[str, Any]:
        deadline = time.monotonic() + timeout
        while time.monotonic() < deadline:
            result = self.get_result(request_id)
            if result.get("status") in TERMINAL:
                return result
            time.sleep(poll_interval)
        raise TimeoutError(f"Task {request_id} did not complete within {timeout} seconds.")

    def _submit(self, endpoint: str, payload: Dict[str, Any]) -> Dict[str, Any]:
        r = requests.post(f"{self.base_url}/{endpoint}", json=payload,
                          headers=self.headers, timeout=60)
        r.raise_for_status()
        return r.json()

    @staticmethod
    def _payload(prompt: str, **kwargs: Any) -> Dict[str, Any]:
        payload: Dict[str, Any] = {"prompt": prompt}
        payload.update({k: v for k, v in kwargs.items() if v is not None})
        return payload
