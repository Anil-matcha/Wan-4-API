import os

from wan_api import WanAPI

api = WanAPI()
job = api.image_to_video("The camera slowly pushes in as a breeze moves through the subject's hair.",
                         os.environ["MUAPI_INPUT_IMAGE_URL"])
print(api.wait_for_completion(job["request_id"]))
