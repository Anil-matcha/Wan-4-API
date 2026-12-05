# Wan 4.0 API (Wan 4 API): Python Client and Examples (watchlist, with working Wan 3.0 endpoints via Muapi)

[![Powered by MuAPI](https://img.shields.io/badge/Powered%20by-MuAPI-6366f1?style=flat-square)](https://muapi.ai)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python 3.9+](https://img.shields.io/badge/python-3.9+-blue.svg)](https://www.python.org/)

> **Status: Wan 4.0 is an unconfirmed watchlist item.** Alibaba has not announced or released a Wan 4.0 model (Wan 3.0, launched 2026-08-24, is the latest), and [Muapi](https://muapi.ai) has **no Wan 4.0 endpoint**. This repository does not describe Wan 4.0 specs, pricing or parameters because none exist. What works today is the live **Wan 3.0** family on Muapi. The client lets you switch models with one environment variable if and when Muapi publishes Wan 4.0 endpoints. Track the page at [muapi.ai/wan-4](https://muapi.ai/wan-4).

## Related Projects

- [Wan-3.0-API](https://github.com/Anil-matcha/Wan-3.0-API): Python SDK and examples for the live Wan 3.0 endpoints.
- [Wan-3.0-Prime-API](https://github.com/Anil-matcha/Wan-3.0-Prime-API): the Wan 3.0 Prime tier.
- [HappyWan-API](https://github.com/Anil-matcha/HappyWan-API): Wan 3 and HappyHorse 1.1 video generation.
- [Open-Generative-AI](https://github.com/Anil-matcha/Open-Generative-AI): open-source studio and model hub for generative image and video.

Links: [Muapi](https://muapi.ai) · [Wan 4.0 page](https://muapi.ai/wan-4) · [Wan 3.0 page](https://muapi.ai/wan-3) · [API reference](https://muapi.ai/docs/api-reference) · [API keys](https://muapi.ai/access-keys)

## Is the Wan 4.0 API available?

No. Wan 4.0 has not been announced, and there is no Wan 4 endpoint on Muapi. Use [Wan 3.0](https://muapi.ai/wan-3) today.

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

> **Unverified assumption:** if Muapi ever publishes Wan 4.0, the slugs might be `wan4.0-*`. That naming (and the `wan-4` page slug) is a guess, not a confirmed fact. Do not set `WAN_MODEL=wan4.0` today; the request will be rejected because no such endpoint exists. Verify the real slug on [muapi.ai/wan-4](https://muapi.ai/wan-4) first.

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

**Is the Wan 4.0 API (Wan 4 API) available?** No. It is not announced and Muapi has no Wan 4 endpoint.

**What can I use now?** Wan 3.0 text-, image- and reference-to-video on Muapi.

**Will this repo work with Wan 4.0?** Possibly, by setting `WAN_MODEL`, but the Wan 4 slug and parameters are unknown until Muapi publishes them.

**Is this an official Alibaba Wan SDK?** No. It is a client for Muapi's Wan endpoints.

## License

MIT. See [LICENSE](LICENSE).
