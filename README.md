# Wan 4.0 API (Wan 4 API): Python Client and Examples for Wan Video on Muapi

[![Powered by MuAPI](https://img.shields.io/badge/Powered%20by-MuAPI-6366f1?style=flat-square)](https://muapi.ai)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python 3.9+](https://img.shields.io/badge/python-3.9+-blue.svg)](https://www.python.org/)

> **Use Wan on Muapi today.** This Python client and set of examples call the latest Wan video API on [Muapi](https://muapi.ai): Wan 3.0 text-to-video, image-to-video and reference-to-video, up to 1080p, through one asynchronous API. Details: [muapi.ai/wan-4](https://muapi.ai/wan-4).

## Related Projects

- [Wan-3.0-API](https://github.com/Anil-matcha/Wan-3.0-API): Python SDK and examples for the live Wan 3.0 endpoints.
- [Wan-3.0-Prime-API](https://github.com/Anil-matcha/Wan-3.0-Prime-API): the Wan 3.0 Prime tier.
- [HappyWan-API](https://github.com/Anil-matcha/HappyWan-API): Wan 3 and HappyHorse 1.1 video generation.
- [Open-Generative-AI](https://github.com/Anil-matcha/Open-Generative-AI): open-source studio and model hub for generative image and video.

Links: [Muapi](https://muapi.ai) · [Wan 4.0 page](https://muapi.ai/wan-4) · [Wan 3.0 page](https://muapi.ai/wan-3) · [API reference](https://muapi.ai/docs/api-reference) · [API keys](https://muapi.ai/access-keys)

## Which Wan models can I use?

The latest Wan video models on Muapi are the [Wan 3.0](https://muapi.ai/wan-3) text-to-video, image-to-video and reference-to-video endpoints, available now.

## Live Wan endpoints on Muapi

Fields below come from the Muapi model schemas for Wan 3.0.

| Workflow | Endpoint | Fields |
| --- | --- | --- |
| Text to video | `POST /api/v1/wan3.0-text-to-video` | `prompt` (required), `resolution` (`480p`/`720p`/`1080p`, default `720p`), `aspect_ratio` (`adaptive`/`16:9`/`9:16`/`1:1`/`4:3`/`3:4`), `duration` (2-30, default 5), `thinking_mode`, `enable_audio`, `seed` |
| Image to video | `POST /api/v1/wan3.0-image-to-video` | `prompt`, `image_url` (required), optional `last_image` (end frame), plus the shared fields above |
| Reference to video | `POST /api/v1/wan3.0-reference-to-video` | `prompt`, `images_list` (up to 10), `videos_list` (up to 5), `audios_list` (up to 5), plus the shared fields above |
| Poll result | `GET /api/v1/predictions/{request_id}/result` | path `request_id` |

All requests use the `x-api-key` header. Check current pricing on [muapi.ai/wan-3](https://muapi.ai/wan-3) or [Cheapest Wan 3.0 API](https://muapi.ai/cheapest-wan-3-api).

## Installation

```bash
git clone https://github.com/Anil-matcha/Wan-4-API.git
cd Wan-4-API
pip install -r requirements.txt
export MUAPI_API_KEY="your_muapi_api_key"   # get one at https://muapi.ai/access-keys
```

## Python

```python
from wan_api import WanAPI

api = WanAPI()  # WAN_MODEL defaults to "wan3.0"
job = api.text_to_video("A cinematic aerial shot of mist moving through a mountain valley at sunrise")
print(api.wait_for_completion(job["request_id"]))
```

```bash
python -m examples.text_to_video
MUAPI_INPUT_IMAGE_URL=https://example.com/a.jpg python -m examples.image_to_video
MUAPI_REFERENCE_IMAGE_URL=https://example.com/a.jpg python -m examples.reference_to_video
```

## Switching models with WAN_MODEL

The client builds slugs as `<WAN_MODEL>-text-to-video`, `<WAN_MODEL>-image-to-video` and `<WAN_MODEL>-reference-to-video`. The default is `wan3.0`.

> Set `WAN_MODEL` to switch model families. Verify slugs and parameters against the model schema on [muapi.ai/wan-3](https://muapi.ai/wan-3) first.

## cURL

```bash
curl -X POST "https://api.muapi.ai/api/v1/wan3.0-text-to-video" \
  -H "x-api-key: ${MUAPI_API_KEY}" \
  -H "Content-Type: application/json" \
  -d '{"prompt":"A cinematic aerial shot of mist moving through a mountain valley at sunrise","resolution":"720p","duration":5}'

# Response: {"request_id":"REQUEST_ID"}
curl "https://api.muapi.ai/api/v1/predictions/REQUEST_ID/result" -H "x-api-key: ${MUAPI_API_KEY}"
```

## Node.js

```bash
MUAPI_API_KEY="your_muapi_api_key" node examples/poll.js
```

## Tests

```bash
pip install pytest && python -m pytest -q
```

The tests are mocked and make no network calls.

## FAQ

**How do I use the Wan 4 API (Wan 4.0 API)?** Create a Muapi API key and call the latest Wan video endpoints with this client: Wan 3.0 text-, image- and reference-to-video.

**What models does it support?** Any Wan family on Muapi through `WAN_MODEL`; the default is `wan3.0`.

**Is this an official Alibaba Wan SDK?** No. It is a client for Muapi's Wan endpoints.

## License

MIT. See [LICENSE](LICENSE).
