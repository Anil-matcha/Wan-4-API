from wan_api import WanAPI

api = WanAPI()  # WAN_MODEL defaults to wan3.0 (live)
job = api.text_to_video("A cinematic aerial shot of mist moving through a mountain valley at sunrise")
print(api.wait_for_completion(job["request_id"]))
