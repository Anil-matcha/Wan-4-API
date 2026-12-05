from unittest import mock

import pytest

from wan_api import WanAPI


def _resp(data):
    m = mock.Mock()
    m.json.return_value = data
    m.raise_for_status.return_value = None
    return m


def test_default_slug_is_wan_3(monkeypatch):
    monkeypatch.delenv("WAN_MODEL", raising=False)
    assert WanAPI(api_key="k").slug("text-to-video") == "wan3.0-text-to-video"


def test_env_model_switch(monkeypatch):
    monkeypatch.setenv("WAN_MODEL", "wan3.0-prime")
    assert WanAPI(api_key="k").slug("image-to-video") == "wan3.0-prime-image-to-video"


def test_text_to_video_post(monkeypatch):
    monkeypatch.delenv("WAN_MODEL", raising=False)
    with mock.patch("wan_api.requests.post", return_value=_resp({"request_id": "r1"})) as p:
        out = WanAPI(api_key="k").text_to_video("hi")
    assert out["request_id"] == "r1"
    assert p.call_args[0][0] == "https://api.muapi.ai/api/v1/wan3.0-text-to-video"
    assert p.call_args[1]["json"] == {"prompt": "hi", "resolution": "720p", "aspect_ratio": "16:9", "duration": 5}
    assert p.call_args[1]["headers"]["x-api-key"] == "k"


def test_image_payload(monkeypatch):
    monkeypatch.delenv("WAN_MODEL", raising=False)
    with mock.patch("wan_api.requests.post", return_value=_resp({"request_id": "r2"})) as p:
        WanAPI(api_key="k").image_to_video("go", "https://x/a.jpg", last_image="https://x/b.jpg", enable_audio=False)
    assert p.call_args[0][0].endswith("/wan3.0-image-to-video")
    body = p.call_args[1]["json"]
    assert body["image_url"] == "https://x/a.jpg" and body["last_image"] == "https://x/b.jpg"
    assert body["enable_audio"] is False


def test_reference_payload_and_limits():
    api = WanAPI(api_key="k")
    with pytest.raises(ValueError):
        api.reference_to_video("x")
    with pytest.raises(ValueError):
        api.reference_to_video("x", images_list=["u"] * 11)
    with mock.patch("wan_api.requests.post", return_value=_resp({"request_id": "r3"})) as p:
        api.reference_to_video("x", images_list=["u"], audios_list=["a"])
    body = p.call_args[1]["json"]
    assert body["images_list"] == ["u"] and body["audios_list"] == ["a"] and "videos_list" not in body


def test_wait_for_completion():
    api = WanAPI(api_key="k")
    seq = [_resp({"status": "processing"}), _resp({"status": "completed", "outputs": ["u"]})]
    with mock.patch("wan_api.requests.get", side_effect=seq):
        assert api.wait_for_completion("r1", poll_interval=0)["outputs"] == ["u"]
